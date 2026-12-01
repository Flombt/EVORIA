#!/usr/bin/env python3
"""Browse the WAT catalog and check its documentation and metric port fixtures."""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

SKILL = Path(__file__).resolve().parents[1]
REFERENCES = SKILL / "references"
SCENARIOS = REFERENCES / "validation" / "scenarios.md"
CATALOG = REFERENCES / "catalog-index.json"
INDEX = REFERENCES / "index.md"
ANNEX = REFERENCES / "source-catalog.md"

CATALOG_ENTRY = re.compile(r"^- \*\*(WAT-\d{3}) — (.+?)\*\* \((.+?), (V1|V2|Futur)\)\. (.+)$", re.M)
CATEGORY = re.compile(r"^## (\d{2}) — (.+?) \((\d+)\)\nDossier : " + chr(96)
                      + r"references/catalog/([^/]+)/", re.M)
CASE = re.compile(r"^### (T\d{2}) — ", re.M)
MARKDOWN_LINK = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")
KINDS_WITH_PORTS = {"Reach", "Transition", "Junction", "Fall", "Outlet"}
TOLERANCES = {
    "positionM", "normalAngleDeg", "tangentAngleDeg", "widthM", "stageM",
    "bedM", "areaM2", "depthM", "fluxM3S", "speedMps",
}


def read_json(path):
    def invalid_constant(token):
        raise ValueError(f"{path}: non-finite numeric token {token}")
    return json.loads(path.read_text(encoding="utf-8-sig"), parse_constant=invalid_constant)


def normalize(value):
    decomposed = unicodedata.normalize("NFKD", value.casefold())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def entry_files(entry):
    return [REFERENCES / entry[key] for key in ("readme", "prompt")]


