"""Managed loopback ComfyUI, with recoverable prompt identities."""

import logging
import os
import subprocess
import sys
import time
from pathlib import Path

import psutil

from common import ROOT, STAGE, LocalError, http, read_json, write_json

log = logging.getLogger(__name__)
PROCESS = ROOT / "Cache" / "ComfyProcess.json"
MAIN = ROOT / "ComfyUI" / "main.py"
DETACHED = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)


class JobError(RuntimeError):
    def __init__(self, message, kind="backend"):
        super().__init__(message)
        self.kind = kind


def detached(args, log_file):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONUNBUFFERED="1",
               HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1")
    with log_file.open("ab") as output:
        return subprocess.Popen(args, cwd=ROOT, env=env, creationflags=DETACHED,
                                stdin=subprocess.DEVNULL, stdout=output, stderr=subprocess.STDOUT,
                                close_fds=True)


def model_ready(model):
    return all((ROOT / "Models" / directory / model[name]).is_file() for directory, name in (
        ("diffusion_models", "diffusion"), ("text_encoders", "encoder"), ("vae", "vae")
    ))


def ref_name(job):
    return f"factory-ref-{job['id']}.png"


def graph_for(job, cfg):
    model = cfg["models"][job["model"]]
    graph = read_json(ROOT / "Workflows" / model["workflow"])
    graph["28"]["inputs"]["unet_name"] = model["diffusion"]
    graph["30"]["inputs"]["clip_name"] = model["encoder"]
    graph["29"]["inputs"]["vae_name"] = model["vae"]
    graph["27"]["inputs"]["text"] = job["prompt"]
    width, height = job["actual_width"], job["actual_height"]
    graph["13"]["inputs"].update(width=width, height=height)
    if model.get("family") == "flux2":
        graph["62"]["inputs"].update(width=width, height=height, steps=job["steps"])
        graph["73"]["inputs"]["noise_seed"] = job["seed"]
        if job.get("source_reference"):
            graph["50"] = {"class_type": "LoadImage", "inputs": {"image": ref_name(job)}}
            graph["51"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["50", 0], "vae": ["29", 0]}}
            graph["52"] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": ["27", 0], "latent": ["51", 0]}}
            graph["53"] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": ["33", 0], "latent": ["51", 0]}}
            graph["63"]["inputs"].update(positive=["52", 0], negative=["53", 0])
    else:
        graph["11"]["inputs"]["shift"] = model["shift"]
        graph["3"]["inputs"].update(seed=job["seed"], steps=job["steps"], cfg=model["cfg"],
                                    sampler_name=model["sampler"], scheduler=model["scheduler"])
    graph["9"]["inputs"]["filename_prefix"] = job["stage_prefix"]
    return graph


