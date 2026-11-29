"""SQLite queue, campaign scheduling, and durable job state."""

import hashlib
import json
import sqlite3
import uuid
from collections import defaultdict
from contextlib import contextmanager
from itertools import zip_longest
from pathlib import Path

from catalog import allocation, build_prompt, categories, load_profiles
from common import ROOT, read_json, timestamp

DB = ROOT / "Database" / "factory.sqlite3"
ACCEPTED = ("Completed", "Selected", "Rejected")

SCHEMA = """
CREATE TABLE IF NOT EXISTS campaigns (
    id TEXT PRIMARY KEY, label TEXT NOT NULL, purpose TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sessions (
    id TEXT PRIMARY KEY, campaign TEXT NOT NULL REFERENCES campaigns(id), started_at TEXT NOT NULL,
    ended_at TEXT, state TEXT NOT NULL, reason TEXT, limits TEXT NOT NULL, report TEXT
);
CREATE TABLE IF NOT EXISTS jobs (
    id TEXT PRIMARY KEY, campaign TEXT NOT NULL REFERENCES campaigns(id),
    priority INTEGER NOT NULL, species TEXT NOT NULL, category TEXT NOT NULL,
    subcategory TEXT NOT NULL, prompt TEXT NOT NULL, seed INTEGER NOT NULL,
    model TEXT NOT NULL, model_version TEXT NOT NULL, workflow TEXT NOT NULL, profile TEXT NOT NULL,
    width INTEGER NOT NULL, height INTEGER NOT NULL, steps INTEGER NOT NULL,
    actual_width INTEGER NOT NULL, actual_height INTEGER NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('Pending','Running','Completed','Failed','Paused','Rejected','Selected')),
    created_at TEXT NOT NULL, started_at TEXT, finished_at TEXT,
    attempts INTEGER NOT NULL DEFAULT 0, lower_res INTEGER NOT NULL DEFAULT 0, prompt_id TEXT,
    stage_prefix TEXT, session_id TEXT REFERENCES sessions(id), detail TEXT,
    seconds REAL, comfy_seconds REAL, path TEXT, bytes INTEGER, sha256 TEXT, phash TEXT,
    quality INTEGER, flags TEXT, review TEXT, multimodal TEXT, kind TEXT NOT NULL DEFAULT 'ai_generated',
    source_reference TEXT,
    UNIQUE(campaign, priority)
);
CREATE INDEX IF NOT EXISTS idx_queue ON jobs(campaign, status, priority);
CREATE INDEX IF NOT EXISTS idx_gallery ON jobs(species, category, status, finished_at);
CREATE INDEX IF NOT EXISTS idx_hash ON jobs(sha256);
CREATE INDEX IF NOT EXISTS idx_job_sessions ON jobs(session_id);
CREATE TABLE IF NOT EXISTS events (
    sequence INTEGER PRIMARY KEY, session_id TEXT NOT NULL REFERENCES sessions(id),
    job_id TEXT, at TEXT NOT NULL, kind TEXT NOT NULL, message TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_event_sessions ON events(session_id, sequence);
"""


