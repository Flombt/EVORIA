"""Search and check the EVORIA flora catalogue without network dependencies."""

import argparse
from collections import Counter
import datetime
import json
import re
from pathlib import Path, PurePosixPath
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

SKILL = Path(__file__).resolve().parents[1]
REFERENCES = SKILL / "references"
ASSETS = SKILL / "assets"
CATALOGUE = REFERENCES / "catalog-index.json"
BASELINE = (14, 22, 12, 16, 8, 16, 22, 10, 10, 12, 10)
SOURCE_MARKER = "# EVORIA — Catalogue de végétation forestière"
ENTRY = re.compile(r"^- \*\*(.+?)\*\* — \*(.+?)\*\. Habitat : (.+?)\. Modélisation : (.+)$")
LINK = re.compile(r"!?\[[^\[\]\n]*\]\(([^\s)]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+)$", re.MULTILINE)
STABLE_ID = re.compile(r"^flora-[a-z0-9]+(?:-[a-z0-9]+)*$")


def read_json(path):
    def distinct_object(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError(f"{path}: clés JSON répétées")
        return obj

    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=distinct_object)


def folded(value):
    plain = unicodedata.normalize("NFKD", value.casefold())
    return " ".join(re.findall("[a-z0-9]+", plain.translate(dict.fromkeys(
        ord(char) for char in plain if unicodedata.combining(char)
    ))))


def fields(entry):
    return [
        entry["stable_id"], entry["common_name"], entry["source_taxon"],
        entry["accepted_taxon"] or "", *entry["aliases"],
    ]


def find(entries, query):
    key = folded(query)
    if not key:
        raise ValueError("Requête vide")
    exact = [entry for entry in entries if any(key == folded(name) for name in fields(entry))]
    if exact:
        return exact
    partial = [entry for entry in entries if any(key in folded(name) for name in fields(entry))]
    if partial:
        return partial
    singular = " ".join(word[:-1] if len(word) > 3 and word.endswith("s") else word for word in key.split())
    if singular == key:
        return []
    return [entry for entry in entries if any(singular in folded(name) for name in fields(entry))]


def print_entry(entry):
    path = REFERENCES / entry["card"]
    print(f"{entry['common_name']} — {entry['source_taxon']} [{entry['stable_id']}]")
    print(path.as_posix())
    print(f"Technique — {REFERENCES.as_posix()}/{entry['construction']}")


def source_rows(text):
    rows = []
    category = None
    for line in text.splitlines():
        if category_heading := re.match(r"^### (\d{2}) — ", line):
            category = int(category_heading[1])
        if match := ENTRY.fullmatch(line):
            rows.append((category, *match.groups()))
    return rows


def safe_relative(value):
    if not isinstance(value, str) or not value or ":" in value or "\\" in value:
        return False
    posix = PurePosixPath(value)
    return not posix.is_absolute() and ".." not in posix.parts


def heading_ids(markdown):
    ids = set()
    duplicate = Counter()
    for title in HEADING.findall(markdown):
        key = "".join(
            char for char in title.strip().lower().replace(" ", "-")
            if char.isalnum() or char in "-_"
        )
        repeat = duplicate[key]
        duplicate[key] += 1
        ids.add(f"{key}-{repeat}" if repeat else key)
    return ids


def check_links():
    anchors = {}
    for doc in SKILL.rglob("*.md"):
        body = re.sub(r"(?ms)^(\x60{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$", "", doc.read_text(encoding="utf-8-sig"))
        for link in LINK.findall(body):
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            path = (doc.parent / unquote(url.path)).resolve() if url.path else doc
            if not path.exists():
                yield f"{doc.relative_to(SKILL)} → lien absent {link}"
            elif url.fragment and path.suffix.lower() == ".md":
                if path not in anchors:
                    anchors[path] = heading_ids(path.read_text(encoding="utf-8-sig"))
                if unquote(url.fragment) not in anchors[path]:
                    yield f"{doc.relative_to(SKILL)} → ancre absente {link}"


