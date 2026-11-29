"""Technical screening of actual PNGs and selection for modelling."""

import hashlib
import io
import json
import os
from collections import Counter

import cv2
import imagehash
import numpy as np
from PIL import Image

from comfy import JobError
from common import ROOT, read_json, timestamp, write_json

cv2.setNumThreads(1)


def artifact_path(job, purpose):
    folder = ROOT / ("Benchmarks" if purpose == "benchmark" else "Library")
    if purpose == "benchmark":
        folder = folder / "Images" / job["campaign"]
    folder = folder / job["species"] / job["category"] / job["subcategory"]
    name = "_".join((job["species"], job["category"], job["subcategory"],
                     f"{job['priority'] + 1:04}", job["id"][:8])).upper()
    return folder / (name + ".png")


def inspect_png(path, size):
    try:
        raw = path.read_bytes()
        with Image.open(io.BytesIO(raw)) as img:
            if img.format != "PNG" or img.size != size:
                raise JobError(f"PNG attendu {size}, trouvé {img.format} {img.size}.", "output")
            img.verify()
        with Image.open(io.BytesIO(raw)) as img:
            im = img.convert("RGB")
        perceptual = str(imagehash.phash(im))
        im.thumbnail((384, 384))
        grey = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2GRAY)
        p5, p95 = np.percentile(grey, (5, 95))
        edges = cv2.Laplacian(grey, cv2.CV_32F)
        # A sharp subject on a blurred background can score well on the best tile.
        tiles = [float(block.var()) for stripe in np.array_split(edges, 4, axis=0)
                 for block in np.array_split(stripe, 4, axis=1)]
        flags = []
        hard = []
        if float(grey.std()) < 6 and p95 - p5 < 12:
            hard.append("quasi_uniforme")
        if max(float(np.mean(grey < 5)), float(np.mean(grey > 250))) > 0.995:
            hard.append("exposition_extreme")
        if max(tiles) < 8.0:
            flags.append("netteté_à_examiner")
        return {
            "sha256": hashlib.sha256(raw).hexdigest(), "phash": perceptual,
            "bytes": len(raw), "flags": flags, "rejects": hard,
            "local_sharpness": round(max(tiles), 2), "contrast_p95_p05": round(float(p95 - p5), 2),
        }
    except (OSError, SyntaxError, ValueError) as exc:
        raise JobError(f"PNG illisible : {path.name} ({exc})", "output") from exc


def distance(a, b):
    return (int(a, 16) ^ int(b, 16)).bit_count()


def finish(store, job, cfg, source, target, graph, seconds, inference, recovered):
    info = inspect_png(source, (job["actual_width"], job["actual_height"]))
    duplicate = store.one("SELECT id FROM jobs WHERE id<>? AND sha256=? LIMIT 1",
                          (job["id"], info["sha256"]))
    if duplicate:
        info["rejects"].append(f"doublon_exact:{duplicate['id']}")
    elif not info["rejects"]:
        neighbours = store.rows("""SELECT id,phash FROM jobs WHERE species=? AND category=?
                                AND phash IS NOT NULL AND id<>? AND status<>'Rejected'""",
                                (job["species"], job["category"], job["id"]))
        near = next((row for row in neighbours if distance(info["phash"], row["phash"]) <= 4), None)
        if near:
            info["flags"].append(f"similaire_à_examiner:{near['id']}")
    status = "Rejected" if info["rejects"] else "Completed"
    quality = max(0, 100 - 18 * len(info["flags"]) - 70 * len(info["rejects"]))
    review = ("rejet_technique" if info["rejects"] else
              "verification_humaine" if info["flags"] else
              "verification_anatomique" if job["category"] in {"foliage", "reproduction"} else
              "controle_technique_reussi")
    target.parent.mkdir(parents=True, exist_ok=True)
    if source != target:
        os.replace(source, target)
    fields = {
        "status": status, "finished_at": timestamp(), "seconds": seconds, "comfy_seconds": inference,
        "path": target.relative_to(ROOT).as_posix(), "bytes": info["bytes"], "sha256": info["sha256"],
        "phash": info["phash"], "quality": quality, "flags": json.dumps(info["rejects"] + info["flags"]),
        "review": review,
    }
    model = cfg["models"][job["model"]]
    sidecar = {
        **job, **fields, "flags": info["rejects"] + info["flags"], "metrics": info,
        "parameters": graph, "runtime": cfg["comfy_version"], "model_details": model,
        "weight_checksums": {w["path"]: w["sha256"] for w in cfg["weights"]
                             if w["path"].split("/")[-1] in (model["diffusion"], model["encoder"], model["vae"])},
        "provenance": "Image générée localement", "recovered": recovered,
    }
    write_json(target.with_suffix(".json"), sidecar)
    assignments = ", ".join(f"{column}=?" for column in fields)
    store.execute(f"UPDATE jobs SET {assignments} WHERE id=?", (*fields.values(), job["id"]))
    return fields


def mark(store, job_id, action):
    update = {
        "keep": ("Completed", "conserve_humain"),
        "select": ("Selected", "selection_humaine"),
        "reject": ("Rejected", "rejet_humain"),
        "review": ("Completed", "verification_humaine"),
        "auto_select": ("Selected", "selection_diversifiee"),
    }
    if action not in update:
        raise ValueError("Action de galerie inconnue.")
    row = store.job(job_id)
    if not row or not row["path"]:
        raise ValueError("Image introuvable.")
    status, review = update[action]
    sidecar = (ROOT / row["path"]).with_suffix(".json")
    data = read_json(sidecar)
    data.update(status=status, review=review)
    write_json(sidecar, data)
    store.execute("UPDATE jobs SET status=?,review=? WHERE id=?", (status, review, job_id))


def select_diverse(store, species, target=60, campaign=None):
    params = [species]
    where = ""
    if campaign:
        where = " AND campaign=?"
        params.append(campaign)
    sources = store.rows("""SELECT * FROM jobs WHERE species=? AND path IS NOT NULL
                         AND status IN ('Completed','Selected')""" + where +
                         " ORDER BY status DESC,quality DESC,priority", params)
    chosen = [row for row in sources if row["status"] == "Selected"]
    by_category = Counter(row["category"] for row in chosen)
    by_subject = Counter((row["category"], row["subcategory"]) for row in chosen)
    candidates = [row for row in sources if row["status"] == "Completed" and row["quality"] >= 85
                  and row["review"] not in {"verification_humaine", "verification_anatomique"}]
    picked = []
    while candidates and len(chosen) < target:
        candidates.sort(key=lambda row: (by_category[row["category"]],
                                         by_subject[row["category"], row["subcategory"]],
                                         -row["quality"], row["priority"]))
        row = candidates.pop(0)
        if any(distance(row["phash"], other["phash"]) <= 6 for other in chosen):
            continue
        mark(store, row["id"], "auto_select")
        by_category[row["category"]] += 1
        by_subject[row["category"], row["subcategory"]] += 1
        chosen.append(row)
        picked.append(row["id"])
    return picked