class Store:
    def __init__(self, path=DB):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            db.execute("PRAGMA journal_mode=WAL")
            db.executescript(SCHEMA)

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=12)
        db.row_factory = sqlite3.Row
        try:
            db.execute("PRAGMA foreign_keys=ON")
            with db:
                yield db
        finally:
            db.close()

    def rows(self, query, args=()):
        with self.connect() as db:
            return [dict(row) for row in db.execute(query, args)]

    def one(self, query, args=()):
        with self.connect() as db:
            row = db.execute(query, args).fetchone()
        return dict(row) if row else None

    def execute(self, query, args=()):
        with self.connect() as db:
            return db.execute(query, args).rowcount

    def event(self, session, kind, message, job=None):
        self.execute("INSERT INTO events(session_id, job_id, at, kind, message) VALUES (?,?,?,?,?)",
                     (session, job, timestamp(), kind, message))

    @staticmethod
    def _insert_jobs(db, jobs):
        db.executemany(
            """INSERT INTO jobs(id,campaign,priority,species,category,subcategory,prompt,seed,
               model,model_version,workflow,profile,width,height,steps,actual_width,actual_height,
               status,created_at,kind,source_reference)
               VALUES (:id,:campaign,:priority,:species,:category,:subcategory,:prompt,:seed,
               :model,:model_version,:workflow,:profile,:width,:height,:steps,:width,:height,
               'Pending',:created_at,:kind,:source_reference)""", jobs
        )

    def insert(self, campaign, purpose, label, jobs):
        with self.connect() as db:
            done = db.execute("INSERT OR IGNORE INTO campaigns VALUES (?,?,?,?)",
                              (campaign, label, purpose, timestamp()))
            if done.rowcount:
                self._insert_jobs(db, list(jobs))
        return self.one("SELECT COUNT(*) AS n FROM jobs WHERE campaign=?", (campaign,))["n"]

    def next(self, campaign):
        return self.one("""SELECT * FROM jobs WHERE campaign=? AND status IN ('Running','Paused','Pending')
                        ORDER BY CASE status WHEN 'Running' THEN 0 WHEN 'Paused' THEN 1 ELSE 2 END, priority LIMIT 1""",
                        (campaign,))

    def begin_attempt(self, job, session, prefix):
        if job["status"] in {"Running", "Paused"} and job["prompt_id"]:
            self.execute("UPDATE jobs SET status='Running',session_id=? WHERE id=?", (session, job["id"]))
        else:
            self.execute("""UPDATE jobs SET status='Running',session_id=?,attempts=attempts+1,
                         prompt_id=?,stage_prefix=?,started_at=? WHERE id=?""",
                         (session, str(uuid.uuid4()), f"{prefix}-{job['id']}-{job['attempts'] + 1:02}",
                          timestamp(), job["id"]))
        return self.job(job["id"])

    def job(self, job_id):
        return self.one("SELECT * FROM jobs WHERE id=?", (job_id,))

    def totals(self, campaign=None):
        where, args = (" WHERE campaign=?", (campaign,)) if campaign else ("", ())
        return self.one("""SELECT COUNT(*) AS total,
                        SUM(status IN ('Completed','Selected','Rejected')) AS generated,
                        SUM(status='Selected') AS selected, SUM(status='Rejected') AS rejected,
                        SUM(status='Failed') AS failed, SUM(status IN ('Pending','Running','Paused')) AS remaining,
                        AVG(seconds) AS average_s FROM jobs""" + where, args)

    def campaigns(self):
        return self.rows("""SELECT campaigns.*, COUNT(jobs.id) AS total,
                         SUM(jobs.status IN ('Completed','Selected','Rejected')) AS generated,
                         SUM(jobs.status IN ('Running','Paused','Pending')) AS remaining
                         FROM campaigns LEFT JOIN jobs ON campaigns.id=jobs.campaign
                         GROUP BY campaigns.id ORDER BY campaigns.created_at DESC""")

    def queued(self, campaign=None, offset=0, limit=30):
        args = ((campaign,) if campaign else ()) + (limit, offset)
        where = "WHERE campaign=?" if campaign else ""
        return self.rows(f"""SELECT id,campaign,species,category,subcategory,model,width,height,status,detail,priority
                         FROM jobs {where} ORDER BY CASE status WHEN 'Running' THEN 0 WHEN 'Paused' THEN 1
                         WHEN 'Failed' THEN 2 WHEN 'Pending' THEN 3 ELSE 4 END, campaign DESC, priority
                         LIMIT ? OFFSET ?""", args)


def _job(cfg, campaign, priority, profile, spec, category, index, model_name, preset,
         resolution=None, steps=None, matched_seed=None, prompt_override=None, draft=None):
    model = cfg["models"][model_name]
    settings = cfg["profiles"][preset]
    identity = hashlib.sha256(f"{campaign}/{profile['id']}/{category}/{index}/{priority}".encode()).hexdigest()
    seed = matched_seed if matched_seed is not None else int(identity[:16], 16) & ((1 << 63) - 1)
    prompt, subcategory = build_prompt(profile, spec, category, index, seed)
    if draft and draft.get("mode") == "local_llm" and draft.get("traits_from_brief"):
        prompt += " Additional diagnostic detail from the local brief: " + "; ".join(draft["traits_from_brief"])
    width, height = resolution or settings[spec["aspect"]]
    return {
        "id": identity[:20], "campaign": campaign, "priority": priority,
        "species": profile["id"], "category": category, "subcategory": subcategory,
        "prompt": prompt_override or prompt, "seed": seed, "model": model_name,
        "model_version": model["version"], "workflow": model["workflow"], "profile": preset,
        "width": width, "height": height, "steps": steps or model.get("steps") or settings["steps"],
        "created_at": timestamp(), "kind": "ai_generated", "source_reference": None,
    }


def _rotate_species(queues):
    for turn in zip_longest(*queues):
        yield from (job for job in turn if job is not None)


def _coverage_first(jobs, covered, offset, categories):
    heads, remaining = {}, []
    for job in jobs:
        category = job["category"]
        if category in covered or category in heads:
            remaining.append(job)
        else:
            heads[category] = job
    first = [heads[category] for category in categories if category in heads]
    if first:
        offset %= len(first)
        first = first[offset:] + first[:offset]
    return first + remaining