def validate(document, source_path):
    entries = document["entries"]
    source = (REFERENCES / document["source_catalog"]).read_text(encoding="utf-8-sig")
    rows = source_rows(source)
    errors = []
    counts = Counter(row[0] for row in rows)
    if tuple(counts.get(n, 0) for n in range(1, 12)) != BASELINE:
        errors.append(f"Couverture du catalogue source inattendue {dict(counts)}")
    if document.get("schema_version") != 1 or len(rows) != len(entries):
        errors.append(f"Version ou couverture invalide ({len(rows)} entrées / {len(entries)} fiches)")
    if source_path:
        original = source_path.read_text(encoding="utf-8-sig")
        position = original.find(SOURCE_MARKER)
        if position < 0 or source != original[position:]:
            errors.append("Le catalogue archivé diffère de l’annexe jointe.")
    for field in ("stable_id", "source_entry", "card", "source_taxon"):
        if len(set(entry[field] for entry in entries)) != len(entries):
            errors.append(f"Doublons dans {field}")
    if sorted(entry["priority"] for entry in entries if entry["priority"] is not None) != list(range(1, 26)):
        errors.append("Ordre de priorité incomplet ou dupliqué.")
    represented = set()
    for index, (entry, original) in enumerate(zip(entries, rows), 1):
        group, common, name, habitat, art = original
        key = entry["stable_id"]
        card = entry["card"]
        if (not STABLE_ID.fullmatch(key) or group is None or not entry["category"].startswith(f"{group:02}-")
                or entry["source_entry"] != index or entry["common_name"] != common or entry["source_taxon"] != name):
            errors.append(f"Identité ou catégorie modifiée à l’entrée {index} ({name})")
        if not safe_relative(card) or card != f"species/{entry['category']}/{key}.md":
            errors.append(f"Chemin de fiche invalide pour {key}")
            continue
        path = REFERENCES / card
        represented.add(path)
        if not path.is_file():
            errors.append(f"Fiche absente {card}")
            continue
        content = path.read_text(encoding="utf-8")
        if any(fragment not in content for fragment in (common, name, key, habitat, art, entry["construction"])):
            errors.append(f"Fiche ou libellé source incomplet {key}")
        sections = ("Caractères et écologie documentés", "Construction et états à réaliser",
                    "Implantation et revue dans Unity", "Inconnues avant admission", "Sources consultées")
        if any(f"\n## {section}\n" not in content for section in sections):
            errors.append(f"Sections absentes dans {key}")
        if entry["research_status"] not in {"documented", "review"}:
            errors.append(f"Statut de recherche inconnu dans {key}")
        if name.endswith("agg.") and (entry["rank"] != "agrégat" or entry["accepted_taxon"] is not None):
            errors.append(f"L’agrégat {key} doit conserver son rang et un nom accepté nul.")
        if " subsp. " in name and entry["rank"] != "sous-espèce":
            errors.append(f"Rang infraspécifique perdu dans {key}")
        if not entry["sources"]:
            errors.append(f"Sources absentes dans {key}")
        for source_record in entry["sources"]:
            url = source_record["url"]
            if not url.startswith("https://") or f"]({url})" not in content:
                errors.append(f"Source absente de la fiche {key}: {url}")
            datetime.date.fromisoformat(source_record["accessed_on"])
    actual = set((REFERENCES / "species").rglob("*.md"))
    for stray in sorted(actual - represented):
        errors.append(f"Fiche non indexée {stray.relative_to(REFERENCES)}")
    errors.extend(check_links())
    if not errors:
        print(f"{len(rows)} références, {len(actual)} fiches, {len(counts)} catégories, 25 priorités.")
        print("Catalogue d’origine, rangs, identifiants, couverture, sources locales et liens relatifs valides.")
    return errors


