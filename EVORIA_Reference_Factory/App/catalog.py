"""Import Evoria's authored briefs and build deterministic, species-aware prompts."""

import csv
import hashlib
import random
import re
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

from common import ROOT, key, read_json, write_json

PROMPTS = ROOT / "Prompt_Library"
PROFILES = ROOT / "Species"
# Mission numbers correspond to the authoritative list in the 17 briefs.
TAXA = (
    "quercus_robur", "fagus_sylvatica", "betula_pendula", "pinus_sylvestris",
    "salix_alba", "alnus_glutinosa", "acer_pseudoplatanus", "castanea_sativa",
    "quercus_suber", "olea_europaea", "abies_alba", "larix_decidua",
    "sequoiadendron_giganteum", "ficus_benghalensis", "rhizophora_mangle",
    "ceiba_pentandra", "adansonia_digitata", "prunus_avium",
)
SECTIONS = {
    3: "architecture", 4: "roots", 5: "bark_and_wood", 6: "foliage",
    7: "reproduction", 8: "microhabitats", 9: "weather_and_seasons",
    10: "graphics_pipeline", 11: "materials", 12: "rendering",
    16: "age_and_variants", 17: "validation",
}


def _sections(text):
    pieces = re.split(r"^##\s+(\d+)\.\s+[^\n]+\n", text, flags=re.M)
    return {int(pieces[i]): pieces[i + 1].strip() for i in range(1, len(pieces), 2)}


def _source(path, raw):
    return {"path": path.as_posix() if isinstance(path, Path) else str(path), "sha256": hashlib.sha256(raw).hexdigest()}


def _parse_brief(raw, source, number):
    text = raw.decode("utf-8-sig")
    sections = _sections(text)
    table = dict((name.strip(), value.strip().strip("*\x60")) for name, value in
                 re.findall(r"^\|\s*([^|\n]+)\|\s*([^|\n]+)\|\s*$", sections[2], re.M))
    taxon = table["Espèce"]
    if key(taxon) != TAXA[number - 1]:
        raise ValueError(f"Taxon inattendu pour la mission {number}: {taxon}")
    return {
        "id": key(taxon), "position": number, "scientific": taxon,
        "common": table["Nom français"], "asset_id": table["Modèle principal"],
        "biome": table["Biome cible"], "dimensions": table["Dimensions de départ"],
        "dimensions_scope": "Cible artistique du cahier Evoria",
        "anatomy": {name: sections[idx].split("\n\n")[0] for idx, name in SECTIONS.items()
                    if idx in sections},
        "references": list(dict.fromkeys(re.findall(r"https?://[^\s)]+", sections[2]))),
        "source": source,
    }


def _oak(raw, source):
    text = raw.decode("utf-8-sig")
    table = {name.strip(): [reference.strip(), choice.strip()] for name, reference, choice in
             re.findall(r"^\|\s*([^|\n]+)\|\s*([^|\n]+)\|\s*([^|\n]+)\|\s*$", text, re.M)}
    return {
        "id": TAXA[0], "position": 1, "scientific": "Quercus robur",
        "common": "Chêne pédonculé", "asset_id": "TREE_OAK_HERO_01",
        "biome": "Clairière de forêt tempérée humide",
        "dimensions": table["Port"][1] + " " + table["Écorce et âge"][1],
        "dimensions_scope": "Individu vétéran documenté par Evoria",
        "anatomy": {label: {"botany": table[name][0], "art_direction": table[name][1]}
                    for label, name in (("architecture", "Port"), ("roots", "Racines"),
                                        ("bark_and_wood", "Écorce et âge"), ("foliage", "Feuilles"),
                                        ("reproduction", "Fruit"), ("microhabitats", "Microhabitats"))},
        "references": re.findall(r"https?://[^\s)]+", text),
        "source": source, "benchmark_only": True,
    }


def import_profiles(project, archive=None):
    sources = {}
    briefs = project / "EVORIA_Tree_Library"
    if briefs.is_dir():
        for path in sorted(briefs.glob("[0-9][0-9]_*/README.md")):
            number = int(path.parent.name[:2])
            if 2 <= number <= len(TAXA):
                raw = path.read_bytes()
                sources[number] = (raw, _source(path.relative_to(project), raw))
    if archive:
        with ZipFile(archive) as zip_file:
            for entry in zip_file.infolist():
                member = PurePosixPath(entry.filename)
                number = re.match(r"^(\d\d)_", member.parent.name)
                if member.name.lower() == "readme.md" and number and entry.file_size < 1_000_000:
                    raw = zip_file.read(entry)
                    sources.setdefault(int(number[1]), (raw, _source(f"{archive.name}!/{member}", raw)))
    missing = sorted(set(range(2, len(TAXA) + 1)) - sources.keys())
    oak_path = project / "docs" / "art" / "trees" / "TREE_OAK_HERO_01.md"
    if missing or not oak_path.is_file():
        raise ValueError(f"Cahiers manquants : {missing}. Fiche chêne : {oak_path.is_file()}.")
    with (PROMPTS / "traits.tsv").open(encoding="utf-8", newline="") as stream:
        traits = {row.pop("taxon"): row for row in csv.DictReader(stream, delimiter="\t")}
    raw = oak_path.read_bytes()
    profiles = [_oak(raw, _source(oak_path.relative_to(project), raw))]
    profiles.extend(_parse_brief(*sources[number], number) for number in range(2, len(TAXA) + 1))
    for profile in profiles:
        profile["prompt_traits"] = traits[profile["id"]]
        write_json(PROFILES / (profile["id"] + ".json"), profile)
    return profiles