def rebalance_night(store, cfg):
    """Fill uncovered catalogue entries and prioritize the first image of each subject."""
    specs, profiles = categories(), load_profiles()
    with store.connect() as db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT id FROM campaigns WHERE id='night'").fetchone() is None:
            raise ValueError("Préparer la campagne NIGHT_PRODUCTION avant de compléter sa couverture.")
        planned = {(row["species"], row["category"]) for row in db.execute(
            """SELECT DISTINCT species, category FROM jobs
               WHERE (campaign='night' AND status IN ('Pending','Running','Paused'))
                  OR (path IS NOT NULL AND status IN ('Completed','Selected'))"""
        )}
        uncovered = [
            (taxon, category)
            for taxon, profile in profiles.items()
            for category, count in allocation(profile, specs).items()
            if count and (taxon, category) not in planned
        ]
        start = db.execute("SELECT COALESCE(MAX(priority), -1) + 1 FROM jobs WHERE campaign='night'").fetchone()[0]
        preset = cfg["night"].get("generation_profile", "QUALITY")
        store._insert_jobs(db, [
            _job(cfg, "night", start + i, profiles[taxon], specs[category], category, 0,
                 cfg["defaults"]["model"], preset)
            for i, (taxon, category) in enumerate(uncovered)
        ])
        pending = list(db.execute("""SELECT id, species, category, priority FROM jobs
                                  WHERE campaign='night' AND status='Pending'
                                  ORDER BY priority"""))
        by_species = defaultdict(list)
        for job in pending:
            by_species[job["species"]].append(job)
        covered = defaultdict(set)
        for row in db.execute("""SELECT DISTINCT species, category FROM jobs
                                WHERE campaign='night' AND
                                (status IN ('Running','Paused') OR
                                 (path IS NOT NULL AND status IN ('Completed','Selected')))"""):
            covered[row["species"]].add(row["category"])
        taxa = sorted(by_species, key=lambda species: bool(covered[species]))
        rotated = [
            _coverage_first(by_species[species], covered[species], offset, specs)
            for offset, species in enumerate(taxa)
        ]
        plan = list(_rotate_species(rotated))
        changed = sum(job["id"] != previous["id"] for job, previous in zip(plan, pending, strict=True))
        if changed:
            # Move pending rows outside all reserved priorities before reusing their positions.
            offset = db.execute("SELECT MAX(priority) + 1 FROM jobs WHERE campaign='night'").fetchone()[0]
            db.execute("UPDATE jobs SET priority=priority+? WHERE campaign='night' AND status='Pending'",
                       (offset,))
            db.executemany("UPDATE jobs SET priority=? WHERE id=?",
                           ((previous["priority"], job["id"])
                            for job, previous in zip(plan, pending, strict=True)))
        return {"pending": len(pending), "reordered": changed, "rotation": taxa, "added": uncovered}


def night_plan(store, cfg, refresh=False):
    specs, profiles = categories(), load_profiles()
    taxa = [taxon for taxon, profile in profiles.items() if not profile.get("benchmark_only")]
    campaign = "night"
    total = store.totals(campaign)["total"]
    if total and not refresh:
        return campaign, total
    mode = cfg["night"].get("species_rotation", "all_species")
    if mode == "valley_first":
        primary = [taxon for taxon in cfg["priority_species"] if taxon in taxa]
        groups = [primary, [taxon for taxon in taxa if taxon not in primary]]
    elif mode == "all_species":
        groups = [taxa]
    else:
        raise ValueError(f"Rotation des essences inconnue : {mode}.")

    def slots(taxon):
        quotas = allocation(profiles[taxon], specs)
        for index in range(max(quotas.values())):
            for category, count in quotas.items():
                if index < count:
                    yield taxon, category, index

    jobs = []
    profile = cfg["night"].get("generation_profile", "FAST")
    for group in groups:
        for taxon, category, index in _rotate_species([slots(taxon) for taxon in group]):
            jobs.append(_job(cfg, campaign, len(jobs), profiles[taxon], specs[category], category,
                             index, cfg["defaults"]["model"], profile))
    if refresh:
        with store.connect() as db:
            existing = [row["id"] for row in db.execute("SELECT id FROM jobs WHERE campaign=? ORDER BY priority", (campaign,))]
            started = db.execute("SELECT COUNT(*) FROM sessions WHERE campaign=?", (campaign,)).fetchone()[0]
            if started or existing != [job["id"] for job in jobs]:
                raise ValueError("L’actualisation nécessite les mêmes quotas et une file nocturne jamais démarrée.")
            db.executemany("""UPDATE jobs SET subcategory=:subcategory,prompt=:prompt,model=:model,
                           model_version=:model_version,workflow=:workflow,profile=:profile,steps=:steps,
                           width=:width,height=:height,actual_width=:width,actual_height=:height
                           WHERE id=:id AND status='Pending'""", jobs)
    return campaign, store.insert(campaign, "night", "NIGHT_PRODUCTION", jobs)


