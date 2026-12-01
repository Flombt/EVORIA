"""Chercher et vérifier les références GEO sans dépendance Python externe."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path, PurePosixPath
import re
import sys
import tempfile
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "references"
CATALOG = REFS / "catalog-index.json"
INDEX = REFS / "catalog-index.md"
ID = re.compile(r"GEO-\d{3,}")
CATEGORY = re.compile(r"\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*")
STATES = ("Planned", "Research", "Modeling", "Material", "Integration", "VisualReview", "Approved", "Blocked")
FITS = ("preferred", "conditional", "alternate", "excluded")
LINK = re.compile(r'(?<!!)\[[^\]]+\]\(([^)\s]+)\)')
ORIGINAL = re.compile(
    r"^- \*\*(GEO-\d{3}) — (.+?)\*\* \((.+?), (P[1-3])\)\. Visuel : (.+?) Usage : (.+)$"
)
SOURCE_SECTION = re.compile(r"^## (\d{2}) — (.+) — (\d+) références$")
SECTION = re.compile(r"^#{1,6}\s+(.+)$", re.MULTILINE)
SCENARIO = re.compile(r'^<a id="(rg-\d{2})"></a>$', re.MULTILINE)
AUDITED_FIELDS = ("geology", "material", "placement", "build", "runtime")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def normalize(value: str) -> str:
    folded = unicodedata.normalize("NFKD", value.casefold())
    return "".join(char for char in folded if not unicodedata.combining(char))


def entry_number(item: dict) -> int:
    return int(item["id"].partition("-")[2])


def snapshot_annex() -> tuple[dict, dict]:
    categories, entries = {}, {}
    category = None
    for line in read(REFS / "source-catalog.md").splitlines():
        if section := SOURCE_SECTION.fullmatch(line):
            category, name, count = section.groups()
            categories[category] = (name, int(count))
        if record := ORIGINAL.fullmatch(line):
            stable_id, name, asset_type, priority, visual, usage = record.groups()
            if category is None or stable_id in entries:
                raise ValueError(f"Annexe: {stable_id} en double ou sans catégorie")
            entries[stable_id] = (category, name, asset_type, priority, visual, usage)
    required = {f"GEO-{i:03d}" for i in range(1, 153)}
    if entries.keys() != required or len(categories) != 12:
        raise ValueError("Annexe: attendu GEO-001 à GEO-152 dans 12 catégories")
    counts = Counter(entry[0] for entry in entries.values())
    if any(counts[key] != count for key, (_, count) in categories.items()):
        raise ValueError("Annexe: comptage par catégorie incohérent")
    return categories, entries


def catalog_path(value: str, prefix: str = "catalog") -> Path:
    relative = PurePosixPath(value)
    if relative.is_absolute() or "\\" in value or ".." in relative.parts or relative.parts[:1] != (prefix,):
        raise ValueError(f"Chemin de catalogue hors de {prefix}: {value}")
    resolved = REFS.joinpath(*relative.parts).resolve()
    if not resolved.is_relative_to((REFS / prefix).resolve()):
        raise ValueError(f"Chemin de catalogue hors de {prefix}: {value}")
    return resolved


def markdown_cell(value: str) -> str:
    return value.replace("|", r"\|").replace("\n", " ")


def format_index(data: dict) -> str:
    labels = {item['id']: item['name'] for item in data['entries']}
    lines = [
        "# Catalogue géologique et des sols d’EVORIA", "",
        "Index lisible issu du [catalogue JSON](catalog-index.json). Les cotes d’asset sont des cibles ajustables",
        "et les classes granulométriques indiquent leur convention. Le pilote de vallée garde son statut de proposition.",
        "Charger la catégorie ou la paire de fichiers visée. [Profils](geology/valley-profiles.md) · "
        "[Contrat et recherche](unity/catalog-contract.md) · [Annexe d’origine](source-catalog.md)", "",
    ]
    for category in data["categories"]:
        rows = [item for item in data["entries"] if item["category"] == category["id"]]
        lines.extend([
            f"## {category['id'][:2]} — {category['name']} ({len(rows)})", "",
            "| ID et nom / alias EN | Type · priorité | Lithologie ou parent | Échelle | Usage | Vallée granitique | Statut | Dossiers |",
            "|---|---|---|---|---|---|---|---|",
        ])
        for item in sorted(rows, key=entry_number):
            values = (
                f"{item['id']} — {item['name']} / {', '.join(item['aliases'])}",
                f"{item['type']} · {item['priority']}",
                ID.sub(lambda match: labels.get(match[0], match[0]), item["lithology"]),
                item["scale"], item["usage"],
                item["profiles"]["valley-granitic"], item["status"],
                f"[Fiche]({item['readme']}) · [Prompt]({item['prompt']})",
            )
            lines.append("| " + " | ".join(markdown_cell(value) for value in values) + " |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def metadata(body: str) -> dict[str, str]:
    """Lire les trois scalaires simples du front matter d'une fiche."""
    fence, separator, after = body.partition("\n---\n")
    lines = fence.splitlines()
    if not separator or not after or not lines or lines.pop(0) != "---":
        raise ValueError("front matter de fiche absent")
    entries = {}
    for line in lines:
        match = re.fullmatch(r"(id|category|priority): ([A-Za-z0-9-]+)", line)
        if not match or match[1] in entries:
            raise ValueError(f"front matter de fiche invalide: {line}")
        entries[match[1]] = match[2]
    return entries


