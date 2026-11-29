"""Single-worker, bounded rendering sessions with Windows safety gates."""

import hashlib
import json
import logging
import math
import msvcrt
import os
import shutil
import threading
import time
import uuid
from contextlib import contextmanager

from comfy import Comfy, JobError, graph_for, model_ready, ref_name
from common import ROOT, STAGE, LocalError, timestamp
from hardware import GIB, ac_online, sample, sleep_guard
from quality import artifact_path, finish, select_diverse
from reporting import session_report

log = logging.getLogger(__name__)
LOCK = ROOT / "Cache" / "worker.lock"


@contextmanager
def worker_lock():
    with LOCK.open("a+b") as file:
        file.seek(0)
        try:
            msvcrt.locking(file.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as exc:
            raise ValueError("Une autre session EVORIA utilise le GPU.") from exc
        try:
            yield
        finally:
            file.seek(0)
            msvcrt.locking(file.fileno(), msvcrt.LK_UNLCK, 1)


class Halt(RuntimeError):
    def __init__(self, message, state="Paused"):
        super().__init__(message)
        self.state = state


def validated_limits(cfg, overrides=None):
    limits = {"rest_seconds": 0, "continuous": False, **cfg["night"], **(overrides or {})}
    if type(limits["continuous"]) is not bool:
        raise ValueError("Le mode continu attend une valeur booléenne.")
    fields = {
        "hours": (1 / 3600, 24), "max_images": (1, 10000), "max_gib": (0.001, 100),
        "min_free_gib": (1, 500), "soft_c": (60, 84), "resume_c": (40, 81), "hard_c": (70, 87),
        "max_cooldowns": (0, 8), "cooldown_seconds": (5, 600), "sample_seconds": (0.5, 10),
        "rest_seconds": (0, 30),
    }
    for name, (low, high) in fields.items():
        value = limits[name]
        if type(value) not in (int, float) or not math.isfinite(value) or not low <= value <= high:
            raise ValueError(f"Réglage {name} hors plage ({low:g} à {high:g}).")
    if not limits["resume_c"] < limits["soft_c"] < limits["hard_c"]:
        raise ValueError("La reprise doit être sous le seuil de pause, lui-même sous le seuil d’arrêt.")
    for name in ("max_images", "max_cooldowns"):
        if int(limits[name]) != limits[name]:
            raise ValueError(f"{name} doit être entier.")
    return limits


def preflight(store, cfg, campaign, limits):
    task = store.next(campaign)
    if not task:
        raise ValueError("Cette campagne n’a plus de tâche en attente.")
    models = store.rows("""SELECT DISTINCT model FROM jobs WHERE campaign=?
                        AND status IN ('Pending','Paused','Running')""", (campaign,))
    missing = [row["model"] for row in models if not model_ready(cfg["models"][row["model"]])]
    if missing:
        raise ValueError("Poids manquants pour " + ", ".join(missing))
    if limits["require_ac"] and ac_online() is not True:
        raise ValueError("La session nécessite une alimentation secteur détectée.")
    state = sample()
    if state["disk_free_gib"] < limits["min_free_gib"]:
        raise ValueError("Espace disque sous le seuil de démarrage.")
    if state["temp_c"] is None:
        raise ValueError("La température GPU n’est pas disponible via nvidia-smi.")
    if not limits["continuous"] and state["temp_c"] >= limits["hard_c"]:
        raise ValueError("La température GPU dépasse le seuil d’arrêt.")
    return state


def end_interrupted_sessions(store):
    rows = store.rows("SELECT id FROM sessions WHERE state IN ('Running','Pausing','Stopping')")
    for row in rows:
        sid = row["id"]
        store.execute("UPDATE sessions SET state='Interrupted',ended_at=?,reason=? WHERE id=?",
                      (timestamp(), "Le processus précédent s’est arrêté. Les jobs restent reprenables.", sid))
        session_report(store, sid)


class Worker:
    def __init__(self, store, cfg, campaign, limits, state):
        self.store, self.cfg, self.campaign, self.limits = store, cfg, campaign, limits
        self.comfy = Comfy(cfg)
        self.id = "session-" + uuid.uuid4().hex[:12]
        self.purpose = store.one("SELECT purpose FROM campaigns WHERE id=?", (campaign,))["purpose"]
        self.sensor = state
        self.last_sample = 0
        self.sensor_misses = 0
        self.stop_request = None
        self.gate_changed = threading.Event()
        self.generated, self.size_bytes, self.cooldowns, self.consecutive_failures = 0, 0, 0, 0
        self.db_key = hashlib.sha256(str(store.path).encode()).hexdigest()[:8]
        self.fatal = None
        self.last_cooldown = 0
        self.image_peak_c = None
        self.rest_delay = limits["rest_seconds"]

    def notify(self, action):
        self.stop_request = action
        self.gate_changed.set()
        state = "Pausing" if action == "pause" else "Stopping"
        self.store.execute("UPDATE sessions SET state=? WHERE id=? AND ended_at IS NULL",
                           (state, self.id))

    def event(self, kind, message, job=None):
        self.store.event(self.id, kind, message, job)
        getattr(log, "warning" if kind in {"error", "retry", "safety"} else "info")(
            "%s %s %s", self.id, kind, message
        )

    def measure(self):
        if time.monotonic() - self.last_sample < self.limits["sample_seconds"]:
            return
        self.last_sample = time.monotonic()
        self.sensor = sample()
        temp = self.sensor["temp_c"]
        self.sensor_misses = 0 if temp is not None else self.sensor_misses + 1
        if temp is not None and (self.image_peak_c is None or temp > self.image_peak_c):
            self.image_peak_c = temp
        self.stream.write(json.dumps(self.sensor, ensure_ascii=False) + "\n")
        self.stream.flush()

    def safety(self):
        self.measure()
        if self.limits["require_ac"] and ac_online() is not True:
            raise Halt("Alimentation secteur devenue indisponible.")
        if self.sensor["disk_free_gib"] < self.limits["min_free_gib"]:
            raise Halt("Seuil minimal d’espace disque atteint.")
        if self.sensor_misses >= 3:
            raise Halt("Trois mesures de température GPU indisponibles.")
        temp = self.sensor["temp_c"]
        if not self.limits["continuous"] and temp is not None and temp >= self.limits["hard_c"]:
            raise Halt(f"Seuil thermique d’arrêt atteint ({temp:g} °C).")

    def bounds(self):
        self.safety()
        if self.stop_request:
            action = self.stop_request
            raise Halt("Pause demandée après l’image en cours." if action == "pause"
                       else "Arrêt demandé après l’image en cours.",
                       "Paused" if action == "pause" else "Stopped")
        if not self.limits["continuous"]:
            if time.monotonic() >= self.deadline:
                raise Halt("Durée maximale atteinte.", "Complete")
            if self.generated >= self.limits["max_images"]:
                raise Halt("Nombre maximal d’images atteint.", "Complete")
        if self.size_bytes >= self.limits["max_gib"] * GIB:
            raise Halt("Quota de stockage de la session atteint.", "Complete")

    def cool_if_needed(self):
        temp = self.sensor["temp_c"]
        if temp is None or temp < self.limits["soft_c"]:
            return
        if self.limits["continuous"]:
            self.event("thermal", f"Régulation entre images à partir de {temp:g} °C.")
            while True:
                self.bounds()
                temp = self.sensor["temp_c"]
                if temp is not None and temp <= self.limits["resume_c"]:
                    self.event("thermal", f"Cadence reprise à {temp:g} °C.")
                    return
                self.gate_changed.wait(1)
        if time.monotonic() - self.last_cooldown > 120:
            self.cooldowns = 0
        if self.cooldowns >= self.limits["max_cooldowns"]:
            raise Halt("Nombre maximal de pauses thermiques atteint.")
        self.cooldowns += 1
        self.last_cooldown = time.monotonic()
        self.event("safety", f"Refroidissement à partir de {temp:g} °C.")
        deadline = time.monotonic() + self.limits["cooldown_seconds"]
        while time.monotonic() < deadline:
            self.bounds()
            temp = self.sensor["temp_c"]
            if temp is not None and temp <= self.limits["resume_c"]:
                self.event("safety", f"Reprise après refroidissement à {temp:g} °C.")
                return
            self.gate_changed.wait(1.0)
        raise Halt("La température n’est pas redescendue sous le seuil de reprise.")

    def rest_after_image(self):
        if self.limits["continuous"] and self.image_peak_c is not None:
            if self.image_peak_c >= self.limits["hard_c"]:
                self.rest_delay = max(self.rest_delay, 8)
            elif self.image_peak_c >= self.limits["soft_c"]:
                self.rest_delay = max(self.rest_delay, min(self.rest_delay + 2, 8))
            elif self.image_peak_c <= self.limits["resume_c"]:
                self.rest_delay = max(self.limits["rest_seconds"], self.rest_delay - 1)
        if self.rest_delay:
            self.gate_changed.wait(self.rest_delay)

    def _failure(self, job, exc, source):
        if isinstance(exc, OSError) and getattr(exc, "errno", None) == 28:
            raise Halt("Écriture suspendue faute d’espace disque.") from exc
        kind = getattr(exc, "kind", "storage" if isinstance(exc, OSError) else "communication")
        detail = f"{kind} · {str(exc)[:1000]}"
        if source and source.is_file() and kind == "output" and source.is_relative_to(STAGE):
            source.replace(ROOT / "Rejected" / source.name)
        if kind in {"backend", "communication", "timeout"}:
            self.comfy.cancel(job["prompt_id"])
        retry = kind != "configuration" and job["attempts"] <= self.cfg["defaults"]["retries"]
        dimensions = (job["actual_width"], job["actual_height"])
        reduced = job["lower_res"]
        if kind == "oom" and retry and not reduced:
            fallback = tuple(max(512, int(size * 0.875 / 64) * 64) for size in dimensions)
            if fallback != dimensions:
                detail += f" · repli contrôlé {dimensions[0]}×{dimensions[1]} → {fallback[0]}×{fallback[1]}"
                dimensions = fallback
                reduced = 1
        self.store.execute("""UPDATE jobs SET status=?,detail=?,actual_width=?,actual_height=?,
                           lower_res=?,prompt_id=NULL,stage_prefix=NULL,finished_at=? WHERE id=?""",
                           ("Pending" if retry else "Failed", detail, *dimensions, reduced,
                            None if retry else timestamp(), job["id"]))
        self.event("retry" if retry else "error", detail, job["id"])
        if retry:
            self.gate_changed.wait(min(2 ** job["attempts"], 8))
        else:
            self.consecutive_failures += 1
            if self.consecutive_failures >= self.cfg["defaults"]["max_consecutive_failures"]:
                raise Halt("Trop d’échecs consécutifs. Consulter le rapport.")

    def process(self, ready):
        recovered = ready["status"] in {"Paused", "Running"} and ready["prompt_id"] is not None
        job = self.store.begin_attempt(ready, self.id, self.db_key)
        start = time.monotonic()
        target = artifact_path(job, self.purpose)
        source = None
        staged_reference = None
        try:
            if job.get("source_reference"):
                original = self.store.job(job["source_reference"])
                if not original or not original["path"]:
                    raise JobError("Référence FLUX.2 absente.", "configuration")
                self.comfy.start()
                staged_reference = ROOT / "Cache" / "ComfyInput" / ref_name(job)
                temporary = staged_reference.with_suffix(".part")
                shutil.copyfile(ROOT / original["path"], temporary)
                os.replace(temporary, staged_reference)
            if target.is_file() and recovered:
                source, elapsed, graph = target, None, graph_for(job, self.cfg)
            else:
                source, elapsed, graph = self.comfy.generate(job, self.safety, self.measure, recovered)
            self.safety()
            fields = finish(self.store, job, self.cfg, source, target, graph,
                            None if recovered else time.monotonic() - start, elapsed, recovered)
        except Halt as exc:
            self.comfy.cancel(job["prompt_id"])
            self.store.execute("UPDATE jobs SET status='Paused',detail=? WHERE id=?", (str(exc), job["id"]))
            self.event("safety", str(exc), job["id"])
            raise
        except (JobError, LocalError, OSError) as exc:
            self._failure(job, exc, source)
        else:
            if staged_reference:
                staged_reference.unlink(missing_ok=True)
            self.generated += 1
            self.size_bytes += fields["bytes"]
            self.consecutive_failures = 0
            log.info("%s %s %s %s", self.id, job["id"], fields["status"], fields["seconds"])

    def run(self):
        with worker_lock():
            end_interrupted_sessions(self.store)
            self._run()

    def _run(self):
        self.deadline = None if self.limits["continuous"] else time.monotonic() + self.limits["hours"] * 3600
        self.store.execute("INSERT INTO sessions(id,campaign,started_at,state,limits) VALUES (?,?,?,?,?)",
                           (self.id, self.campaign, timestamp(), "Running", json.dumps(self.limits)))
        state, reason = "Complete", "Toutes les tâches de la campagne ont été traitées."
        try:
            with (ROOT / "Logs" / f"{self.id}.ndjson").open("a", encoding="utf-8", newline="\n") as self.stream:
                if self.limits["prevent_sleep"] and not sleep_guard(True):
                    raise Halt("Windows a refusé la demande temporaire de maintien en veille active.")
                self.measure()
                cold_start = time.monotonic()
                self.comfy.start()
                self.event("backend", f"ComfyUI disponible en {time.monotonic() - cold_start:.2f} s.")
                while True:
                    self.bounds()
                    ready = self.store.next(self.campaign)
                    if ready is None:
                        break
                    self.cool_if_needed()
                    self.image_peak_c = None
                    before = self.generated
                    self.process(ready)
                    if self.generated > before:
                        self.rest_after_image()
        except Halt as exc:
            state, reason = exc.state, str(exc)
        except Exception as exc:
            state, reason = "Paused", f"Erreur de session · {exc}"
            self.fatal = str(exc)
            log.exception("Session %s", self.id)
            self.event("error", reason)
        finally:
            if self.limits["prevent_sleep"]:
                sleep_guard(False)
            self.store.execute("UPDATE sessions SET state=?,reason=?,ended_at=? WHERE id=?",
                               (state, reason, timestamp(), self.id))
            if self.purpose == "night" and self.limits.get("auto_select", True):
                try:
                    species = self.store.rows("SELECT DISTINCT species FROM jobs WHERE session_id=? AND path IS NOT NULL",
                                              (self.id,))
                    for row in species:
                        select_diverse(self.store, row["species"], campaign=self.campaign)
                except (OSError, ValueError) as exc:
                    self.event("error", f"Sélection après session · {exc}")
            try:
                self.comfy.request("/free", {"unload_models": True, "free_memory": True})
            except LocalError:
                pass
            session_report(self.store, self.id)
