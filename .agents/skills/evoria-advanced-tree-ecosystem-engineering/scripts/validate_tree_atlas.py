"""Validate schema version 1 of the Evoria botanical atlas."""

import argparse
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit


SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
TAXON = re.compile(r"[A-Z][a-z]+ (?:× ?)?[a-z][a-z-]*(?: (?:subsp\.|var\.) [a-z][a-z-]*)?")
TRAITS = (
    "station", "habit", "branching", "roots", "bark", "foliage",
    "reproduction", "season", "associates",
)


def object_at(value, path):
    if not isinstance(value, dict):
        raise ValueError(f"{path} doit être un objet JSON.")
    return value


def text_at(value, path):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{path} doit être un texte non vide.")
    return value


def texts_at(value, path, allow_empty=False):
    if not isinstance(value, list) or (not value and not allow_empty):
        raise ValueError(f"{path} doit être une liste de textes.")
    values = [text_at(item, f"{path}[{index}]") for index, item in enumerate(value)]
    if len(set(values)) != len(values):
        raise ValueError(f"{path} contient un doublon.")
    return values


def https_at(value, path):
    url = urlsplit(text_at(value, path))
    if url.scheme != "https" or not url.hostname:
        raise ValueError(f"{path} doit être une URL HTTPS avec un domaine.")


def known_ids(value, catalog, path, allow_empty=False):
    for identifier in texts_at(value, path, allow_empty):
        if identifier not in catalog:
            raise ValueError(f"{path} contient l’identifiant inconnu {identifier!r}.")


def positive_number_at(value, path):
    if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{path} doit être un nombre fini strictement positif.")
    return value


def validate_profile(value, citations, path):
    profile = object_at(value, path)
    height_path = f"{path}.height_m"
    height = object_at(profile.get("height_m"), height_path)
    kind = height.get("kind")
    top = positive_number_at(height.get("max_m"), f"{height_path}.max_m")
    if kind == "range":
        bottom = positive_number_at(height.get("min_m"), f"{height_path}.min_m")
        if bottom > top:
            raise ValueError(f"{height_path} a une hauteur minimale supérieure au maximum.")
    elif kind != "reported_upper" or "min_m" not in height or height["min_m"] is not None:
        raise ValueError(f"{height_path} doit être une plage 'range' ou une borne 'reported_upper' avec min_m à null.")
    text_at(height.get("context"), f"{height_path}.context")
    known_ids(height.get("source_ids"), citations, f"{height_path}.source_ids")

    for trait in TRAITS:
        trait_path = f"{path}.{trait}"
        row = object_at(profile.get(trait), trait_path)
        text_at(row.get("text"), f"{trait_path}.text")
        basis = row.get("basis")
        if basis not in ("documented", "contextual", "site_dependent", "unknown"):
            raise ValueError(f"{trait_path}.basis doit qualifier la provenance du trait.")
        known_ids(row.get("source_ids"), citations, f"{trait_path}.source_ids", allow_empty=basis == "unknown")


def validate_atlas(value):
    atlas = object_at(value, "atlas")
    version = atlas.get("schema_version")
    if type(version) is not int or version != 1:
        raise ValueError("schema_version doit être l’entier 1.")

    groups = object_at(atlas.get("groups"), "groups")
    citations = object_at(atlas.get("sources"), "sources")
    if not groups or not citations:
        raise ValueError("L’atlas doit définir des groupes et des sources.")
    for key, label in groups.items():
        text_at(label, f"groups.{key}")
    for key, raw_source in citations.items():
        path = f"sources.{key}"
        source = object_at(raw_source, path)
        text_at(source.get("title"), f"{path}.title")
        https_at(source.get("url"), f"{path}.url")

    entries = atlas.get("species")
    if not isinstance(entries, list) or not entries:
        raise ValueError("species doit contenir au moins une fiche.")
    identifiers, names = set(), set()
    documented = 0
    for index, raw_entry in enumerate(entries):
        path = f"species[{index}]"
        entry = object_at(raw_entry, path)
        identifier = text_at(entry.get("id"), f"{path}.id")
        name = text_at(entry.get("scientific_name"), f"{path}.scientific_name")
        if not SLUG.fullmatch(identifier):
            raise ValueError(f"{path}.id doit être un identifiant stable en minuscules.")
        if not TAXON.fullmatch(name):
            raise ValueError(f"{path}.scientific_name doit identifier au moins une espèce.")
        if identifier in identifiers or name in names:
            raise ValueError(f"{path} duplique un identifiant ou un nom scientifique.")
        identifiers.add(identifier)
        names.add(name)

        texts_at(entry.get("common_names"), f"{path}.common_names")
        known_ids(entry.get("groups"), groups, f"{path}.groups")
        known_ids(entry.get("source_ids"), citations, f"{path}.source_ids")
        https_at(entry.get("taxonomy_lookup"), f"{path}.taxonomy_lookup")

        status = entry.get("status")
        if status == "documented":
            validate_profile(entry.get("profile"), citations, f"{path}.profile")
            variants = texts_at(entry.get("variants"), f"{path}.variants")
            if any(not SLUG.fullmatch(variant) for variant in variants):
                raise ValueError(f"{path}.variants doit contenir des identifiants en minuscules.")
            documented += 1
        elif status != "candidate" or "profile" in entry or "variants" in entry:
            raise ValueError(f"{path} doit être une fiche 'documented' ou une entrée 'candidate' sans profil.")

    return len(entries), documented, len(groups)


def reject_constant(value):
    raise ValueError(f"La constante JSON {value} doit être finie.")


def main():
    parser = argparse.ArgumentParser(description="Vérifier un atlas botanique Evoria au format JSON v1.")
    parser.add_argument("atlas", type=Path, help="fichier JSON à vérifier")
    args = parser.parse_args()
    try:
        with args.atlas.open(encoding="utf-8-sig") as source:
            atlas = json.load(source, parse_constant=reject_constant)
        count, documented, groups = validate_atlas(atlas)
    except (OSError, ValueError, OverflowError) as error:
        print(f"Atlas invalide — {error}", file=sys.stderr)
        return 1

    print(f"Atlas valide — {count} taxons, {documented} fiches documentées, {count - documented} candidats et {groups} groupes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