def github_anchors(body: str) -> set[str]:
    anchors = set(re.findall(r'<(?:a|span) id="([^"]+)">', body))
    for title in SECTION.findall(body):
        name = re.sub(r"[^\w -]", "", title.casefold()).replace(" ", "-")
        anchors.add(name)
    return anchors


def check_links() -> list[str]:
    errors, anchor_cache = [], {}
    for doc in sorted(ROOT.rglob("*.md")):
        try:
            body = read(doc)
        except (OSError, UnicodeError) as error:
            errors.append(f"{doc.relative_to(ROOT)}: document illisible: {error}")
            continue
        body = re.sub(r"(?ms)^ *([~\x60]{3,}).*?^ *\1[ \t]*$", "", body)
        for raw in LINK.findall(body):
            parts = urlsplit(raw)
            if parts.scheme in ("https", "http", "mailto"):
                continue
            relative = Path(unquote(parts.path))
            linked = doc if not parts.path else (doc.parent / relative).resolve()
            if parts.scheme or parts.netloc or relative.is_absolute() or not linked.is_relative_to(ROOT.parents[2]):
                errors.append(f"{doc.relative_to(ROOT)}: lien local non relatif au dépôt: {raw}")
                continue
            if not linked.exists():
                errors.append(f"{doc.relative_to(ROOT)}: lien {raw} absent")
            elif parts.fragment and linked.suffix.lower() == ".md":
                if linked not in anchor_cache:
                    try:
                        anchor_cache[linked] = github_anchors(read(linked))
                    except (OSError, UnicodeError) as error:
                        errors.append(f"{doc.relative_to(ROOT)}: cible {raw} illisible: {error}")
                        continue
                if unquote(parts.fragment) not in anchor_cache[linked]:
                    errors.append(f"{doc.relative_to(ROOT)}: ancre {raw} absente")
    return errors