def load_profiles():
    records = (read_json(path) for path in PROFILES.glob("*.json"))
    return {record["id"]: record for record in sorted(records, key=lambda row: row["position"])}


def categories():
    return read_json(PROMPTS / "categories.json")


def allocation(species, specs):
    quotas = {code: item["quota"] for code, item in specs.items()}
    if species["prompt_traits"]["cycle"] == "mangrove":
        quotas["roots"] += quotas["moss_lichen"] // 2
        quotas["microhabitats"] += quotas["moss_lichen"] - quotas["moss_lichen"] // 2
        quotas["moss_lichen"] = 0
    return quotas


ROOTS = {
    "ficus_benghalensis": [
        ["aerial", "look up from underneath at the branch attachment of fine freely hanging aerial roots"],
        ["prop_column", "include the basal flare of an older woody prop column meeting the ground"],
        ["root_phases", "show thin suspended roots and one thick separately anchored prop column in the same shaded grove"],
        ["aerial_fusion", "show irregular adjacent root columns with a natural contact near an old trunk"],
    ],
    "rhizophora_mangle": [
        ["stilt_arch", "three-quarter close view of an arched stilt root from trunk to mud"],
        ["tidal_forks", "low angle tidal-edge view of forked stilt roots entering silty brackish water"],
        ["branch_stilt", "lateral view of a root descending from a low branch into tidal sediment"],
        ["mud_exposure", "low tide view of progressively tapering stilt roots and visible mud attachment"],
    ],
    "ceiba_pentandra": [
        ["buttress", "three-quarter view of a continuous tall blade-shaped buttress and its trunk junction"],
        ["buttress_apron", "low lateral view of rounded buttress edges extending across forest floor"],
        ["buttress_fold", "close oblique view into the shaded open fold between two large buttresses"],
        ["buried_laterals", "study the transition from the outer buttress root into leaf litter and earth"],
    ],
}
ENGLISH_NAMES = dict(zip(TAXA, (
    "pedunculate oak", "European beech", "silver birch", "Scots pine", "white willow",
    "black alder", "sycamore maple", "sweet chestnut", "cork oak", "European olive",
    "silver fir", "European larch", "giant sequoia", "Indian banyan", "red mangrove",
    "kapok tree", "African baobab", "wild cherry",
)))
FOLIAGE_FOCUS = {
    "quercus_robur": "One obovate and unpointed oak leaf with rounded regular lateral lobes and very short stalk.",
    "fagus_sylvatica": "A single simple UNLOBED beech leaf. One uninterrupted oval blade, pointed tip, gently wavy entire edge. Straight lateral vein pairs on the broad oval blade.",
    "betula_pendula": "A single simple SMALL silver-birch leaf. One triangular blade with a long pointed tip, clear double teeth on both edges and one thin petiole.",
    "pinus_sylvestris": "One pine fascicle in sharp focus. Two slender blue-green needle blades, both emerging together from one small brown papery sheath on a woody pine twig.",
    "salix_alba": "One individual simple white willow leaf in focus. It is a single very long, narrow lance-shaped blade, several times longer than wide, with a finely toothed edge and a tapered tip.",
    "alnus_glutinosa": "One individual simple alder leaf in focus. One round broad obovate blade, shallow notch at its rounded outer tip, separate stalk and real serrate edge.",
    "abies_alba": "Show one flattened comb-like shoot with flat individual silver fir needles and their two pale underside stripes.",
    "larix_decidua": "Show one short shoot with a tuft of many soft individual larch needles radiating from a small woody spur.",
    "ceiba_pentandra": "Show one complete palmate compound leaf. The separate lanceolate leaflets all meet at one point on a single shared petiole.",
    "adansonia_digitata": "Show one complete palmate compound leaf, five to seven visible leaflets meeting at one node of one petiole.",
}
SEASONS = {
    "deciduous": ["spring budbreak with soft new leaves", "full summer foliage", "local autumn leaf colour",
                  "leafless dormant winter architecture"],
    "evergreen": ["fresh spring shoots among older evergreen foliage", "mature summer evergreen foliage",
                  "cold winter light on persistent foliage", "slightly contrasting older and new foliage"],
    "larch": ["soft spring needle tufts", "green summer needles", "golden autumn needle tufts",
              "bare winter twigs and occasional persistent cones"],
    "mediterranean": ["spring evergreen regrowth", "dry summer with persistent leathery foliage",
                      "after autumn rain with persistent foliage", "cool winter light on evergreen leaves"],
    "monsoon": ["subtle growth before the monsoon", "humid monsoon foliage", "mature persistent canopy in drier weather"],
    "mangrove": ["lush foliage during a rainy spell", "persistent foliage and exposed mud at low tide",
                 "mature foliage and partly submerged roots in diffuse light"],
    "tropical_deciduous": ["wet season with full foliage", "dry-season canopy with reduced leaf cover",
                           "fresh foliage after early rains"],
    "savanna": ["wet-season leafy branch tips", "dry-season leafless crown", "new leaves at the onset of rains"],
}
DAY = ("bright overcast natural light", "soft open shade", "filtered cloudy daylight",
       "low angled late-afternoon light without dramatic flare")
