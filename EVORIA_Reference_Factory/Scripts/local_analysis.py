"""Optional CPU-only LM Studio batch review and prompt drafting."""

import argparse
import base64
import io
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "App"))

from PIL import Image
from pydantic import BaseModel, Field

from catalog import build_prompt, categories, load_profiles
from comfy import Comfy
from common import ROOT, LocalError, config, http, read_json, timestamp, write_json
from hardware import NO_WINDOW
from quality import distance
from storage import Store
from worker import worker_lock


class VisionReview(BaseModel):
    photorealism: int = Field(ge=1, le=5)
    anatomy: int = Field(ge=1, le=5)
    species_match: int = Field(ge=1, le=5)
    materials: int = Field(ge=1, le=5)
    detail: int = Field(ge=1, le=5)
    composition: int = Field(ge=1, le=5)
    readability: int = Field(ge=1, le=5)
    blender_value: int = Field(ge=1, le=5)
    diversity: int = Field(ge=1, le=5)
    description: str
    anomalies: list[str]
    uncertain: bool


class PromptDraft(BaseModel):
    traits_from_brief: list[str] = Field(min_length=1, max_length=6)
    prompt: str = Field(min_length=70, max_length=2400)
    uncertainties: list[str]


def image_url(path):
    with Image.open(path) as source:
        image = source.convert("RGB")
    image.thumbnail((768, 768))
    with io.BytesIO() as stream:
        image.save(stream, "JPEG", quality=90)
        encoded = base64.b64encode(stream.getvalue()).decode("ascii")
    return "data:image/jpeg;base64," + encoded