def render_index(data):
    lines = [
        "# Catalogue EVORIA Waterway Library",
        "",
        "152 références, réparties en douze familles. Chaque ligne mène à la fiche et au prompt",
        "de production. Chaque fiche et prompt suit le [standard WAT V2](production/physics-first.md).",
        "V1 désigne un candidat utile pour la première vallée, V2 une extension et Futur un autre",
        "biome ou une méthode avancée. Pour lancer une production, préciser l’ID WAT.",
        "",
        "[Contrats de modules](modular/ports-and-profiles.md) · [Annexe d’origine](source-catalog.md) · "
        "[Vérifications](validation/catalog-checks.md)",
        "",
        "## Familles",
        "",
    ]
    lines.extend(f"- [{c['title']} ({c['count']})](#{c['folder']})" for c in data["categories"])
    for category in data["categories"]:
        folder = category["folder"]
        lines += [
            "",
            f'<a id="{folder}"></a>',
            "",
            f"## {category['number']} — {category['title']}",
            "",
            f"[Guide de production]({category['guide']})",
            "",
            "| Référence | Alias anglais | Type | Priorité | Statut | Production |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for entry in data["entries"]:
            if entry["category"] != folder:
                continue
            anchor = '<a id="' + entry["id"].lower() + '"></a>'
            label = f"{entry['id']} — {entry['name']}"
            links = f"[README]({entry['readme']}) · [PROMPT]({entry['prompt']})"
            lines.append(f"| {anchor}{label} | {entry['alias']} | {entry['kind']} | {entry['priority']} | {entry['status']} | {links} |")
    return "\n".join(lines) + "\n"


def metadata(markdown):
    """Read the skill's YAML subset: top-level keys and string scalars."""
    sections = markdown.split("---\n", maxsplit=2)
    if len(sections) != 3 or sections[0]:
        raise ValueError("front matter delimiter absent")
    result = {}
    for line in sections[1].splitlines():
        key, sep, raw = line.partition(": ")
        if not sep or not re.fullmatch(r"[a-z_]+", key) or key in result:
            raise ValueError(f"invalid or duplicate front matter entry: {line}")
        if raw.startswith('"'):
            result[key] = json.loads(raw)
        elif re.fullmatch(r"[a-zA-Z0-9_-]+", raw):
            result[key] = raw
        else:
            raise ValueError(f"string scalar expected: {line}")
    return result


def headings(text):
    anchors = set(re.findall(r'<a\s+id="([^"]+)"', text))
    for title in re.findall(r"^#+\s+(.+)$", text, re.M):
        anchor = re.sub(r"[^\w -]", "", title.casefold()).replace(" ", "-")
        anchors.add(anchor)
    return anchors


def local_link_errors():
    cache = {}
    for source in SKILL.rglob("*.md"):
        text = source.read_text(encoding="utf-8")
        for raw in MARKDOWN_LINK.findall(text):
            raw = raw.strip("<>")
            url = urlsplit(raw)
            if url.scheme or url.netloc:
                continue
            target = (source.parent / unquote(url.path)).resolve() if url.path else source
            if not target.exists():
                yield f"{source.relative_to(SKILL)}: missing link {raw}"
                continue
            if target.suffix.lower() == ".md" and url.fragment:
                if target not in cache:
                    cache[target] = headings(target.read_text(encoding="utf-8-sig"))
                if unquote(url.fragment) not in cache[target]:
                    yield f"{source.relative_to(SKILL)}: missing anchor {raw}"


def validate_catalog(data):
    errors = []
    entries = data["entries"]
    categories = data["categories"]
    annex = ANNEX.read_text(encoding="utf-8")
    source_entries = CATALOG_ENTRY.findall(annex)
    source_categories = CATEGORY.findall(annex)
    ids = {e["id"] for e in entries}
    cases = CASE.findall(SCENARIOS.read_text(encoding="utf-8"))
    case_ids = set(cases)

    if data["formatVersion"] != 1:
        errors.append("Unexpected catalog schema version")
    if len(entries) != 152 or ids != {f"WAT-{i:03d}" for i in range(1, 153)}:
        errors.append("Catalog must contain WAT-001 to WAT-152 exactly once")
    if len(cases) != 64 or case_ids != {f"T{i:02d}" for i in range(1, 65)}:
        errors.append("Expected all 64 distinct scenarios")
    if len(categories) != 12 or [
        (c["number"], c["title"], str(c["count"]), c["folder"]) for c in categories
    ] != source_categories:
        errors.append("Categories differ from Annex A")
    if [(e["id"], e["name"], e["sourceType"], e["priority"], e["description"])
        for e in entries] != source_entries:
        errors.append("Catalog entries differ from Annex A")
    source_folders = [
        folder for _, _, count, folder in source_categories for _ in range(int(count))
    ]
    if [e["category"] for e in entries] != source_folders:
        errors.append("Entry order or category differs from Annex A")

    actual_files = {p for p in (REFERENCES / "catalog").rglob("*") if p.is_file()}
    expected_files = {p for e in entries for p in entry_files(e)}
    if actual_files != expected_files or len(expected_files) != 304:
        errors.append("Expected exactly one README and one PROMPT per entry")
    if set(p.name for p in (REFERENCES / "catalog").iterdir()) != {c["folder"] for c in categories}:
        errors.append("Unexpected category folder")
    if len({p.parent for p in expected_files}) != 152:
        errors.append("Expected 152 individual entry folders")

    counts = Counter(e["category"] for e in entries)
    for category in categories:
        if counts[category["folder"]] != category["count"]:
            errors.append(f"{category['folder']}: incorrect entry count")

    skills_root = SKILL.parent
    geo = read_json(skills_root / "evoria-advanced-geology-ground-engineering" / "references" / "catalog-index.json")
    flora = read_json(skills_root / "evoria-advanced-forest-flora-engineering" / "references" / "catalog-index.json")
    geology_ids = {row["id"] for row in geo["entries"]}
    schema = read_json(SKILL / "assets" / "module-profile.schema.json")
    kinds = set(schema["properties"]["kind"]["enum"])
    statuses = set(schema["properties"]["status"]["enum"])
    flora_ids = {row["stable_id"] for row in flora["entries"]}
    aquatic_flora_ids = {row["stable_id"] for row in flora["entries"] if row["category"] == "08-aquatic-plants"}
    flora_interfaces = []
    for entry in entries:
        key = entry["id"]
        if entry["kind"] not in kinds or entry["status"] not in statuses:
            errors.append(f"{key}: unknown kind or status")
        readme, prompt = entry_files(entry)
        if readme.name != "README.md" or prompt.name != "PROMPT.md" or readme.parent != prompt.parent:
            errors.append(f"{key}: each pair must share an individual folder")
        if readme.parent.parent.name != entry["category"] or not readme.parent.name.startswith(key + "-"):
            errors.append(f"{key}: folder does not match ID and category")
        if not set(entry["scenarioIds"]) <= case_ids or len(set(entry["scenarioIds"])) < 3:
            errors.append(f"{key}: missing or unknown scenarios")
        if not (REFERENCES / entry["guide"]).is_file():
            errors.append(f"{key}: invalid family guide")
        unknown = set(entry["related"]) - ids - geology_ids - flora_ids
        if unknown or key in entry["related"]:
            errors.append(f"{key}: invalid cross-reference {sorted(unknown)}")
        if entry["kind"] == "FloraInterface":
            flora_interfaces.extend(x for x in entry["related"] if x in aquatic_flora_ids)
            if sum(x in aquatic_flora_ids for x in entry["related"]) != 1:
                errors.append(f"{key}: exactly one aquatic flora reference required")
        if any(not (skills_root / x / "SKILL.md").is_file() for x in entry["skills"]):
            errors.append(f"{key}: an invoked skill is missing")
        if not readme.is_file() or not prompt.is_file():
            continue
        readme_text = readme.read_text(encoding="utf-8")
        try:
            front = metadata(readme_text)
            expected = {field: entry[field] for field in ("id", "category", "kind", "priority", "status")}
            expected.update(source_title=entry["name"], source_type=entry["sourceType"], english_alias=entry["alias"])
            if front != expected:
                errors.append(f"{key}: README metadata differs from index")
        except ValueError as exc:
            errors.append(f"{key}: {exc}")
        prompt_text = prompt.read_text(encoding="utf-8")
        for path, content in ((readme, readme_text), (prompt, prompt_text)):
            if "../../../production/physics-first.md)" not in content:
                errors.append(f"{key}: {path.name} must link to the current WAT production standard")
            if "../../../validation/white-stage.md)" in content:
                errors.append(f"{key}: {path.name} points to a retired viewport proof")
        if f"# {key} " not in prompt_text or "(README.md)" not in prompt_text:
            errors.append(f"{key}: prompt title or README shortcut missing")

    if len(flora_interfaces) != 10 or set(flora_interfaces) != aquatic_flora_ids:
        errors.append("The ten aquatic flora interfaces must cover the original taxa one to one")
    if INDEX.read_text(encoding="utf-8") != render_index(data):
        errors.append("Readable index stale. Run index --write.")
    errors.extend(local_link_errors())
    return errors


def require(condition, message):
    if not condition:
        raise ValueError(message)


def numbers(values):
    return all(isinstance(value, (int, float)) and not isinstance(value, bool)
               and math.isfinite(value) for value in values)


def validate_viewport(viewport, edit_policy):
    first, last = viewport["frameStart"], viewport["frameEnd"]
    require(type(first) is int and type(last) is int and last > first,
            "Viewport needs an ordered frame range")
    fps = viewport["fps"]
    require(numbers([fps]) and fps > 0, "Viewport FPS must be positive")
    require(viewport["status"] in {"NotInspected", "Inspected"}, "Unknown viewport status")
    require(viewport["playback"] in {"Continuous", "Loop", "Transient"}, "Unknown viewport playback")
    for path in viewport.get("cacheDependencies", []):
        parts = path[2:].rstrip("/").split("/")
        require(path.startswith("//") and not any(part in {"", ".", ".."} for part in parts)
                and not (":" in path or chr(92) in path),
                f"Cache must use a portable path inside the delivery folder: {path}")
    parameters = [name for key in ("liveParameters", "recomputeParameters", "rebakeParameters", "fixedParameters")
                  for name in edit_policy[key]]
    require(len(parameters) == len(set(parameters)), "A parameter must have only one editing policy")


def validate_profile(profile):
    """Validate physical invariants in addition to the documented JSON Schema."""
    version = profile["schemaVersion"]
    require(type(version) is int and version in (1, 2) and profile["units"] == "SI",
            "A supported profile version (1 or 2) and SI are required")
    if version == 2:
        validate_viewport(profile["viewport"], profile["editPolicy"])
        require("preview" not in profile, "Version 2 uses viewport inspection")
    require(profile["coordinateConvention"] == "Unity local Y-up; +Z nominal downstream",
            "Unexpected coordinate convention")
    require(bool(profile["verticalDatumId"]), "Declare the vertical datum")
    ports = profile["ports"]
    sections = {section["id"]: section["orderedOffsetsAndBedYM"] for section in profile["crossSections"]}
    require(len(sections) == len(profile["crossSections"]), "Cross-section IDs must be unique")
    require(len(ports) == len({port["id"] for port in ports}), "Port IDs must be unique")
    require(ports or profile["kind"] not in KINDS_WITH_PORTS, "This kind requires at least one port")
    for section_id, points in sections.items():
        require(len(points) >= 2 and all(len(point) == 2 and numbers(point) for point in points),
                f"{section_id}: need ordered metric bed samples")
        require(all(a[0] < b[0] for a, b in zip(points, points[1:])),
                f"{section_id}: bed offsets must be strictly increasing")
    for port in ports:
        label = f"{profile['assetId']}:{port['id']}"
        for key in ("positionM", "outwardNormal", "flowTangent"):
            require(len(port[key]) == 3 and numbers(port[key]), f"{label}: invalid {key}")
        for key in ("outwardNormal", "flowTangent"):
            require(math.isclose(math.hypot(*port[key]), 1.0, abs_tol=1e-5), f"{label}: {key} must be a unit vector")
        quantity_keys = (
            "widthM", "sectionAreaM2", "depthM", "bedYM", "waterYM",
            "outwardDischargeM3S", "outwardMeanSpeedMps",
        )
        require(numbers([port[k] for k in quantity_keys]), f"{label}: non-finite or invalid quantities")
        require(all(port[k] > 0 for k in quantity_keys[:3]), f"{label}: width, depth and area must be positive")
        require(math.isclose(port["positionM"][1], port["waterYM"], abs_tol=1e-6),
                f"{label}: port Y must equal water level")
        require(math.isclose(port["waterYM"] - port["bedYM"], port["depthM"], abs_tol=1e-6),
                f"{label}: depth disagrees with water and bed")
        require(port["crossSectionId"] in sections, f"{label}: unknown cross-section ID")
        q = port["outwardDischargeM3S"]
        v = port["outwardMeanSpeedMps"]
        require(math.isclose(q, v * port["sectionAreaM2"], rel_tol=0.005, abs_tol=1e-7),
                f"{label}: Q must equal A times signed mean speed in this profile")
        require(len(port["fluxRangeM3S"]) == 2 and numbers(port["fluxRangeM3S"]),
                f"{label}: invalid flux range")
        q_min, q_max = port["fluxRangeM3S"]
        require(q_min <= q <= q_max, f"{label}: discharge outside signed range")
        dot = sum(a * b for a, b in zip(port["outwardNormal"], port["flowTangent"]))
        role = port["role"]
        require(role in {"inlet", "outlet", "bidirectional"}, f"{label}: unknown role")
        require(role != "inlet" or (q_max <= 0 and dot < 0), f"{label}: invalid inlet sign")
        require(role != "outlet" or (q_min >= 0 and dot > 0), f"{label}: invalid outlet sign")
        tolerance = port["tolerances"]
        require(set(tolerance) == TOLERANCES and numbers(tolerance.values()) and min(tolerance.values()) > 0,
                f"{label}: invalid connection tolerances")
    for key, bounds in profile["operatingRanges"].items():
        require(len(bounds) == 2 and numbers(bounds) and bounds[0] <= bounds[1], f"{key}: invalid bounds")
    storage = profile.get("storage")
    if storage:
        samples = storage["stageVolumeSamples"]
        stages = [sample["stageYM"] for sample in samples]
        volumes = [sample["volumeM3"] for sample in samples]
        require(len(samples) >= 2 and numbers(stages + volumes),
                "Storage needs at least two finite level and volume samples")
        require(all(a < b for a, b in zip(stages, stages[1:])), "Storage levels must increase")
        require(min(volumes) >= 0 and all(a <= b for a, b in zip(volumes, volumes[1:])),
                "Storage volumes must be nonnegative and monotonic")
        require(stages[0] <= storage["nominalStageYM"] <= stages[-1], "Nominal stage outside storage model")
    state = profile.get("state")
    if state:
        wetness = state.get("wetnessCurve", [])
        times = [point["elapsedS"] for point in wetness]
        ratios = [point["wetnessRatio"] for point in wetness]
        require(numbers(times + ratios), "Wetness curve values must be finite")
        require(all(0 <= value <= 1 for value in ratios), "Wetness ratios outside [0, 1]")
        require(not times or (times[0] >= 0 and all(a < b for a, b in zip(times, times[1:]))),
                "Wetness curve times must be nonnegative and strictly increasing")
        if version == 2 and times and state["timeDomain"] == "PhysicalSeconds":
            viewport = profile["viewport"]
            duration = (viewport["frameEnd"] - viewport["frameStart"]) / viewport["fps"]
            require(times[-1] <= duration + 1e-8, "Timeline does not cover the physical wetness curve")
        require(state.get("queryState") != "Dry" or state.get("hasFreeWater") is False,
                "Dry must explicitly indicate absence of free water")
    if profile["status"] == "Approved":
        if version == 2:
            viewport = profile["viewport"]
            require(viewport["status"] == "Inspected" and viewport.get("inspectionRef"),
                    "Approved requires Blender viewport inspection evidence")
        else:
            require(profile["preview"]["status"] == "Produced" and profile["preview"].get("evidence"),
                    "Approved requires legacy preview evidence")
        require(profile["validation"]["status"] == "Pass" and profile["validation"].get("evidence"),
                "Approved requires validation evidence")


def rotate_y(vec, yaw):
    x, y, z = vec
    angle = math.radians(yaw)
    return (math.cos(angle)*x + math.sin(angle)*z, y, -math.sin(angle)*x + math.cos(angle)*z)


def place_port(port, translation, yaw):
    require(numbers([*translation, yaw]), "Pose values must be finite")
    return {
        **port,
        "positionM": tuple(a + b for a, b in zip(rotate_y(port["positionM"], yaw), translation)),
        "waterYM": port["waterYM"] + translation[1],
        "bedYM": port["bedYM"] + translation[1],
        "outwardNormal": rotate_y(port["outwardNormal"], yaw),
        "flowTangent": rotate_y(port["flowTangent"], yaw),
    }


def angle_deg(a, b, opposite=False, unsigned=False):
    dot = sum(x*y for x, y in zip(a, b))
    if opposite:
        dot = -dot
    if unsigned:
        dot = abs(dot)
    return math.degrees(math.acos(max(-1.0, min(1.0, dot))))


def compare_ports(first, second):
    require(first["connectionClass"] == second["connectionClass"],
            f"Incompatible classes: {first['connectionClass']} and {second['connectionClass']}")
    roles = {first["role"], second["role"]}
    require(len(roles) == 2 or roles == {"bidirectional"}, "Incompatible port roles")
    metrics = {
        "positionM": math.dist(first["positionM"], second["positionM"]),
        "normalAngleDeg": angle_deg(first["outwardNormal"], second["outwardNormal"], opposite=True),
        "tangentAngleDeg": angle_deg(first["flowTangent"], second["flowTangent"],
                                     unsigned="bidirectional" in roles),
        "widthM": abs(first["widthM"] - second["widthM"]),
        "stageM": abs(first["waterYM"] - second["waterYM"]),
        "bedM": abs(first["bedYM"] - second["bedYM"]),
        "areaM2": abs(first["sectionAreaM2"] - second["sectionAreaM2"]),
        "depthM": abs(first["depthM"] - second["depthM"]),
        "fluxM3S": abs(first["outwardDischargeM3S"] + second["outwardDischargeM3S"]),
        "speedMps": abs(first["outwardMeanSpeedMps"] + second["outwardMeanSpeedMps"]),
    }
    return {
        name: (error, min(first["tolerances"][name], second["tolerances"][name]))
        for name, error in metrics.items()
    }


def port_by_id(profile, port_id):
    for port in profile["ports"]:
        if port["id"] == port_id:
            return port
    raise ValueError(f"{profile['assetId']}: unknown port {port_id}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("find", help="find IDs, names, aliases, families or types")
    find.add_argument("terms", nargs="+")
    show = commands.add_parser("show", help="show the files and references for one WAT ID")
    show.add_argument("id")
    index = commands.add_parser("index", help="render the Markdown index from JSON")
    index.add_argument("--write", action="store_true")
    commands.add_parser("validate", help="validate Annex coverage, tests, metadata and local links")
    profile = commands.add_parser("profile", help="check the metric invariants of a module profile")
    profile.add_argument("path", type=Path)
    connect = commands.add_parser("connect", help="compare two posed ports in the same vertical datum")
    connect.add_argument("first", type=Path)
    connect.add_argument("second", type=Path)
    connect.add_argument("--first-port", default="OUT")
    connect.add_argument("--second-port", default="IN")
    for side in ("first", "second"):
        connect.add_argument(f"--{side}-offset", nargs=3, type=float, default=(0, 0, 0), metavar=("X", "Y", "Z"))
        connect.add_argument(f"--{side}-yaw", type=float, default=0.0, metavar="DEG")
    args = parser.parse_args(argv)

    try:
        if args.command == "profile":
            candidate = read_json(args.path)
            validate_profile(candidate)
            print(f"{candidate['assetId']} {candidate['variantId']}: SI invariants and {len(candidate['ports'])} ports OK")
            return 0
        if args.command == "connect":
            first, second = read_json(args.first), read_json(args.second)
            validate_profile(first)
            validate_profile(second)
            require(first["verticalDatumId"] == second["verticalDatumId"], "Different vertical datums")
            a = place_port(port_by_id(first, args.first_port), args.first_offset, args.first_yaw)
            b = place_port(port_by_id(second, args.second_port), args.second_offset, args.second_yaw)
            metrics = compare_ports(a, b)
            print(f"{first['assetId']}:{a['id']} -> {second['assetId']}:{b['id']}")
            for name, (error, tol) in metrics.items():
                print(f"{name}: {error:.6g} (limit {tol:.6g}) {'OK' if error <= tol else 'FAIL'}")
            return 0 if all(error <= tol for error, tol in metrics.values()) else 1

        data = read_json(CATALOG)
        if args.command == "validate":
            errors = validate_catalog(data)
            if errors:
                print("\n".join(errors), file=sys.stderr)
                return 1
            print("152 entries, 12 categories, 152 README, 152 PROMPT and 64 scenarios. Metadata and local links OK.")
            return 0
        if args.command == "index":
            document = render_index(data)
            if args.write:
                INDEX.write_text(document, encoding="utf-8", newline="\n")
                print(INDEX)
            else:
                print(document, end="")
            return 0
        if args.command == "show":
            entry = next((e for e in data["entries"] if e["id"] == args.id.upper()), None)
            require(entry is not None, f"Unknown WAT ID: {args.id}")
            print(f"{entry['id']} — {entry['name']} / {entry['alias']} ({entry['kind']}, {entry['priority']}, {entry['status']})")
            for path in entry_files(entry):
                print(path)
            print(REFERENCES / entry["guide"])
            print("Related:", ", ".join(entry["related"]))
            print("Scenarios:", ", ".join(entry["scenarioIds"]))
            return 0

        terms = [normalize(term) for term in args.terms]
        matches = []
        for e in data["entries"]:
            haystack = normalize(" ".join(e[field] for field in ("id", "name", "alias", "category", "kind", "description")))
            if all(term in haystack for term in terms):
                matches.append(e)
        for e in matches:
            print(f"{e['id']} — {e['name']} / {e['alias']} ({e['priority']}, {e['status']})")
        if not matches:
            print("No matching WAT entry.", file=sys.stderr)
        return 0 if matches else 1
    except (OSError, KeyError, TypeError, ValueError, OverflowError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
