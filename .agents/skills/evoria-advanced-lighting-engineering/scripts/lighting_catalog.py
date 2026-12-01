"""Inspect the EVORIA lighting catalogs and verify laboratory run records."""

import argparse
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PROFILE_FIELDS = (
    "Objectif", "Entrées", "Récepteurs", "Direct et diffus", "Ombres",
    "Reflets", "Volume", "Exposition", "Mesures", "Repli", "Acceptation", "Scénarios",
)
SCENARIO_FIELDS = ("Essai", "Préconditions", "Caméra", "Contrôle", "Résultat attendu", "État initial")
QUALITY_PROFILES = {"Performance", "High", "Ultra", "Cinematic"}
PROFILE_BLOCK = re.compile(r"^## (LGT-[0-9]{3}) — ([^\n]+)\n(.*?)(?=^## |\Z)", re.M | re.S)
PROFILE_FIELD = re.compile(r"^- \*\*(.+?)\*\*\. (.+)$", re.M)
LOCAL_LINK = re.compile(r"\]\(([^)\r\n]+)\)")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_ids(entries, expected, label):
    missing = sorted(expected - entries.keys())
    extra = sorted(entries.keys() - expected)
    require(not missing and not extra, f"{label}: absents {missing}, hors catalogue {extra}")


def load_catalogs():
    scenarios = {}
    scenario_text = (ROOT / "references/test-matrix.md").read_text(encoding="utf-8")
    for line in scenario_text.splitlines():
        if not re.match(r"^\|\s*T[0-9]{2}\s*\|", line):
            continue
        scenario_id, *values = [cell.strip() for cell in line.strip("|").split("|")]
        require(scenario_id not in scenarios, f"Scénario répété: {scenario_id}")
        require(len(values) == len(SCENARIO_FIELDS) and all(values), f"Scénario incomplet: {scenario_id}")
        require(values[-1] == "NOT RUN", f"Consigner l'exécution hors du catalogue: {scenario_id}")
        scenarios[scenario_id] = dict(zip(SCENARIO_FIELDS, values))
    validate_ids(scenarios, {f"T{number:02d}" for number in range(1, 65)}, "Scénarios")

    profiles = {}
    linked_scenarios = set()
    profile_text = (ROOT / "references/lighting-profiles.md").read_text(encoding="utf-8")
    for profile_id, title, body in PROFILE_BLOCK.findall(profile_text):
        fields = PROFILE_FIELD.findall(body)
        values = dict(fields)
        require(profile_id not in profiles, f"Profil répété: {profile_id}")
        require(title.strip(), f"Titre manquant: {profile_id}")
        require(len(fields) == len(PROFILE_FIELDS) and set(values) == set(PROFILE_FIELDS)
                and all(map(present, values.values())),
                f"Champs manquants, répétés ou inattendus: {profile_id}")
        scenario_ids = [item.strip() for item in values["Scénarios"].split(",")]
        require(len(set(scenario_ids)) == len(scenario_ids) and set(scenario_ids) <= scenarios.keys(),
                f"Scénarios répétés ou inconnus: {profile_id}")
        linked_scenarios.update(scenario_ids)
        profiles[profile_id] = {"Profil": title.strip(), **values}
    validate_ids(profiles, {f"LGT-{number:03d}" for number in range(1, 37)}, "Profils")
    names = {values["Profil"].casefold() for values in profiles.values()}
    require(len(names) == len(profiles), "Noms de profils en double")
    conditions = {tuple(values[label] for label in PROFILE_FIELDS[:-1]) for values in profiles.values()}
    require(len(conditions) == len(profiles), "Conditions de profil en double")
    require(linked_scenarios == scenarios.keys(), f"Scénarios sans profil: {sorted(scenarios.keys() - linked_scenarios)}")
    return profiles, scenarios


def check_links():
    count = 0
    for page in sorted(ROOT.rglob("*.md")):
        for link in LOCAL_LINK.findall(page.read_text(encoding="utf-8")):
            url = urlsplit(link.strip("<>"))
            if not url.scheme and not url.netloc and url.path:
                target = page.parent / unquote(url.path)
                require(target.exists(), f"{page.relative_to(ROOT)}: lien introuvable {link}")
                count += 1
    return count


def present(value):
    return isinstance(value, str) and bool(value.strip())


