"""Local reports, benchmark statistics and labelled contact sheets."""

import csv
import json
import os
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean, median, quantiles

from PIL import Image, ImageDraw, ImageFont, ImageOps

from catalog import categories, load_profiles
from common import ROOT, write_json, write_text

REPORTS = ROOT / "Reports"


def telemetry(path):
    if not path.is_file():
        return []
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            lines.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return lines


def statistics(times):
    if not times:
        return {}
    return dict(n=len(times), average=mean(times), median=median(times),
                p90=quantiles(times, n=10, method="inclusive")[8] if len(times) > 1 else times[0],
                slowest=max(times), throughput=3600 / mean(times))


def limits_max(samples, field):
    return max((row[field] for row in samples if row.get(field) is not None), default=None)


def _link(base, target):
    return os.path.relpath(target, base).replace("\\", "/").replace(" ", "%20")


def session_report(store, session_id):
    session = store.one("SELECT * FROM sessions WHERE id=?", (session_id,))
    campaign = store.one("SELECT * FROM campaigns WHERE id=?", (session["campaign"],))
    jobs = store.rows("SELECT * FROM jobs WHERE session_id=? ORDER BY priority", (session_id,))
    events = store.rows("SELECT at,kind,message FROM events WHERE session_id=? ORDER BY sequence", (session_id,))
    generated = [job for job in jobs if job["path"]]
    counts = Counter((job["species"], job["category"]) for job in generated)
    pass_count = sum(job["status"] != "Rejected" and job["review"] not in {"verification_humaine", "verification_anatomique", "rejet_humain"}
                     for job in generated)
    started = datetime.fromisoformat(session["started_at"])
    ended = datetime.fromisoformat(session["ended_at"])
    elapsed = (ended - started).total_seconds()
    samples = telemetry(ROOT / "Logs" / f"{session_id}.ndjson")
    measured = statistics([job["seconds"] for job in generated if job["seconds"]])
    remaining = store.totals(campaign["id"])
    data = {
        "session": session, "counts": remaining, "generated_in_session": len(generated),
        "technical_pass": pass_count, "remaining_in_queue": remaining["remaining"], "elapsed_s": elapsed,
        "size_bytes": sum(job["bytes"] for job in generated),
        "failed_in_session": sum(job["status"] == "Failed" for job in jobs),
        "peak_temp_c": limits_max(samples, "temp_c"), "peak_vram_mib": limits_max(samples, "vram_mib"),
        "peak_ram_gib": limits_max(samples, "ram_used_gib"), "timings": measured, "events": events,
        "pending_visual_review": sum(j["review"] in {"verification_humaine", "verification_anatomique"} for j in generated),
    }
    folder = ROOT / "Benchmarks" if campaign["purpose"] == "benchmark" else REPORTS
    target = folder / f"{session_id}.md"
    lines = [
        f"# {campaign['label']} · {started.astimezone():%Y-%m-%d %H:%M}", "",
        f"Fin de session en {elapsed:.1f} s. État {session['state']}. Motif « {session['reason']} ».", "",
        f"{len(generated)} fichiers PNG validés à l’ouverture, dont {pass_count} au contrôle technique réussi. "
        f"{data['pending_visual_review']} image(s) à vérifier, {data['failed_in_session']} échec(s) définitif(s) "
        f"et {remaining['remaining']} tâche(s) restante(s).",
        f"Stockage des images {data['size_bytes'] / (1024 ** 2):.2f} Mio.",
        f"Pics échantillonnés · GPU {data['peak_temp_c']} °C · VRAM {data['peak_vram_mib']} Mio · "
        f"RAM système {data['peak_ram_gib']} Gio.", "",
    ]
    if measured:
        lines.append(f"Temps image moyen {measured['average']:.2f} s · médiane {measured['median']:.2f} s · "
                     f"P90 {measured['p90']:.2f} s · max {measured['slowest']:.2f} s.")
        lines.append(f"Débit constaté sur la session {len(generated) * 3600 / max(1, elapsed):.1f} images/h, "
                     f"dont {pass_count * 3600 / max(1, elapsed):.1f} images/h au contrôle technique réussi.")
        lines.append("")
    profiles, specs = load_profiles(), categories()
    if counts:
        quotas = store.rows("""SELECT species,category,COUNT(*) AS total,
                             SUM(status IN ('Completed','Selected','Rejected')) AS finished
                             FROM jobs WHERE campaign=? GROUP BY species,category""", (campaign["id"],))
        totals = {(row["species"], row["category"]): (row["finished"], row["total"]) for row in quotas}
        lines += ["## Couverture", "", "| Espèce | Catégorie | Session | Campagne |",
                  "|---|---|---:|---:|"]
        for (species, category), count in sorted(counts.items()):
            cumulative, planned = totals[species, category]
            lines.append(f"| {profiles[species]['common']} | {specs[category]['label']} | {count} | {cumulative}/{planned} |")
        lines.append("")
    if events:
        lines += ["## Événements", ""] + [f"- {row['at']} · {row['kind']} · {row['message']}" for row in events] + [""]
    examples = {}
    for job in generated:
        if job["status"] != "Rejected":
            examples.setdefault((job["species"], job["category"]), job)
    if examples:
        lines += ["## Exemples", ""]
        for job in list(examples.values())[:12]:
            lines.append(f"- {profiles[job['species']]['common']} · {specs[job['category']]['label']} · "
                         f"[{job['id']}]({_link(folder, ROOT / job['path'])})")
    lines += ["", "Les contrôles techniques mesurent l’intégrité et des indices visuels. L’anatomie se vérifie avec des photographies sourcées.", ""]
    if campaign["purpose"] == "benchmark":
        by_settings = defaultdict(list)
        for job in generated:
            by_settings[(job["model"], job["profile"], job["steps"], job["width"], job["height"])].append(job)
        lines += ["## Réglages mesurés", "", "| Modèle | Profil | Pas | Pixels | N | Médiane totale (s) | Médiane ComfyUI (s) |",
                  "|---|---|---:|---|---:|---:|---:|"]
        for (model, profile, steps, width, height), rows in sorted(by_settings.items()):
            total = statistics([row["seconds"] for row in rows if row["seconds"]])
            inference = statistics([row["comfy_seconds"] for row in rows if row["comfy_seconds"]])
            lines.append(f"| {model} | {profile} | {steps} | {width}×{height} | {len(rows)} | "
                         f"{total.get('median', 0):.2f} | {inference.get('median', 0):.2f} |")
        if samples:
            csv_path = folder / f"{session_id}.telemetry.csv"
            with csv_path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, list(samples[0]))
                writer.writeheader()
                writer.writerows(samples)
            lines += ["", f"[Échantillons GPU, RAM et disque]({csv_path.name})"]
        rows_path = folder / f"{session_id}.jobs.json"
        write_json(rows_path, jobs)
        lines += ["", f"[Chronométrage par image]({rows_path.name})", ""]
    write_text(target, "\n".join(lines))
    write_json(target.with_suffix(".json"), data)
    store.execute("UPDATE sessions SET report=? WHERE id=?", (target.relative_to(ROOT).as_posix(), session_id))
    return target


