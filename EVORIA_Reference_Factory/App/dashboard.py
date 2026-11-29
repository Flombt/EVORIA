"""Local-only control API and browser interface."""

import json
import logging
import threading
import time
from datetime import datetime
from pathlib import Path
from typing import Literal

import uvicorn
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageOps
from pydantic import BaseModel, Field
from starlette.middleware.trustedhost import TrustedHostMiddleware

from catalog import allocation, categories, load_profiles
from comfy import Comfy, model_ready
from common import ROOT, config, read_json, write_json, CONFIG_FILE
from hardware import sample
from quality import mark, select_diverse
from reporting import export_references, upscale_selected
from storage import Store, benchmark_plan, custom_plan, night_plan, variation_plan
from worker import Worker, preflight, validated_limits, worker_lock

STATIC = Path(__file__).with_name("web")
log = logging.getLogger(__name__)
APP_NAME = "evoria-reference-factory"
CONTROL_PARAMS = {"hours", "max_images", "max_gib", "min_free_gib", "soft_c", "resume_c",
                  "hard_c", "max_cooldowns", "cooldown_seconds", "sample_seconds", "rest_seconds"}


class Control(BaseModel):
    action: Literal["start", "pause", "resume", "stop", "shutdown"]
    campaign: str = "night"
    confirm_night: bool = False
    limits: dict[str, float] = Field(default_factory=dict)


class Plan(BaseModel):
    species: list[str]
    categories: list[str]
    count: int = 1
    model: str = "z-nvfp4"
    profile: str = "FAST"
    resolution: tuple[int, int] | None = None
    use_drafts: bool = False


class Review(BaseModel):
    action: Literal["select", "reject", "review", "keep"]


class Export(BaseModel):
    species: str | None = None
    target: int = Field(default=60, ge=1, le=80)
    campaign: str | None = None


class Variation(BaseModel):
    instruction: str = Field(min_length=1, max_length=1800)


class Upscale(BaseModel):
    edge: Literal[2048, 4096] = 2048


class Supervisor:
    def __init__(self, store):
        self.store = store
        self.lock = threading.Lock()
        self.worker = self.thread = None
        self.closing = False

    def active(self):
        return bool(self.thread and self.thread.is_alive())

    def start(self, campaign, overrides=None):
        cfg = config()
        if overrides and overrides.keys() - CONTROL_PARAMS:
            raise ValueError("Paramètre de limite inconnu.")
        limits = validated_limits(cfg, {**({"rest_seconds": 0, "continuous": False} if campaign != "night" else {}), **(overrides or {})})
        with self.lock:
            if self.closing or self.active():
                raise ValueError("Une session est déjà en cours ou la Factory se ferme.")
            with worker_lock():
                state = preflight(self.store, cfg, campaign, limits)
            self.worker = Worker(self.store, cfg, campaign, limits, state)
            self.thread = threading.Thread(target=self._run, args=(self.worker,), name="factory-gpu")
            self.thread.start()
            return self.worker.id

    @staticmethod
    def _run(worker):
        try:
            worker.run()
        except Exception:
            log.exception("Impossible de lancer la session %s.", worker.id)

    def request(self, action):
        with self.lock:
            if not self.active():
                raise ValueError("Aucune session active.")
            self.worker.notify(action)

    def shutdown(self, server):
        with self.lock:
            if self.closing:
                return
            if not self.active():
                with worker_lock():
                    pass
            self.closing = True
            if self.active():
                self.worker.notify("stop")
        def close():
            if self.thread:
                self.thread.join()
            try:
                with worker_lock():
                    Comfy(config()).stop()
            except (ValueError, OSError):
                log.exception("Arrêt ComfyUI")
            server.should_exit = True
        threading.Thread(target=close, name="factory-shutdown").start()


def _local_file(relative):
    path = (ROOT / relative).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise HTTPException(404, "Fichier local indisponible.")
    return path