def validate(data: dict) -> list[str]:
    errors = []
    baseline_categories, original = snapshot_annex()
    categories = data["categories"]
    profiles = data["profiles"]
    entries = data["entries"]
    category_ids = {row["id"] for row in categories}
    baseline = {row["id"][:2]: (row["name"], row["baselineCount"]) for row in categories if row["baselineCount"]}
    prefixes = {value[:2] for value in category_ids}
    if len(prefixes) != len(categories) or any(not CATEGORY.fullmatch(value) for value in category_ids):
        errors.append("Catégories: identifiant mal formé ou en double")
    if baseline != baseline_categories:
        errors.append("Catégories: libellés ou effectifs d’origine différents de l’annexe")
    if data["format_version"] != 1 or len(profiles) != len(set(profiles)) or "valley-granitic" not in profiles:
        errors.append("Version ou profils du catalogue incohérents")

    counts = Counter(item["id"] for item in entries)
    errors.extend(f"{stable_id}: ID en double" for stable_id, count in counts.items() if count != 1)
    errors.extend(f"{stable_id}: manquant dans le catalogue" for stable_id in sorted(original.keys() - counts.keys()))
    planned_paths = set()
    seen_pairs = set()
    scenario_anchors = SCENARIO.findall(read(REFS / "validation/scenarios.md"))
    known_scenarios = {anchor.upper() for anchor in scenario_anchors}
    if known_scenarios != {f"RG-{i:02d}" for i in range(1, 45)} or len(scenario_anchors) != 44:
        errors.append("Laboratoire: attendu un ancrage pour chacun des 44 scénarios")
    source_anchors = set(re.findall(r"^## ([a-z0-9-]+)$", read(REFS / "sources.md"), re.MULTILINE))
    signatures = {field: {} for field in AUDITED_FIELDS}
    for item in entries:
        stable_id = item["id"]
        try:
            if not ID.fullmatch(stable_id) or entry_number(item) < 1:
                raise ValueError("format de l’ID invalide")
            if item["category"] not in category_ids or item["priority"] not in ("P1", "P2", "P3"):
                raise ValueError("catégorie ou priorité inconnue")
            if stable_id in original:
                observed = (item["category"][:2], item["name"], item["type"], item["priority"], item["visual"], item["usage"])
                if observed != original[stable_id]:
                    raise ValueError("entrée d’origine modifiée")
            if not all(item[key].strip() for key in ("name", "type", "lithology", "scale", "usage", "evidence")):
                raise ValueError("métadonnées métier incomplètes")
            if not item["aliases"] or not all(alias.strip() for alias in item["aliases"]):
                raise ValueError("alias de recherche absent")
            if item["status"] not in STATES or item["updated"] != date.fromisoformat(item["updated"]).isoformat():
                raise ValueError("statut ou date invalide")
            if item["status"] == "Approved" and not item.get("validation_report"):
                raise ValueError("Approved exige un lien de preuve déclaré")
            if set(item["profiles"]) != set(profiles) or not set(item["profiles"].values()).issubset(FITS):
                raise ValueError("compatibilité incomplète ou inconnue")
            if not set(item["related"]).issubset(counts) or stable_id in item["related"]:
                raise ValueError("relation GEO inconnue ou réflexive")
            if not item["laboratory"] or not set(item["laboratory"]).issubset(known_scenarios):
                raise ValueError("scénario de laboratoire inconnu ou absent")
            if not item["sources"] or not set(item["sources"]).issubset(source_anchors):
                raise ValueError("source inconnue ou absente")
            if not item["guides"] or not all((REFS / guide).is_file() for guide in item["guides"]):
                raise ValueError("guide de famille inconnu ou absent")

            readme = catalog_path(item["readme"])
            prompt = catalog_path(item["prompt"])
            if readme.name != "README.md" or prompt.name != "PROMPT.md" or readme.parent != prompt.parent:
                raise ValueError("paire README/PROMPT dispersée ou inversée")
            if readme.parent.parent.name != item["category"] or not readme.parent.name.startswith(stable_id + "-"):
                raise ValueError("dossier en dehors de sa catégorie ou préfixe ID invalide")
            planned_paths.update((readme, prompt))
            if readme.parent in seen_pairs:
                raise ValueError("dossier déjà attribué à une référence")
            seen_pairs.add(readme.parent)
            readme_body, prompt_body = read(readme), read(prompt)
            if metadata(readme_body) != {key: item[key] for key in ("id", "category", "priority")}:
                raise ValueError("YAML de fiche différent du catalogue")
            if f"# {stable_id} — {item['name']}" not in readme_body or f"# {stable_id} — " not in prompt_body:
                raise ValueError("titre de fiche ou prompt incohérent")
            if "$" + ROOT.name not in prompt_body or "(README.md)" not in prompt_body:
                raise ValueError("le prompt doit invoquer le skill et ouvrir le README")
            for label, key in (("Visuel", "visual"), ("Usage", "usage")):
                if f"- **{label}** {item[key]}\n" not in readme_body:
                    raise ValueError(f"donnée {label.lower()} absente ou changée dans la fiche")
            for source in item["sources"]:
                if f"(../../../sources.md#{source})" not in readme_body:
                    raise ValueError(f"source {source} absente de la fiche")
            if "(PROMPT.md)" not in readme_body or "validation/white-stage.md" not in prompt_body:
                raise ValueError("lien prompt ou studio obligatoire absent")
            for tag in item["laboratory"]:
                if f"scenarios.md#{tag.lower()}" not in readme_body or f"scenarios.md#{tag.lower()}" not in prompt_body:
                    raise ValueError(f"scénario {tag} absent de la paire")
            check_content_signatures(stable_id, readme_body, signatures)
        except (KeyError, OSError, TypeError, ValueError) as error:
            errors.append(f"{stable_id}: {error}")

    on_disk = {p.resolve() for p in (REFS / "catalog").rglob("*.md") if p.name in ("README.md", "PROMPT.md")}
    for orphan in sorted(on_disk - planned_paths):
        errors.append(f"Fichier orphelin: {orphan.relative_to(REFS)}")
    if not INDEX.is_file() or read(INDEX) != format_index(data):
        errors.append("Index Markdown divergent: lancer index --write après vérification des données")
    errors.extend(check_links())
    return errors


