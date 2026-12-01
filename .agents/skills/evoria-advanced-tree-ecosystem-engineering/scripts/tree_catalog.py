"""Resolve EVORIA tree IDs and validate the V2 production catalogue."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit
from zipfile import BadZipFile, ZipFile

SKILL = Path(__file__).resolve().parents[1]
REPO = SKILL.parents[2]
REFERENCES = SKILL / "references"
LINK = re.compile(r"\]\(([^)\r\n]+)\)")
ASSET_ID = re.compile(r"TREE_[A-Z0-9_]+_\d{2}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def normalized(value):
    decomposed = unicodedata.normalize("NFKD", value.casefold())
    return re.sub(r"[\W_]+", " ", "".join(c for c in decomposed if not unicodedata.combining(c))).strip()


def names(entry):
    return [entry["assetId"], entry["scientificName"], entry["nameFr"], *entry["aliases"]]


def load_registry():
    records = read_json(REPO / "docs/art/trees/catalog.json")["species"]
    return {m["id"]: m["status"] for taxon in records for m in taxon["models"]}


def lookup(entries, pattern, exact=False):
    key = normalized(pattern)
    if not key:
        return []
    if exact:
        return [entry for entry in entries if any(key == normalized(name) for name in names(entry))]
    return [entry for entry in entries if any(key in normalized(name) for name in names(entry))]


def check_historical(archive_path):
    originals = read_json(REFERENCES / "migration/historical-sources.json")["entries"]
    require(len(originals) == 17 and len({entry["path"] for entry in originals}) == 17,
            "17 sources historiques distinctes attendues")
    for entry in originals:
        bytes_on_disk = (REPO / entry["path"]).read_bytes()
        require(hashlib.sha256(bytes_on_disk).hexdigest() == entry["sha256"], f"Empreinte modifiée: {entry['path']}")
    if archive_path:
        with ZipFile(archive_path) as archive:
            for entry in originals:
                require(archive.read(entry["archiveMember"]) == (REPO / entry["path"]).read_bytes(),
                        f"Le README diffère du membre ZIP: {entry['path']}")
    return originals


def check_links():
    pages = [SKILL / "SKILL.md"]
    pages.extend(REFERENCES.rglob("*.md"))
    pages.extend((SKILL / "assets/templates").glob("*.md"))
    count = 0
    for page in pages:
        for link in LINK.findall(page.read_text(encoding="utf-8-sig")):
            url = urlsplit(link.strip("<>"))
            if not url.scheme and not url.netloc and url.path:
                require((page.parent / unquote(url.path)).exists(), f"Lien local manquant: {page.name} → {link}")
                count += 1
    return count


def verify(entries, archive_path):
    ids, taxa, aliases = set(), set(), set()
    scenarios = re.findall(r"^\|\s*(T[0-9]{2})\s*\|", (REFERENCES / "validation/scenarios.md").read_text(
        encoding="utf-8"), flags=re.M)
    require(len(scenarios) == 48 and set(scenarios) == {f"T{i:02}" for i in range(1, 49)}, "T01–T48 attendus")
    originals = {item["assetId"]: item["path"] for item in check_historical(archive_path)}
    registry = load_registry()
    candidates = []
    for entry in entries:
        asset_id, taxon = entry["assetId"], normalized(entry["scientificName"])
        require(ASSET_ID.fullmatch(asset_id) and asset_id not in ids, f"ID non valide ou répété: {asset_id}")
        require(taxon and taxon not in taxa, f"Taxon répété: {entry['scientificName']}")
        ids.add(asset_id)
        taxa.add(taxon)
        for alias in (value for value in entry["aliases"] if value.startswith("TREE_")):
            require(ASSET_ID.fullmatch(alias) and alias not in aliases, f"Alias répété ou non valide: {alias}")
            aliases.add(alias)
        folder = (REFERENCES / entry["folder"]).resolve()
        require(folder.is_relative_to(REFERENCES / "catalog"), f"Chemin de fiche hors catalogue: {folder}")
        for page in ("README.md", "PROMPT.md"):
            require(asset_id in (folder / page).read_text(encoding="utf-8"), f"ID absent de {page}: {asset_id}")
        profile = read_json(folder / "profile.json")
        for field in ("assetId", "scientificName", "category", "origin"):
            require(entry[field] == profile[field], f"Profil divergent pour {asset_id}, champ {field}")
        require(profile["schemaVersion"] == 2 and profile["sourceEvidence"], f"Profil incomplet: {asset_id}")
        require(set(profile["requiredChecks"]) <= set(scenarios) and profile["requiredChecks"], f"Tests invalides: {asset_id}")
        require(profile["historicalSource"] == originals.get(asset_id), f"Source historique divergente: {asset_id}")
        if entry["origin"] == "alpine-candidate":
            candidates.append(asset_id)
            require(not profile["placement"]["approved"], f"Candidat admis au placement: {asset_id}")
        if profile["placement"]["approved"]:
            require(registry.get(asset_id) == "Approved" and profile["placement"]["profile"],
                    f"Preuves d’admission manquantes: {asset_id}")
    require(not ids & aliases, "Collision entre un ID de fiche et un ID de variante")
    require(set(registry) <= ids | aliases, f"IDs de registre non routés: {sorted(set(registry) - ids - aliases)}")
    expected = {"TREE_NORWAY_SPRUCE_HERO_01", "TREE_SWISS_STONE_PINE_HERO_01", "TREE_MOUNTAIN_PINE_HERO_01"}
    require(set(candidates) == expected, "Trois candidats alpins attendus dans la livraison V2")
    require(set(originals) | {"TREE_OAK_HERO_01"} <= ids, "Les références historiques doivent toutes rester routables")
    return len(scenarios), len(registry), check_links()


def check_manifest(path, root):
    manifest = read_json(path)
    require(isinstance(manifest, dict) and type(manifest.get("schemaVersion")) is int
            and manifest["schemaVersion"] == 1, "Version de manifeste attendue: 1")
    require(ASSET_ID.fullmatch(manifest.get("assetId") or ""), "assetId invalide")
    require(manifest.get("mode") in {"AUDIT", "REPAIR", "CREATE", "VARIANT", "OPTIMIZE"}, "Mode de mission invalide")
    require(isinstance(manifest.get("revision"), str) and manifest["revision"].strip(), "Révision requise")
    records = manifest.get("files")
    require(isinstance(records, list) and records, "Manifeste sans fichier contrôlable")
    source = manifest.get("sourceFile")
    require(isinstance(source, str) and source, "Chemin de source requis")
    seen = set()
    for entry in records:
        require(isinstance(entry, dict), "Fichier de manifeste mal formé")
        name = entry.get("path")
        require(isinstance(name, str) and name and name not in seen, "Chemins manquants ou répétés")
        seen.add(name)
        file = (root / name).resolve()
        require(file.is_relative_to(root) and file.is_file(), f"Fichier absent ou hors du périmètre: {name}")
        require(type(entry.get("bytes")) is int and file.stat().st_size == entry["bytes"], f"Taille divergente: {name}")
        with file.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        require(digest == entry.get("sha256"), f"Empreinte divergente: {name}")
        if entry.get("guid") is not None:
            importer = file.with_name(file.name + ".meta")
            match = re.search(r"^guid:\s*([0-9a-f]{32})", importer.read_text(encoding="utf-8-sig"), re.M)
            require(match and match[1] == entry["guid"], f"GUID divergent: {name}")
    require(source in seen, "La source doit figurer dans files")
    return len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for option in ("find", "show"):
        commands.add_parser(option).add_argument("query")
    command = commands.add_parser("verify")
    command.add_argument("--archive", type=Path, help="ZIP de référence facultatif pour la comparaison octet par octet")
    manifest = commands.add_parser("check-manifest", help="Contrôler un manifeste d’asset déjà renseigné")
    manifest.add_argument("path", type=Path)
    manifest.add_argument("--root", type=Path, default=REPO, help="Racine des fichiers du manifeste")
    args = parser.parse_args()
    try:
        if args.command == "check-manifest":
            count = check_manifest(args.path, args.root.resolve())
            print(f"Manifeste cohérent: {count} fichiers, empreintes et GUID renseignés contrôlés.")
            return 0
        entries = read_json(REFERENCES / "catalog.json")["entries"]
        if args.command == "verify":
            scenarios, models, links = verify(entries, args.archive)
            print(f"{len(entries)} fiches, {models} IDs du registre routés, 17 README vérifiés, {scenarios} scénarios et {links} liens.")
        elif args.command == "find":
            print(json.dumps(lookup(entries, args.query), ensure_ascii=False, indent=2))
        else:
            matches = lookup(entries, args.query, exact=True)
            require(len(matches) == 1, "Recherche non unique ou absente. Utiliser find avec le taxon ou un alias.")
            entry = matches[0]
            paths = [str(REFERENCES / entry["folder"] / filename) for filename in ("README.md", "PROMPT.md", "profile.json")]
            registry = load_registry()
            matched_id = next((name for name in [entry["assetId"], *entry["aliases"]]
                               if normalized(name) == normalized(args.query) and name in registry), None)
            print(json.dumps({**entry, "requestedRegistryId": matched_id,
                              "requestedRegistryStatus": registry.get(matched_id),
                              "availabilityForAssetId": entry["assetId"], "files": paths},
                             ensure_ascii=False, indent=2))
    except (OSError, KeyError, TypeError, BadZipFile, ValueError) as error:
        print(f"Erreur catalogue: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