def build_app(store, supervisor):
    cfg = config()
    app = FastAPI(title="EVORIA Reference Factory", docs_url=None, redoc_url=None, openapi_url=None)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])
    app.mount("/ui", StaticFiles(directory=STATIC), name="ui")
    cached_hardware = {"value": None, "obtained": 0.0}
    measure_lock = threading.Lock()
    asset_lock = threading.Lock()
    origins = {f"http://{host}:{cfg['dashboard_port']}" for host in ("localhost", "127.0.0.1")}

    @app.middleware("http")
    async def secure_local(request: Request, call_next):
        if request.method == "POST":
            origin = request.headers.get("origin")
            if origin and origin not in origins:
                return JSONResponse({"detail": "Origine externe refusée."}, status_code=403)
            if request.headers.get("content-type", "").split(";")[0] != "application/json":
                return JSONResponse({"detail": "Corps JSON requis."}, status_code=415)
        response = await call_next(request)
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; img-src 'self' data:; object-src 'none'; frame-ancestors 'none'; base-uri 'none'"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        return response

    @app.exception_handler(ValueError)
    async def invalid(_request, exc):
        return JSONResponse({"detail": str(exc)}, status_code=409)

    @app.get("/")
    def home():
        return FileResponse(STATIC / "index.html", headers={"Cache-Control": "no-cache"})

    @app.get("/api/health")
    def health():
        return {"app": APP_NAME, "pid": __import__("os").getpid(), "running": supervisor.active()}

    @app.get("/api/catalog")
    def catalog():
        specs = categories()
        profiles = load_profiles()
        return {"species": [{**p, "quotas": allocation(p, specs)} for p in profiles.values()],
                "categories": specs, "priority": config()["priority_species"]}

    @app.get("/api/snapshot")
    def snapshot(campaign: str = "night"):
        with measure_lock:
            if time.monotonic() - cached_hardware["obtained"] >= 3:
                cached_hardware.update(value=sample(), obtained=time.monotonic())
        session = store.one("SELECT * FROM sessions ORDER BY (ended_at IS NULL) DESC, started_at DESC LIMIT 1")
        campaign_session = store.one("SELECT * FROM sessions WHERE campaign=? ORDER BY started_at DESC LIMIT 1", (campaign,))
        running = store.one("SELECT species,category,model FROM jobs WHERE status='Running' "
                            "AND session_id IN (SELECT id FROM sessions WHERE ended_at IS NULL) LIMIT 1")
        totals = store.totals(campaign)
        coverage = store.rows("""SELECT species,COUNT(*) AS total,
                              SUM(status IN ('Completed','Rejected','Selected')) AS generated
                              FROM jobs WHERE campaign=? GROUP BY species ORDER BY MIN(priority)""", (campaign,))
        fresh = config()
        throughput = totals["average_s"]
        if throughput:
            throughput += fresh["night"]["rest_seconds"] if campaign == "night" else 0
        else:
            throughput = fresh.get("capacity", {}).get("seconds_per_image")
        return {
            "totals": totals, "global": store.totals(), "coverage": coverage, "hardware": cached_hardware["value"],
            "campaigns": store.campaigns(), "session": session, "campaign_session": campaign_session, "running": running,
            "active": bool(session and not session["ended_at"] and (supervisor.active() or running)),
            "eta_s": (round(throughput * totals["remaining"])
                      if throughput and totals["remaining"] is not None else None),
        }

    @app.get("/api/models")
    def models():
        fresh = config()
        return {name: {**model, "installed": model_ready(model)} for name, model in fresh["models"].items()}

    @app.get("/api/settings")
    def settings():
        fresh = config()
        limits, capacity = fresh["night"], fresh.get("capacity", {})
        if capacity.get("p90_seconds") and not limits.get("continuous"):
            budget = max(0, limits["hours"] * 3600 - capacity["startup_seconds"])
            paced = capacity["p90_seconds"] + limits["rest_seconds"]
            storage_limit = int(limits["max_gib"] * (1024 ** 3) / capacity["average_image_bytes"])
            capacity["images"] = min(int(budget * capacity["margin_factor"] / paced),
                                     int(limits["max_images"]), storage_limit)
        return {"night": limits, "profiles": fresh["profiles"], "capacity": capacity or None,
                "comfy_port": fresh["comfy_port"], "model": fresh["defaults"]["model"]}

    @app.post("/api/settings")
    def save_settings(limits: dict[str, float]):
        if limits.keys() - CONTROL_PARAMS:
            raise ValueError("Paramètre de limite inconnu.")
        fresh = config()
        fresh["night"] = validated_limits(fresh, limits)
        write_json(CONFIG_FILE, fresh)
        return fresh["night"]

    @app.get("/api/queue")
    def queue(campaign: str = "night", offset: int = Query(0, ge=0)):
        return {"jobs": store.queued(campaign, offset), "totals": store.totals(campaign)}

    @app.post("/api/plan")
    def plan(body: Plan):
        campaign, count = custom_plan(store, config(), body.species, body.categories, body.count,
                                      body.model, body.profile, body.resolution, use_drafts=body.use_drafts)
        return {"campaign": campaign, "count": count}

    @app.post("/api/benchmark")
    def benchmark():
        if supervisor.active():
            raise ValueError("Terminer ou suspendre la session en cours avant le benchmark.")
        campaign, count = benchmark_plan(store, config())
        sid = supervisor.start(campaign, {"hours": 0.5, "max_images": 100})
        return {"campaign": campaign, "count": count, "session": sid}

    @app.post("/api/control")
    def control(body: Control):
        if body.action in {"pause", "stop"}:
            supervisor.request(body.action)
            return {"requested": body.action}
        if body.action == "shutdown":
            supervisor.shutdown(app.state.server)
            return {"requested": body.action}
        campaign = body.campaign
        if body.action == "resume":
            last = store.one("SELECT * FROM sessions WHERE campaign=? ORDER BY started_at DESC LIMIT 1",
                             (campaign,))
            if last is None:
                raise ValueError("Démarrer la campagne avant de la reprendre.")
        if campaign == "night" and not body.confirm_night:
            raise ValueError("Confirmer la production nocturne.")
        if campaign == "night":
            night_plan(store, config())
        sid = supervisor.start(campaign, body.limits)
        return {"session": sid, "campaign": campaign}

    @app.get("/api/sessions")
    def sessions():
        rows = store.rows("""SELECT sessions.*,campaigns.label,campaigns.purpose FROM sessions
                          JOIN campaigns ON campaigns.id=sessions.campaign
                          ORDER BY started_at DESC LIMIT 30""")
        for row in rows:
            if row["report"]:
                path = ROOT / row["report"]
                stats = path.with_suffix(".json")
                if stats.is_file():
                    data = read_json(stats)
                    row["metrics"] = {k: data.get(k) for k in (
                        "generated_in_session", "technical_pass", "elapsed_s", "peak_temp_c",
                        "peak_vram_mib", "timings", "failed_in_session"
                    )}
        return rows

    @app.get("/api/reports/{session_id}")
    def report(session_id: str):
        row = store.one("SELECT report FROM sessions WHERE id=?", (session_id,))
        if not row or not row["report"]:
            raise HTTPException(404, "Rapport indisponible.")
        return FileResponse(_local_file(row["report"]), media_type="text/plain; charset=utf-8")

    @app.post("/api/backend")
    def backend():
        fresh = config()
        try:
            Comfy(fresh).start()
        except RuntimeError as exc:
            raise ValueError(str(exc)) from exc
        return {"url": f"http://127.0.0.1:{fresh['comfy_port']}"}

    @app.get("/api/workflows/{name}")
    def workflow(name: str):
        if name not in {model["workflow"] for model in config()["models"].values()}:
            raise HTTPException(404, "Workflow inconnu.")
        return FileResponse(ROOT / "Workflows" / name, media_type="application/json", filename=name)

    @app.get("/api/gallery")
    def gallery(species: str = "", category: str = "", model: str = "", state: str = "",
                kind: str = "", dims: str = "", score: int = Query(0, ge=0, le=100),
                campaign: str = "", offset: int = Query(0, ge=0)):
        filters = ["path IS NOT NULL", "quality>=?"]
        params = [score]
        for column, value in (("species", species), ("category", category), ("model", model),
                              ("status", state), ("kind", kind), ("campaign", campaign)):
            if value:
                filters.append(column + "=?")
                params.append(value)
        if dims:
            values = dims.lower().replace("×", "x").split("x")
            if len(values) != 2 or any(not v.isdecimal() or len(v) > 4 for v in values):
                raise ValueError("Exemple de format de résolution 1024×1024.")
            filters.extend(("actual_width=?", "actual_height=?"))
            params.extend(map(int, values))
        where = " AND ".join(filters)
        total = store.one("SELECT COUNT(*) AS n FROM jobs WHERE " + where, params)["n"]
        rows = store.rows("""SELECT id,species,category,subcategory,model,status,kind,actual_width,actual_height,
                          quality,flags,review,campaign FROM jobs WHERE """ + where +
                          " ORDER BY finished_at DESC LIMIT 24 OFFSET ?", (*params, offset))
        return {"total": total, "images": rows}

    @app.get("/api/image/{job_id}")
    def image(job_id: str, thumb: bool = False):
        job = store.job(job_id)
        if not job or not job["path"]:
            raise HTTPException(404, "Image introuvable.")
        path = _local_file(job["path"])
        if not thumb:
            return FileResponse(path, media_type="image/png")
        target = ROOT / "Cache" / "Thumbs" / (job["id"] + ".webp")
        with asset_lock:
            if not target.is_file():
                target.parent.mkdir(parents=True, exist_ok=True)
                with Image.open(path) as source:
                    preview = ImageOps.contain(source.convert("RGB"), (400, 350))
                    temp = target.with_suffix(".part")
                    preview.save(temp, "WEBP", quality=82)
                    temp.replace(target)
        return FileResponse(target, media_type="image/webp", headers={"Cache-Control": "private, max-age=86400"})

    @app.get("/api/image/{job_id}/detail")
    def detail(job_id: str):
        row = store.job(job_id)
        if not row or not row["path"]:
            raise HTTPException(404, "Image introuvable.")
        return {**row, "seed": str(row["seed"]), "flags": json.loads(row["flags"] or "[]")}

    @app.post("/api/image/{job_id}/review")
    def review(job_id: str, body: Review):
        mark(store, job_id, body.action)
        return {"id": job_id, "status": store.job(job_id)["status"]}

    @app.post("/api/image/{job_id}/variation")
    def variation(job_id: str, body: Variation):
        fresh = config()
        model = fresh["models"].get("flux-klein-fp8")
        if model is None or not model_ready(model):
            raise ValueError("FLUX.2 Klein local indisponible.")
        campaign, count = variation_plan(store, fresh, job_id, body.instruction)
        return {"campaign": campaign, "count": count}

    @app.post("/api/image/{job_id}/upscale")
    def upscale(job_id: str, body: Upscale):
        return {"path": str(upscale_selected(store, job_id, body.edge))}

    @app.post("/api/select")
    def select(body: Export):
        taxa = load_profiles()
        if body.species and body.species not in taxa:
            raise ValueError("Espèce inconnue.")
        ids = []
        for taxon in ([body.species] if body.species else taxa):
            ids.extend(select_diverse(store, taxon, body.target, body.campaign))
        return {"selected": len(ids)}

    @app.post("/api/export")
    def export(body: Export):
        return {"path": str(export_references(store, body.species))}

    return app


def serve():
    store = Store()
    supervisor = Supervisor(store)
    app = build_app(store, supervisor)
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=config()["dashboard_port"],
                                          access_log=False, log_level="info"))
    app.state.server = server
    server.run()