class Comfy:
    def __init__(self, cfg):
        self.cfg = cfg
        self.port = cfg["comfy_port"]

    def request(self, route, data=None, timeout=4):
        return http(self.port, route, data, timeout)

    def owner(self):
        try:
            marker = read_json(PROCESS)
            p = psutil.Process(marker["pid"])
            if abs(p.create_time() - marker["created"]) < 0.1 and str(MAIN) in p.cmdline():
                return p
        except (FileNotFoundError, ValueError, KeyError, psutil.Error):
            pass
        return None

    def start(self):
        owner = self.owner()
        try:
            stats = self.request("/system_stats", timeout=2)
        except LocalError:
            stats = None
        if stats is not None and owner is None:
            raise JobError(f"Le port {self.port} appartient à une autre instance ComfyUI.", "configuration")
        if stats is not None:
            if not stats.get("devices") or stats["devices"][0].get("type") != "cuda":
                raise JobError("ComfyUI ne signale aucun périphérique CUDA.", "configuration")
            return stats
        if owner is None:
            for path in (STAGE, ROOT / "Cache" / "ComfyInput",
                         ROOT / "Cache" / "ComfyTemp", ROOT / "Cache" / "ComfyUser"):
                path.mkdir(parents=True, exist_ok=True)
            args = [sys.executable, "-u", str(MAIN), "--listen", "127.0.0.1",
                    "--port", str(self.port), "--disable-auto-launch", "--offline",
                    "--disable-all-custom-nodes", "--reserve-vram", str(self.cfg["reserve_vram_gib"]),
                    "--extra-model-paths-config", str(ROOT / "Config" / "model_paths.yaml"),
                    "--output-directory", str(STAGE), "--input-directory", str(ROOT / "Cache" / "ComfyInput"),
                    "--temp-directory", str(ROOT / "Cache" / "ComfyTemp"),
                    "--user-directory", str(ROOT / "Cache" / "ComfyUser")]
            child = detached(args, ROOT / "Logs" / "comfy.log")
            owner = psutil.Process(child.pid)
            write_json(PROCESS, {"pid": child.pid, "created": owner.create_time()})
        deadline = time.monotonic() + 90
        while time.monotonic() < deadline and owner.is_running():
            try:
                stats = self.request("/system_stats", timeout=2)
                if not stats.get("devices") or stats["devices"][0].get("type") != "cuda":
                    raise JobError("ComfyUI ne signale aucun périphérique CUDA.", "configuration")
                return stats
            except LocalError:
                time.sleep(1)
        raise JobError("ComfyUI indisponible au démarrage. Voir Logs/comfy.log.", "backend")

    def stop(self):
        owner = self.owner()
        if owner is not None:
            try:
                owner.terminate()
                owner.wait(12)
            except psutil.NoSuchProcess:
                pass
        PROCESS.unlink(missing_ok=True)

    def cancel(self, prompt_id):
        try:
            self.request("/queue", {"delete": [prompt_id]})
            self.request("/interrupt", {"prompt_id": prompt_id})
        except LocalError as exc:
            log.warning("Interruption ComfyUI %s : %s", prompt_id, exc)

    def history(self, prompt_id):
        return self.request(f"/history/{prompt_id}").get(prompt_id)

    def queued(self, prompt_id):
        queue = self.request("/queue")
        return any(item[1] == prompt_id for state in ("queue_running", "queue_pending")
                   for item in queue.get(state, []))

    def generate(self, job, safety, on_sample, recovered=False):
        model = self.cfg["models"][job["model"]]
        if not model_ready(model):
            raise JobError(f"Poids absents pour {model['label']}.", "configuration")
        graph = graph_for(job, self.cfg)
        self.start()
        prompt_id, prefix = job["prompt_id"], job["stage_prefix"]
        begin = time.monotonic()
        history = self.history(prompt_id) if recovered else None
        active = self.queued(prompt_id) if recovered and history is None else False
        if not active and history is None and recovered:
            # A prompt can move from /queue to /history between the two reads.
            history = self.history(prompt_id)
            if history is None:
                staged = sorted(STAGE.glob(f"{prefix}_*.png"))
                if staged:
                    return staged[-1], None, graph
        if history is None and not active:
            safety()
            try:
                self.request("/prompt", {"prompt_id": prompt_id, "prompt": graph,
                                        "client_id": "evoria-reference-factory"}, timeout=20)
            except LocalError as exc:
                if exc.status == 400:
                    raise JobError(str(exc), "configuration") from exc
                # The persisted ID allows recovery even after a lost POST response.
                if not self.queued(prompt_id) and not self.history(prompt_id):
                    raise
        deadline = begin + self.cfg["defaults"]["timeout_seconds"]
        while history is None:
            safety()
            on_sample()
            if time.monotonic() >= deadline:
                self.cancel(prompt_id)
                raise JobError(f"Délai ComfyUI dépassé ({self.cfg['defaults']['timeout_seconds']} s).", "timeout")
            try:
                history = self.history(prompt_id)
            except LocalError:
                if self.owner() is None:
                    raise JobError("Le processus ComfyUI s’est arrêté.", "backend") from None
            if history is None:
                time.sleep(0.45)
        status = history["status"]
        messages = status.get("messages", [])
        if status.get("status_str") != "success":
            detail = next((data.get("exception_message", "") for event, data in messages
                           if event == "execution_error"), str(messages[-1:]))
            lower = detail.lower()
            kind = "oom" if "out of memory" in lower or "alloc_failed" in lower else "execution"
            raise JobError(detail[:1400], kind)
        files = history.get("outputs", {}).get("9", {}).get("images", [])
        if len(files) != 1 or not files[0]["filename"].startswith(prefix + "_"):
            raise JobError("Sortie ComfyUI inattendue ou manquante.", "output")
        entry = files[0]
        path = (STAGE / entry["subfolder"] / entry["filename"]).resolve()
        if not path.is_relative_to(STAGE) or not path.is_file():
            raise JobError("Le fichier annoncé par ComfyUI est absent.", "output")
        times = {event: data.get("timestamp") for event, data in messages
                 if event in {"execution_start", "execution_success"}}
        elapsed = ((times["execution_success"] - times["execution_start"]) / 1000
                   if all(times.get(name) is not None for name in ("execution_start", "execution_success"))
                   else time.monotonic() - begin)
        return path, elapsed, graph