def check_run(record_path, profiles, scenarios):
    record = json.loads(record_path.read_text(encoding="utf-8-sig"))
    require(isinstance(record, dict) and type(record.get("schemaVersion")) is int
            and record["schemaVersion"] == 1, "Schéma de relevé attendu: 1")
    scenario_id = record.get("scenarioId")
    require(isinstance(scenario_id, str) and scenario_id in scenarios, "Scénario inconnu")
    profile_id = record.get("lightingProfileId")
    require(isinstance(profile_id, str) and profile_id in profiles, "Profil lumineux inconnu")
    status = record.get("status")
    require(status in ("NOT RUN", "BLOCKED", "PASS", "FAIL"), "Statut d'exécution inconnu")
    require(present(record.get("expected")), "Critère attendu requis")
    if status == "BLOCKED":
        require(present(record.get("blocker")), "Indiquer le prérequis qui bloque l'essai")
    if status in ("NOT RUN", "BLOCKED"):
        return

    config = record.get("configuration")
    require(isinstance(config, dict), "Configuration d'exécution requise")
    require(present(config.get("revisionOrBuild")), "Identifiant de build ou révision requis")
    require(present(config.get("scene")) and present(config.get("camera")),
            "Scène et pose ou trajet requis")
    require(present(config.get("stateSource")) and isinstance(config.get("parameters"), dict),
            "Consigner la source de l'état et les paramètres reproductibles")
    require(config.get("seed") is None or type(config["seed"]) is int, "Seed entier ou null")
    uses_unity = present(config.get("unityVersion"))
    require(uses_unity or present(config.get("blenderVersion")), "Version du moteur requise")
    if uses_unity:
        require(present(config.get("hdrpVersion")) and present(config.get("graphicsApi")),
                "HDRP et API graphique requis pour un essai Unity")
        require(config.get("qualityProfile") in QUALITY_PROFILES, "Profil qualité EVORIA requis")
    require(present(record.get("observed")) and present(record.get("decision")),
            "Consigner l'observation et la décision")

    defects = record.get("defects")
    require(isinstance(defects, list) and all(map(present, defects)), "Défauts décrits dans une liste")
    require(status != "FAIL" or defects, "Un échec doit désigner au moins un défaut")
    measures = record.get("measures")
    require(isinstance(measures, list) and measures, "Ajouter les mesures ou observations structurées")
    for measure in measures:
        require(isinstance(measure, dict) and all(present(measure.get(key)) for key in ("name", "unit", "method")),
                "Chaque mesure possède un nom, une unité et une méthode")
        value = measure.get("value")
        require(present(value) or (type(value) in (int, float) and math.isfinite(value)),
                "Valeur de mesure attendue (numérique finie ou observation textuelle)")

    evidence = record.get("evidence")
    require(isinstance(evidence, list) and evidence, "Ajouter les preuves de l'essai")
    visual = False
    for item in evidence:
        require(isinstance(item, dict) and item.get("kind") in ("image", "video", "data", "log")
                and present(item.get("path")), "Chaque preuve possède un type et un chemin")
        proof = record_path.parent / item["path"]
        require(proof.is_file() and proof.stat().st_size > 0, f"Preuve locale introuvable ou vide: {proof}")
        visual |= item["kind"] in ("image", "video")
    require(visual, "Au moins une image ou vidéo est requise")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="Vérifier catalogues, couverture croisée et liens relatifs")
    for command in ("profile", "scenario"):
        commands.add_parser(command).add_argument("id", help="Identifiant du catalogue")
    commands.add_parser("check-run").add_argument("path", type=Path, help="Fiche d'exécution JSON")
    args = parser.parse_args()
    try:
        profiles, scenarios = load_catalogs()
        if args.command == "check":
            print(f"{len(profiles)} profils, {len(scenarios)} scénarios, {check_links()} liens locaux vérifiés.")
        elif args.command == "check-run":
            check_run(args.path.resolve(), profiles, scenarios)
            print(f"Fiche conforme: {args.path}")
        else:
            catalog = profiles if args.command == "profile" else scenarios
            entry_id = args.id.upper()
            require(entry_id in catalog, f"Identifiant inconnu: {entry_id}")
            print(entry_id)
            for label, value in catalog[entry_id].items():
                print(f"{label} — {value}")
            if args.command == "scenario":
                ids = [key for key, entry in profiles.items() if entry_id in entry["Scénarios"].split(", ")]
                print("Profils associés — " + ", ".join(ids))
    except (OSError, ValueError, TypeError, OverflowError) as error:
        print(f"Erreur: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