def lint(path, entries, kind):
    file = read_json(path)
    schema = read_json(ASSETS / f"{kind}.schema.json")
    missing = set(schema["required"]) - file.keys()
    if missing:
        return [f"Champs requis absents: {', '.join(sorted(missing))}"]
    if file["schema_version"] != 1 or not STABLE_ID.fullmatch(file["stable_id"]):
        return ["Version ou identifiant invalide."]
    entry = next((item for item in entries if item["stable_id"] == file["stable_id"]), None)
    if entry is None:
        return [f"Identifiant inconnu dans le catalogue: {file['stable_id']}"]
    issues = []
    if kind == "species-profile":
        for key in ("source_taxon", "source_entry", "rank", "category", "taxonomy_status", "accepted_taxon", "family"):
            if file[key] != entry[key]:
                issues.append(f"Le champ {key} diffère du catalogue.")
        source_ids = [source["id"] for source in file["sources"]]
        if len(set(source_ids)) != len(source_ids):
            issues.append("IDs de sources dupliqués.")
        for section, definition in schema["properties"].items():
            if definition.get("$ref") != "#/$defs/facts" and section != "dimensions_m":
                continue
            for key, fact in file[section].items():
                if set(fact["source_ids"]) - set(source_ids):
                    issues.append(f"{section}.{key}: référence inconnue.")
                if fact["status"] == "verified" and (fact["value"] is None or not fact["source_ids"]):
                    issues.append(f"{section}.{key}: une donnée vérifiée demande une valeur et une source.")
                if fact["status"] in {"unknown", "not_applicable"} and fact["value"] is not None:
                    issues.append(f"{section}.{key}: valeur à laisser nulle.")
                if section == "dimensions_m" and fact["value"] is not None:
                    data = fact["value"]
                    if fact["unit"] != "m" or not 0 <= data["min"] <= data["max"]:
                        issues.append(f"{section}.{key}: plage de longueurs invalide.")
        if file["asset_manifest"] is not None and not safe_relative(file["asset_manifest"]):
            issues.append("Chemin de manifeste invalide.")
    else:
        paths = [file[key] for key in ("source_blend", "model_export", "prefab_ref", "report_ref") if file[key] is not None]
        paths.extend(file["material_refs"] + file["texture_refs"] + [lod["mesh_ref"] for lod in file["lods"]])
        if any(not safe_relative(value) for value in paths):
            issues.append("Les chemins d’assets doivent être relatifs à la racine du dépôt.")
        lods = file["lods"]
        if [lod["level"] for lod in lods] != list(range(len(lods))):
            issues.append("Les LOD doivent être ordonnés et contigus à partir du niveau 0.")
        thresholds = [lod["screen_relative_height"] for lod in lods if lod["screen_relative_height"] is not None]
        if any(lower >= upper for upper, lower in zip(thresholds, thresholds[1:])):
            issues.append("Les seuils écran des LOD doivent décroître.")
    if not issues:
        print(f"Contrôle sémantique OK — {path.name}")
    return issues


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    lookup = sub.add_parser("find", help="chercher une fiche par nom ou alias")
    lookup.add_argument("query")
    listing = sub.add_parser("list", help="lister les fiches d’une catégorie ou les priorités")
    listing.add_argument("--category", type=int, choices=range(1, 12))
    listing.add_argument("--priority", action="store_true")
    audit = sub.add_parser("validate", help="vérifier la couverture et les liens relatifs du skill")
    audit.add_argument("--source", type=Path, help="fichier maître dont l’annexe sera comparée")
    linting = sub.add_parser("lint", help="contrôler la cohérence sémantique d’un profil ou manifeste")
    linting.add_argument("kind", choices=("species-profile", "asset-manifest"))
    linting.add_argument("path", type=Path)
    args = parser.parse_args()
    try:
        doc = read_json(CATALOGUE)
        entries = doc["entries"]
        if args.command == "find":
            matches = find(entries, args.query)
            for entry in matches:
                print_entry(entry)
            return 0 if matches else 1
        if args.command == "list":
            if args.category:
                entries = [entry for entry in entries if entry["category"].startswith(f"{args.category:02}-")]
            if args.priority:
                entries = sorted((entry for entry in entries if entry["priority"]), key=lambda entry: entry["priority"])
            for entry in entries:
                print_entry(entry)
            return 0
        errors = validate(doc, args.source) if args.command == "validate" else lint(args.path, entries, args.kind)
        for error in errors:
            print(error, file=sys.stderr)
        return int(bool(errors))
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Validation interrompue: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