VIEWS = {
    "portrait": ("35 mm, camera at human eye level, full height with clear margins",
                 "50 mm, slight three-quarter view from ground level with breathing room",
                 "42 mm, field observation from a slight rise, natural perspective"),
    "landscape": ("35 mm, low oblique viewpoint with informative surrounding terrain",
                  "50 mm, side view, clear relation to the surrounding substrate",
                  "45 mm, natural three-quarter viewpoint, no converging vertical distortion"),
    "square": ("90 mm close-focus lens, main diagnostic surface in focus",
               "105 mm macro lens, oblique plane of focus on the named feature",
               "70 mm close observation with quiet softly blurred background"),
}


def build_prompt(profile, spec, category, index, seed):
    rng = random.Random(seed)
    traits = profile["prompt_traits"]
    cycle = traits["cycle"]
    variants = ROOTS.get(profile["id"], spec["views"]) if category == "roots" else spec["views"]
    subcategory, framing = variants[index % len(variants)]
    age = ["representative mature living specimen", "mature asymmetric specimen",
           "well established younger specimen", "older individual with locally weathered wood"]
    stage = age[index % len(age)] if category in {"age", "silhouette", "trunk", "bark"} else age[0]
    if category in {"deadwood", "moss_lichen"}:
        stage = age[3]
    if category == "age":
        framing = (
            "whole young tree prior to forming a full mature crown",
            "full mature specimen with typical load-bearing branches",
            "full older tree with visible irregularity from natural growth",
            "wide view of an old tree with localized weathering and a living crown",
        )[index % 4]
        stage = ("established juvenile", age[0], "older living specimen", age[3])[index % 4]
    season = ""
    if category == "season":
        seasons = SEASONS[cycle]
        season = seasons[index % len(seasons)]
    elif category == "foliage":
        season = "fresh live foliage in the active growing season"
    weather = ("calm dry surface after mild weather", "slight breeze with stable main structures",
               "cool air, normal moisture")[rng.randrange(3)]
    if category == "weather":
        options = [("after_rain", "recent rain with scattered droplets and visually damp surfaces"),
                   ("humid", "humid air, subtle wet highlights near the base"),
                   ("rain", "light rain and gentle natural darkening of porous surfaces")]
        if cycle in {"deciduous", "evergreen", "larch"}:
            options.append(("winter_snow", "winter with local snow on upper surfaces and the ground"))
        if cycle == "mangrove":
            options[1] = ("high_tide", "rising tide with immersed lower stilt roots and subtle reflections")
        subcategory, weather = options[index % len(options)]
    light = rng.choice(DAY)
    if category == "light":
        lights = [
            ("raking", "low raking side light revealing bark relief and crown structure"),
            ("overcast", "bright overcast skylight with readable material colours"),
            ("dusk", "blue-hour ambient light with an adequately exposed silhouette"),
            ("moonlight", "full moon reflected by thin broken clouds, exposed for the trunk and crown, no artificial light"),
        ]
        subcategory, light = lights[index % len(lights)]
    details = ". ".join(traits[field] for field in spec["traits"])
    note = ""
    if category == "foliage":
        subject = FOLIAGE_FOCUS.get(profile["id"], traits["foliage"])
        framing = f"Document one clearly distinguishable botanical specimen in situ. {subject} {framing.capitalize()}"
    if category == "reproduction":
        # The source's two organ phases are alternatives, to avoid a biologically mixed season.
        phases = re.split(r", or | or ", traits["reproductive"], maxsplit=1)
        details = phases[index % len(phases)].strip()
        note = " Show only the developmental phase described, with a natural attachment."
    if category == "moss_lichen" and cycle in {"mediterranean", "savanna"}:
        framing = "small localized bark encrustation on dry wood in its actual site"
        subcategory = "dry_bark_lichen"
    angle = rng.choice(VIEWS[spec["aspect"]])
    return (
        f"Single photorealistic botanical field photograph of {ENGLISH_NAMES.get(profile['id'], profile['scientific'])} "
        f"({profile['scientific']}) "
        f"({stage}). {framing.capitalize()}. Functional reference for tree modelling. "
        f"Visible traits: {details}. Habitat: {traits['station']}. "
        f"{(season + '. ') if season else ''}{weather.capitalize()}. {light.capitalize()}. "
        f"Framing: {angle}. Anatomical structures separated from background, credible scale, "
        f"natural restrained colours and fine surface variation. Documentary field photography, "
        f"no collage, labels, borders or lettering.{note}"
    ), subcategory