def check_content_signatures(stable_id: str, body: str, signatures: dict) -> None:
    labels = {
        "geology": r"(?m)^## Diagnostic et échelle\n\n([^\n]+)",
        "build": r"(?m)^- \*\*Blender\*\* (.+)$",
        "material": r"(?m)^- \*\*PBR, UV et bake\*\* (.+)$",
        "placement": r"(?m)^- \*\*Placement\*\* (.+)$",
        "runtime": r"(?m)^- \*\*Représentation et collisions\*\* (.+)$",
    }
    for field, pattern in labels.items():
        match = re.search(pattern, body)
        if not match:
            raise ValueError(f"section de production absente: {field}")
        rendered = " ".join(normalize(match[1]).split())
        if other := signatures[field].get(rendered):
            raise ValueError(f"section {field} identique à {other}")
        signatures[field][rendered] = stable_id


def print_entry(entry: dict) -> None:
    root = REFS
    print(
        f"{entry['id']} — {entry['name']} / {', '.join(entry['aliases'])}"
        f" | {entry['type']} {entry['priority']} | {entry['status']} | {entry['scale']}"
    )
    print(f"  Fiche: {root / entry['readme']}")
    print(f"  Prompt: {root / entry['prompt']}")
    print(f"  Labo: {', '.join(entry['laboratory'])}")


def find_entries(data: dict, args: argparse.Namespace) -> list[dict]:
    terms = normalize(args.query).split()
    labels = {item['id']: item['name'] for item in data['entries']}
    results = []
    for entry in data["entries"]:
        parent_text = entry["lithology"]
        parent_search = parent_text + " " + ID.sub(lambda match: labels.get(match[0], match[0]), parent_text)
        haystack = normalize(" ".join((entry["id"], entry["name"], *entry["aliases"], parent_search, entry["usage"])))
        if args.category and not entry["category"].startswith(args.category):
            continue
        if args.status and entry["status"] != args.status:
            continue
        if args.profile and entry["profiles"][args.profile] not in (args.compatibility or FITS[:2]):
            continue
        criteria = ((args.lithology, parent_search), (args.scale, entry["scale"]), (args.usage, entry["usage"]))
        if any(query and normalize(query) not in normalize(value) for query, value in criteria):
            continue
        if all(term in haystack for term in terms):
            results.append(entry)
    return sorted(results, key=entry_number)


def write_index(body: str) -> None:
    temp = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", dir=INDEX.parent, encoding="utf-8", newline="\n", delete=False
        ) as handle:
            temp = Path(handle.name)
            handle.write(body)
        temp.replace(INDEX)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    cli = argparse.ArgumentParser(description=__doc__)
    command = cli.add_subparsers(dest="command", required=True)
    finder = command.add_parser("find", help="rechercher par nom, alias, ID ou caractéristique")
    finder.add_argument("query", nargs="?", default="")
    finder.add_argument("--category", help="identifiant ou préfixe numérique tel que 07")
    finder.add_argument("--lithology")
    finder.add_argument("--scale")
    finder.add_argument("--usage")
    finder.add_argument("--profile", help="profil de carte, conserve preferred / conditional par défaut")
    finder.add_argument("--compatibility", action="append", choices=FITS)
    finder.add_argument("--status", choices=STATES)
    finder.add_argument("--limit", default=12, type=int)
    show = command.add_parser("show", help="afficher les chemins et données d’un ID")
    show.add_argument("id")
    command.add_parser("validate", help="auditer annexe, catalogue, paires, liens, scénarios et unicité")
    index = command.add_parser("index", help="afficher ou actualiser la vue Markdown")
    index.add_argument("--write", action="store_true")
    args = cli.parse_args()
    try:
        data = json.loads(read(CATALOG))
        if args.command == "validate":
            errors = validate(data)
            if errors:
                print("\n".join(errors), file=sys.stderr)
                return 1
            total = len(data["entries"])
            print(f"Validation réussie: {total} IDs, {total} README, {total} prompts, "
                  f"{len(data['categories'])} catégories, 44 scénarios et liens locaux résolus.")
        elif args.command == "index":
            body = format_index(data)
            if args.write:
                write_index(body)
                print(INDEX)
            else:
                print(body, end="")
        elif args.command == "show":
            entry = next((item for item in data["entries"] if item["id"] == args.id.upper()), None)
            if entry is None:
                cli.error(f"ID inconnu: {args.id}")
            print_entry(entry)
            print(json.dumps(entry, ensure_ascii=False, indent=2))
        else:
            if args.limit < 1:
                cli.error("--limit doit être positif")
            if args.compatibility and not args.profile:
                cli.error("--compatibility exige --profile")
            if args.profile and args.profile not in data["profiles"]:
                cli.error("profil inconnu. Choix: " + ", ".join(data["profiles"]))
            found = find_entries(data, args)
            print(f"{len(found)} résultat(s), {min(args.limit, len(found))} affiché(s).")
            for entry in found[:args.limit]:
                print_entry(entry)
    except (OSError, KeyError, TypeError, ValueError) as error:
        print(f"Catalogue illisible: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