def _font(size):
    path = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / "segoeui.ttf"
    return ImageFont.truetype(path, size) if path.is_file() else ImageFont.load_default()


def export_references(store, species=None):
    params = (species,) if species else ()
    jobs = store.rows("SELECT * FROM jobs WHERE status='Selected' AND path IS NOT NULL" +
                      (" AND species=?" if species else "") + " ORDER BY species,category,subcategory,priority", params)
    if not jobs:
        raise ValueError("La galerie ne contient aucune image sélectionnée pour cet export.")
    root = ROOT / "Exports" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    taxa, specs = load_profiles(), categories()
    grouped = defaultdict(lambda: defaultdict(list))
    for job in jobs:
        grouped[job["species"]][job["category"]].append(job)
    index = ["# Références EVORIA pour Blender", ""]
    for taxon, families in grouped.items():
        folder = root / taxon
        folder.mkdir(parents=True, exist_ok=True)
        index.append(f"- [{taxa[taxon]['common']}]({taxon}/README.md)")
        markdown = [f"# {taxa[taxon]['common']} · {taxa[taxon]['scientific']}", "",
                    "Références synthétiques de modélisation. Les images représentent des individus indépendants. "
                    "Vérifier les traits diagnostiques sur des photographies authentiques.", "",
                    f"Cahier source {taxa[taxon]['source']['path']}.", ""]
        for category, rows in families.items():
            label = specs[category]["label"]
            markdown += [f"## {label}", ""]
            for start in range(0, len(rows), 12):
                page = rows[start:start + 12]
                columns, width, height = 3, 410, 340
                canvas = Image.new("RGB", (columns * width, 76 + ((len(page) + columns - 1) // columns) * height),
                                   "#1b211d")
                draw = ImageDraw.Draw(canvas)
                draw.text((20, 15), f"{taxa[taxon]['scientific']} · {label}", fill="#f1f2e9", font=_font(26))
                draw.text((21, 50), "EVORIA · références générées", fill="#b1c1b0", font=_font(16))
                for i, row in enumerate(page):
                    x, y = (i % columns) * width + 12, 76 + (i // columns) * height
                    with Image.open(ROOT / row["path"]) as image:
                        thumb = ImageOps.contain(image.convert("RGB"), (width - 24, height - 58), Image.Resampling.LANCZOS)
                    canvas.paste(thumb, (x + (width - 24 - thumb.width) // 2, y))
                    draw.text((x + 6, y + height - 54),
                              f"{row['subcategory'].replace('_', ' ')} · {row['id'][:12]}",
                              fill="#edf0e9", font=_font(18))
                    draw.text((x + 6, y + height - 30), f"{row['actual_width']} × {row['actual_height']} · {row['model']}",
                              fill="#b1c1b0", font=_font(15))
                name = f"{category}_{start // 12 + 1:02}.jpg"
                canvas.save(folder / name, quality=91, subsampling=0)
                markdown += [f"[Planche {start // 12 + 1}]({name})", ""]
            for row in rows:
                original = ROOT / row["path"]
                flags = " · ".join(json.loads(row["flags"] or "[]")) or "contrôle technique réussi"
                markdown.append(f"- [{row['id']}]({_link(folder, original)}) · {row['subcategory']} · "
                                f"{row['actual_width']} × {row['actual_height']} · {row['review']} · {flags} · "
                                f"[métadonnées]({_link(folder, original.with_suffix('.json'))})")
            markdown.append("")
        write_text(folder / "README.md", "\n".join(markdown))
    write_text(root / "README.md", "\n".join(index) + "\n")
    return root


def upscale_selected(store, job_id, edge=2048):
    if edge not in {2048, 4096}:
        raise ValueError("Résolution ULTRA attendue pour le bord long (2048 ou 4096 pixels).")
    row = store.job(job_id)
    if not row or row["status"] != "Selected":
        raise ValueError("ULTRA s’applique aux références sélectionnées.")
    original = ROOT / row["path"]
    output = ROOT / "Exports" / "ULTRA" / row["species"] / f"{original.stem}_{edge}.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    part = output.with_suffix(".part")
    with Image.open(original) as image:
        factor = edge / max(image.size)
        shape = tuple(round(v * factor) for v in image.size)
        image.resize(shape, Image.Resampling.LANCZOS).save(part, format="PNG")
    os.replace(part, output)
    write_json(output.with_suffix(".json"), {"kind": "ai_edited", "method": "Pillow Lanczos",
               "source": row["path"], "source_reference": job_id, "resolution": shape,
               "scope": "Rééchantillonnage de présentation. Les pixels ajoutés n’établissent aucun trait botanique."})
    return output