def custom_plan(store, cfg, taxa, chosen, count, model, preset, resolution=None, label=None, use_drafts=False):
    profiles, specs = load_profiles(), categories()
    if not taxa or not chosen or len(set(taxa)) != len(taxa) or len(set(chosen)) != len(chosen):
        raise ValueError("Choisir des espèces et catégories distinctes.")
    if set(taxa) - profiles.keys() or set(chosen) - specs.keys():
        raise ValueError("Espèce ou catégorie inconnue.")
    if model not in cfg["models"] or preset not in {"FAST", "QUALITY"}:
        raise ValueError("Modèle ou profil de génération inconnu.")
    if not 1 <= count <= 400 or count * len(taxa) * len(chosen) > 10000:
        raise ValueError("Le lot doit comporter entre 1 et 10 000 jobs, avec 400 par catégorie au maximum.")
    if resolution and (len(resolution) != 2 or any(v % 64 or v < 512 or v > 1536 for v in resolution)
                       or resolution[0] * resolution[1] > 1_720_320):
        raise ValueError("Dimensions multiples de 64 entre 512 et 1536, au plus 1,72 Mpx.")
    eligible = [(species, category) for species in taxa for category in chosen
                if allocation(profiles[species], specs)[category]]
    if not eligible:
        raise ValueError("Aucune catégorie applicable aux espèces retenues.")
    campaign = "lot-" + uuid.uuid4().hex[:10]
    drafts = {}
    if use_drafts:
        for species, category in eligible:
            path = ROOT / "Prompt_Library" / "Drafts" / species / (category + ".json")
            if path.is_file():
                drafts[species, category] = read_json(path)
    jobs = (_job(cfg, campaign, priority, profiles[species], specs[category], category, index,
                 model, preset, resolution, draft=drafts.get((species, category)))
            for priority, (index, species, category) in enumerate(
                (item, s, c) for item in range(count) for s, c in eligible
            ))
    return campaign, store.insert(campaign, "custom", label or f"Lot {campaign[-6:]}", jobs)


def variation_plan(store, cfg, source_id, instruction):
    original = store.job(source_id)
    model = "flux-klein-fp8"
    if not original or not original["path"]:
        raise ValueError("Référence d’origine introuvable.")
    if model not in cfg["models"] or not instruction.strip() or len(instruction) > 1800:
        raise ValueError("Une instruction de retouche et FLUX.2 Klein sont requis.")
    profile = load_profiles()[original["species"]]
    category = original["category"]
    campaign = "flux-" + uuid.uuid4().hex[:10]
    prompt = ("Edit the reference photograph of " + profile["scientific"] + ". " +
              instruction.strip() + " Preserve the recognizable anatomy, scale, and the main composition "
              "where consistent with the requested change. Natural documentary photograph.")
    job = _job(cfg, campaign, 0, profile, categories()[category], category, 0, model, "FAST",
               (original["actual_width"], original["actual_height"]), prompt_override=prompt)
    job.update(kind="ai_edited", source_reference=source_id, subcategory=original["subcategory"])
    return campaign, store.insert(campaign, "custom", "Variation FLUX.2", [job])


def benchmark_plan(store, cfg):
    profile = load_profiles()["quercus_robur"]
    specs = categories()
    campaign = "oak-" + uuid.uuid4().hex[:10]
    order = ["silhouette", "bark", "roots", "foliage", "branches", "microhabitats"]
    jobs = []

    def add(category, index, model="z-nvfp4", preset="FAST", resolution=None, steps=None, match=None):
        jobs.append(_job(cfg, campaign, len(jobs), profile, specs[category], category, index, model,
                         preset, resolution, steps, match["seed"] if match else None))

    for i in range(3):
        for category in order:
            add(category, i)
    for index in (0, 2, 3):
        match = jobs[index]
        add(match["category"], 0, preset="QUALITY", match=match)
    add("silhouette", 0, resolution=(704, 1024), steps=8, match=jobs[0])
    for index in (0, 2, 3):
        add(jobs[index]["category"], 0, model="z-int8", match=jobs[index])
    return campaign, store.insert(campaign, "benchmark", "Benchmark · chêne pédonculé", jobs)