def lms(arguments, timeout=120):
    binary = shutil.which("lms")
    if not binary:
        raise RuntimeError("Commande LM Studio lms introuvable.")
    return subprocess.run([binary, *arguments], check=True, timeout=timeout, creationflags=NO_WINDOW,
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


def local_models(cfg):
    return http(cfg["port"], "/v1/models", timeout=8).get("data", [])


def load_model(cfg, alias):
    try:
        current = local_models(cfg)
    except LocalError:
        lms(["server", "start", "--port", str(cfg["port"]), "--bind", "127.0.0.1"])
        current = local_models(cfg)
    if any(item["id"] == alias for item in current):
        return False
    lms(["load", cfg["model_key"], "--identifier", alias, "--gpu", "off", "--context-length", "4096",
         "--ttl", "420", "--yes"])
    return True


def inference(cfg, alias, system, content, response_type):
    result = http(cfg["port"], "/v1/chat/completions", {
        "model": alias,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": content}],
        "response_format": {"type": "json_schema", "json_schema": {
            "name": response_type.__name__, "strict": True, "schema": response_type.model_json_schema(),
        }},
        "temperature": 0.15, "max_tokens": 950, "stream": False,
    }, timeout=180)
    return response_type.model_validate_json(result["choices"][0]["message"]["content"]).model_dump()


def review_batch(store, cfg, alias, args):
    if args.job:
        rows = [store.job(identifier) for identifier in args.job]
        rows = [row for row in rows if row and row["path"]]
    else:
        where, params = (" AND campaign=?", [args.campaign]) if args.campaign else ("", [])
        rows = store.rows("SELECT * FROM jobs WHERE path IS NOT NULL AND status<>'Rejected' AND multimodal IS NULL"
                          + where + " ORDER BY finished_at DESC LIMIT ?", (*params, args.limit))
    profiles = load_profiles()
    for row in rows:
        p = profiles[row["species"]]
        neighbours = store.rows("""SELECT phash FROM jobs WHERE species=? AND category=? AND id<>?
                                AND phash IS NOT NULL""", (row["species"], row["category"], row["id"]))
        nearest = min((distance(row["phash"], n["phash"]) for n in neighbours), default=None)
        cues = {name: p["prompt_traits"][name] for name in categories()[row["category"]]["traits"]}
        prompt = (f"Évalue l’image jointe pour {p['scientific']} ({p['common']}). "
                  f"Partie recherchée {row['category']}. Traits de référence {json.dumps(cues)}. "
                  f"Distance pHash du voisin le plus proche sur 64 bits {nearest}. "
                  "Décris ce qui est visible en français. Donne 1 à 5 pour chaque critère. "
                  "Signale une incertitude si l’organe ou le trait diagnostique est absent ou douteux.")
        payload = [{"type": "text", "text": prompt},
                   {"type": "image_url", "image_url": {"url": image_url(ROOT / row["path"])}}]
        try:
            data = inference(cfg, alias, "Tu évalues une image synthétique pour Blender. "
                             "Ne déduis pas un trait invisible et ne certifie pas le taxon.", payload, VisionReview)
        except (LocalError, ValueError, KeyError) as exc:
            print(f"{row['id']} · analyse indisponible · {exc}", file=sys.stderr)
            continue
        key = "verification_humaine" if data["uncertain"] or min(data["species_match"], data["anatomy"]) < 3 else row["review"]
        data.update(model=cfg["model_key"], analysed_at=timestamp(), nearest_phash_distance=nearest,
                    method="appréciation multimodale indicative")
        path = (ROOT / row["path"]).with_suffix(".json")
        meta = read_json(path)
        meta.update(multimodal=data, review=key)
        write_json(path, meta)
        store.execute("UPDATE jobs SET multimodal=?,review=? WHERE id=?",
                      (json.dumps(data, ensure_ascii=False), key, row["id"]))
        print(row["id"], data["description"], flush=True)


def draft_prompt(cfg, alias, taxon, category):
    profile = load_profiles()[taxon]
    base, _ = build_prompt(profile, categories()[category], category, 0, 1)
    reference = {k: v for k, v in profile["anatomy"].items()
                 if k not in {"graphics_pipeline", "rendering", "materials", "validation"}}
    content = ("Species " + profile["scientific"] + ". Category " + category + ". "
               "Extract documented diagnostic detail only. Draft an English single natural-history photo prompt. "
               "Keep framing and keep species constraints. "
               f"Existing prompt {base}\nTechnical brief excerpts {json.dumps(reference, ensure_ascii=False)}")
    try:
        data = inference(cfg, alias, "You prepare botanical production prompts based on an authored brief. "
                         "Mention uncertainty and never fill gaps with invented anatomy.", content, PromptDraft)
        data["mode"] = "local_llm"
    except (LocalError, ValueError, KeyError) as exc:
        data = {"mode": "presets", "reason": str(exc), "prompt": base}
    target = ROOT / "Prompt_Library" / "Drafts" / taxon / (category + ".json")
    write_json(target, {**data, "species": taxon, "category": category, "source": profile["source"]})
    print(target)
    return data["mode"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("review", "prompt"))
    parser.add_argument("--job", action="append")
    parser.add_argument("--campaign")
    parser.add_argument("--limit", type=int, default=12, choices=range(1, 101), metavar="1..100")
    parser.add_argument("--species", default="fagus_sylvatica", choices=load_profiles().keys())
    parser.add_argument("--category", default="foliage", choices=categories().keys())
    args = parser.parse_args()
    full = config()
    cfg = full["lm_studio"]
    alias = cfg["vision_model" if args.action == "review" else "text_model"]
    with worker_lock():
        try:
            Comfy(full).request("/free", {"unload_models": True, "free_memory": True})
        except LocalError:
            pass
        created = False
        try:
            try:
                created = load_model(cfg, alias)
            except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
                if args.action == "review":
                    raise RuntimeError(f"Modèle de vision local indisponible ({exc}).") from exc
                print("Préparation avec les prompts Evoria intégrés.", file=sys.stderr)
            if args.action == "review":
                review_batch(Store(), cfg, alias, args)
            else:
                draft_prompt(cfg, alias, args.species, args.category)
        finally:
            if created:
                lms(["unload", alias])


if __name__ == "__main__":
    main()
