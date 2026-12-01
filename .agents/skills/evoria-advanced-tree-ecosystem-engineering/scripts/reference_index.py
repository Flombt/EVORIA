"""Read the EVORIA Reference Factory index or make a local contact sheet."""

import argparse
from collections import defaultdict
from contextlib import closing
import hashlib
from io import BytesIO
from itertools import combinations
import json
from pathlib import Path
import re
import sqlite3
import sys

REPO = Path(__file__).resolve().parents[4]
DEFAULT_FACTORY = REPO / "EVORIA_Reference_Factory"
COLUMNS = """id, species, category, subcategory, kind, source_reference, path, sha256, phash,
             quality, status, review, actual_width, actual_height, seed, model, model_version,
             campaign, session_id, finished_at"""


def catalog_rows(factory, args):
    db_path = factory / "Database/factory.sqlite3"
    if not db_path.is_file():
        raise FileNotFoundError(f"Base Reference Factory introuvable: {db_path}")
    filters = ["path IS NOT NULL", "species = ?"]
    values = [args.species]
    if args.category:
        filters.append("category = ?")
        values.append(args.category)
    if args.subcategory:
        filters.append("subcategory = ?")
        values.append(args.subcategory)
    if args.selected:
        filters.append("status = ?")
        values.append("Selected")
    if args.id:
        filters.append("id = ?")
        values.append(args.id)
    query = (
        f"SELECT {COLUMNS} FROM jobs WHERE {' AND '.join(filters)} "
        "ORDER BY (status = 'Selected') DESC, category, subcategory, id LIMIT ? OFFSET ?"
    )
    with closing(sqlite3.connect(db_path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        return [dict(row) for row in db.execute(query, [*values, args.limit, args.offset])]


def image_path(factory, value):
    if not isinstance(value, str) or not value.strip() or Path(value).is_absolute():
        return None
    path = (factory / value).resolve()
    return path if path.is_relative_to(factory) else None


def file_status(factory, row, image_module):
    path = image_path(factory, row["path"])
    if path is None:
        return "outside-factory"
    if not path.is_file():
        return "missing"
    if not image_module:
        return "present"
    try:
        with image_module.open(path) as image:
            image.load()
        with path.open("rb") as stream:
            actual = hashlib.file_digest(stream, "sha256").hexdigest()
    except PermissionError:
        return "unreadable"
    except (OSError, ValueError, image_module.DecompressionBombError):
        return "corrupt"
    if row["sha256"] and actual != row["sha256"]:
        return "hash-mismatch"
    return "verified"


def duplicate_pairs(records, distance):
    exact = defaultdict(list)
    for row in records:
        if row["sha256"]:
            exact[row["sha256"]].append(row["id"])
    near = []
    hashes = [row for row in records if re.fullmatch(r"[0-9a-f]{16}", row["phash"] or "", re.I)]
    for left, right in combinations(hashes, 2):
        if left["sha256"] and left["sha256"] == right["sha256"]:
            continue
        error = (int(left["phash"], 16) ^ int(right["phash"], 16)).bit_count()
        if error <= distance:
            near.append({"ids": [left["id"], right["id"]], "hamming": error})
    return {"exact": [group for group in exact.values() if len(group) > 1], "near": near}


def contact_sheet(factory, records, output):
    from PIL import Image, ImageDraw, ImageOps

    output = output.resolve()
    if output.is_relative_to(factory) or output.suffix.lower() != ".png":
        raise ValueError("Choisir un nouveau chemin PNG hors Reference Factory")
    if not output.parent.is_dir():
        raise FileNotFoundError(f"Dossier de planche introuvable: {output.parent}")
    images = [row for row in records if row["fileStatus"] == "verified"]
    if not images:
        raise ValueError("Aucune image lisible dans la sélection")
    columns = min(4, len(images))
    width, height = 272, 228
    rows = (len(images) + columns - 1) // columns
    canvas = Image.new("RGB", (columns * width, rows * height), "#faf9f5")
    draw = ImageDraw.Draw(canvas)
    for index, row in enumerate(images):
        x, y = (index % columns) * width, (index // columns) * height
        with Image.open(image_path(factory, row["path"])) as original:
            thumbnail = ImageOps.exif_transpose(original).convert("RGB")
            thumbnail.thumbnail((width - 16, height - 38))
            canvas.paste(thumbnail, (x + (width - thumbnail.width) // 2, y + 3 + (height - 38 - thumbnail.height) // 2))
        draw.text((x + 8, y + height - 29), row["id"], fill="#222222")
        draw.text((x + 8, y + height - 16), row["category"], fill="#4a514f")

    encoded = BytesIO()
    canvas.save(encoded, format="PNG")
    with output.open("xb") as file:
        file.write(encoded.getvalue())
    return len(images)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--factory", type=Path, default=DEFAULT_FACTORY)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("list", "duplicates", "sheet"):
        mode = commands.add_parser(command)
        mode.add_argument("species", help="Clé Factory, par exemple quercus_robur")
        mode.add_argument("--category")
        mode.add_argument("--subcategory")
        mode.add_argument("--id")
        mode.add_argument("--selected", action="store_true")
        mode.add_argument("--limit", type=int, default=24)
        mode.add_argument("--offset", type=int, default=0)
        mode.add_argument("--verify", action="store_true")
        if command == "duplicates":
            mode.add_argument("--distance", type=int, choices=range(17), default=4)
        if command == "sheet":
            mode.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    max_limit = 64 if args.command == "sheet" else 256
    if not 1 <= args.limit <= max_limit or args.offset < 0:
        parser.error(f"--limit doit être entre 1 et {max_limit} et --offset doit être positif ou nul")

    image_module = None
    try:
        factory = args.factory.resolve()
        if args.verify or args.command == "sheet":
            from PIL import Image as image_module
        records = catalog_rows(factory, args)
        for row in records:
            row.update(
                fileStatus=file_status(factory, row, image_module),
                provenance="EVORIA Reference Factory / SQLite",
                taxonConfidence=None, license=None, author=None, scale=None, cameraAngle=None,
            )
        report = {"factory": str(factory), "count": len(records), "records": records}
        if args.command == "duplicates":
            report["duplicates"] = duplicate_pairs(records, args.distance)
        elif args.command == "sheet":
            report["sheet"] = {"path": str(args.output.resolve()), "images": contact_sheet(factory, records, args.output)}
        print(json.dumps(report, ensure_ascii=False, indent=2))
    except ImportError:
        print("Pillow est nécessaire pour --verify et sheet. Utiliser le Python de la Factory.", file=sys.stderr)
        return 2
    except (OSError, sqlite3.Error, ValueError) as error:
        print(f"Erreur Reference Factory: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
