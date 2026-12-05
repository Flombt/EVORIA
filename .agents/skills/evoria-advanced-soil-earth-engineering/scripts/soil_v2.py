"""Editable Blender tools for EVORIA's physical soil surface.

Use on a metric working mesh and existing component libraries. The methods do
not save files, allocate terrain tiles, create species, or run the preview.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import random

import bpy

SKILL = Path(__file__).resolve().parents[1]
ASSETS = SKILL / "assets"
RELIEF_NAME = "EVORIA Soil Microstructure V2"
MATERIAL_NAME = "EVORIA Soil Surface V2"

RELIEF_FIELDS = {
    "macro_size_m": ("Macro Size (m)", .25, 30.0),
    "macro_relief_m": ("Macro Relief (m)", 0.0, 1.0),
    "aggregate_size_m": ("Aggregate Size (m)", .003, .12),
    "aggregate_relief_m": ("Aggregate Relief (m)", 0.0, .04),
    "pore_depth_m": ("Pore Depth (m)", 0.0, .04),
    "edge_warp": ("Edge Irregularity", 0.0, 1.0),
    "fragmentation": ("Fragmentation", 0.0, 1.0),
    "connectedness": ("Connectedness", 0.0, 1.0),
    "compaction": ("Compaction", 0.0, 1.0),
    "erosion": ("Erosion", 0.0, 1.0),
    "organic_cover": ("Organic Cover", 0.0, 1.0),
    "mineral_exposure": ("Mineral Exposure", 0.0, 1.0),
    "wetness": ("Visual Wetness", 0.0, 1.0),
}

SURFACE_MASKS = {
    "Compaction": "soil_compaction",
    "Erosion": "soil_erosion",
    "Organic Cover": "soil_organic_cover",
    "Mineral Exposure": "soil_mineral_exposure",
    "Visual Wetness": "soil_wetness",
}


def profile(key):
    """Return one editable copy of an artistic starting profile."""
    catalog = json.loads((ASSETS / "soil-v2-profiles.json").read_text(encoding="utf-8"))
    return catalog["profiles"][key]


@dataclass(frozen=True)
class Site:
    key: tuple[str, str, int, int, int, int]
    kind: str
    xy_m: tuple[float, float]
    diameter_m: float
    yaw_rad: float
    emergence: float
    mask_threshold: float


def component_sites(bounds_m, definition, seed, *, variant="main"):
    """Yield candidates for a half-open world rectangle (x0, y0, x1, y1).

    A candidate's dimensions and random choices are independent of extent.
    Profile and variant namespace the candidates of blended surfaces.
    The caller queries the evaluated support, applies ecological masks, and
    resolves footprints and neighbours with the existing placement system.
    """
    x0, y0, x1, y1 = bounds_m
    if not all(map(math.isfinite, bounds_m)) or not (x0 < x1 and y0 < y1):
        raise ValueError("Expected finite, positive XY bounds in metres.")
    namespace = (definition["profile_id"], variant)
    bands = []
    for band, (kind, lo, hi, density, low, high) in enumerate(definition["components"]):
        if not (0 < lo < hi and 0 <= density <= 10000 and 0 <= low <= high <= 1):
            raise ValueError(f"Invalid metric band {band}: {definition['components'][band]}")
        bands.append((kind, math.log(lo), math.log(hi), density, low, high))
    for ix in range(math.floor(x0), math.ceil(x1)):
        for iy in range(math.floor(y0), math.ceil(y1)):
            for band, (kind, lo_log, hi_log, density, low, high) in enumerate(bands):
                source = json.dumps((*namespace, seed, ix, iy, band, kind), ensure_ascii=False).encode("utf-8")
                rng = random.Random(int.from_bytes(hashlib.blake2b(source, digest_size=12).digest(), "big"))
                count = math.floor(density + rng.random())
                for serial in range(count):
                    x, y = ix + rng.random(), iy + rng.random()
                    diameter = math.exp(rng.uniform(lo_log, hi_log))
                    yaw = rng.uniform(0, math.tau)
                    emergence = rng.uniform(low, high)
                    threshold = rng.random()
                    if x0 <= x < x1 and y0 <= y < y1:
                        yield Site((*namespace, ix, iy, band, serial), kind, (x, y), diameter, yaw, emergence, threshold)


class Nodes:
    def __init__(self, tree):
        self.tree = tree

    def add(self, node_type, label, values=None, **properties):
        node = self.tree.nodes.new(node_type)
        node.label = label
        for key, value in properties.items():
            setattr(node, key, value)
        for key, value in (values or {}).items():
            socket = node.inputs[key] if isinstance(key, int) else next(
                item for item in node.inputs if item.name == key and item.enabled
            )
            self.connect(value, socket)
        return node

    def connect(self, value, target):
        if isinstance(value, bpy.types.NodeSocket):
            self.tree.links.new(value, target)
        else:
            target.default_value = value

    def number(self, operation, label, a, b=None):
        values = {0: a} if b is None else {0: a, 1: b}
        return self.add("ShaderNodeMath", label, values, operation=operation).outputs[0]

    def vector(self, operation, label, a, b):
        other = "Scale" if operation == "SCALE" else 1
        return self.add("ShaderNodeVectorMath", label, {0: a, other: b}, operation=operation).outputs["Vector"]

    def remap(self, label, value, in_from, in_to, out_from, out_to):
        node = self.add("ShaderNodeMapRange", label, {
            "Value": value, "From Min": in_from, "From Max": in_to,
            "To Min": out_from, "To Max": out_to,
        }, interpolation_type="SMOOTHSTEP", clamp=True)
        return node.outputs["Result"]

    def clamp(self, label, value, lo=0.0, hi=1.0):
        return self.add("ShaderNodeClamp", label, {"Value": value, "Min": lo, "Max": hi}).outputs["Result"]

    def noise(self, label, position, scale, detail=2.0):
        return self.add("ShaderNodeTexNoise", label, {
            "Vector": position, "Scale": scale, "Detail": detail, "Roughness": .63,
        }, normalize=True).outputs

    def color(self, label, fac, a, b):
        return self.add("ShaderNodeMixRGB", label, {0: fac, 1: a, 2: b}).outputs["Color"]

    def arrange(self):
        # Dependencies precede their consumers. This also keeps branches readable.
        heights = {}
        columns = {}
        for node in self.tree.nodes:
            level = 1 + max((heights.get(link.from_node, -1) for socket in node.inputs
                             for link in socket.links), default=-1)
            position = columns.get(level, 0)
            node.location = (245 * level, -215 * position)
            heights[node] = level
            columns[level] = position + 1


def input_socket(tree, name, kind, value=None, limits=None, description=None):
    socket = tree.interface.new_socket(name=name, in_out="INPUT", socket_type=kind)
    if value is not None:
        socket.default_value = value
    if limits:
        socket.min_value, socket.max_value = limits
    if description:
        socket.description = description
    return socket


def relief_group():
    """Build the shared editable geometry group once per file."""
    group = bpy.data.node_groups.get(RELIEF_NAME)
    if group:
        if group.bl_idname != "GeometryNodeTree" or group.get("evoria_soil_version") != 2:
            raise ValueError(f"{RELIEF_NAME} already names a different group.")
        return group

    group = bpy.data.node_groups.new(RELIEF_NAME, "GeometryNodeTree")
    group.is_modifier = True
    group["evoria_soil_version"] = 2
    input_socket(group, "Surface", "NodeSocketGeometry")
    group.interface.new_socket(name="Surface", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    input_socket(group, "Origin Offset (m)", "NodeSocketVector", (0, 0, 0),
                 description="Translation to the shared metric frame. Local XY axes and unit scale must match.")
    input_socket(group, "Seed Offset (m)", "NodeSocketVector", (0, 0, 0),
                 description="Common domain translation for adjacent tiles.")
    defaults = profile("prairie")["geometry"]
    for key, (title, lo, hi) in RELIEF_FIELDS.items():
        input_socket(group, title, "NodeSocketFloat", defaults[key], (lo, hi))
    g = Nodes(group)
    incoming = g.add("NodeGroupInput", "Paramètres métriques").outputs
    p = g.add("GeometryNodeInputPosition", "Position du support").outputs["Position"]
    xy = g.vector("MULTIPLY", "Repère XY partagé",
                  g.vector("ADD", "Origine de la parcelle", p, incoming["Origin Offset (m)"]), (1, 1, 0))
    plane = g.vector("ADD", "Variation cohérente entre parcelles", xy, incoming["Seed Offset (m)"])
    state = {attribute: g.clamp(label, incoming[label]) for label, attribute in SURFACE_MASKS.items()}
    compact, erosion = state['soil_compaction'], state['soil_erosion']
    span = g.clamp("Pas de motif borné", incoming["Macro Size (m)"], .25, 30)
    big = g.noise("Relief de la matrice", plane, g.number("DIVIDE", "Fréquence du relief", 1., span))["Fac"]
    macro = g.number("MULTIPLY", "Relief général (m)", g.remap("Relief signé", big, 0, 1, -1, 1),
                     g.clamp("Amplitude macro admissible", incoming["Macro Relief (m)"], 0, 1))

    length = g.clamp("Calibre de l’agrégat", incoming["Aggregate Size (m)"], .003, .12)
    domain = g.vector("SCALE", "Coordonnées par taille d’agrégat", plane,
                      g.number("DIVIDE", "Fréquence des mottes", 1., length))
    irregular = g.noise("Contour irrégulier", domain, .81)["Color"]
    warp = g.vector("MULTIPLY", "Domaine horizontal",
                    g.vector("SUBTRACT", "Déplacement centré", irregular, (.5, .5, .5)), (1, 1, 0))
    warp_size = g.remap("Irrégularité des bords", incoming["Edge Irregularity"], 0, 1, .10, .72)
    warp = g.vector("SCALE", "Décalage des limites", warp, warp_size)
    domain = g.vector("ADD", "Domaine fragmenté", domain, warp)
    edges = g.add("ShaderNodeTexVoronoi", "Limites de propositions", {"Vector": domain, "Scale": 1.},
                  feature="DISTANCE_TO_EDGE", voronoi_dimensions="3D").outputs["Distance"]
    lobes = g.noise("Fragmentation secondaire", domain, 3.9, 2.4)["Fac"]
    extent = g.remap("Étendue des faces et contacts", incoming["Connectedness"], 0, 1, .38, .20)
    crest = g.remap("Arêtes courtes et zones liées", edges, .06, extent, -.15, 1.)
    breakups = g.remap("Contraste de fragmentation", incoming["Fragmentation"], 0, 1, .85, .24)
    block = g.number("MULTIPLY", "Agrégats fragmentés", crest,
                     g.remap("Sous-unités irrégulières", lobes, .18, .81, breakups, 1.))
    contact = g.remap("Fentes et interstices ouverts", edges, .013, .12, 1., 0.)
    organic_loose = g.remap("Interstices de matrice avec apport organique", state["soil_organic_cover"], 0, 1, .84, 1.)
    pore_local = g.number("MULTIPLY", "Pores de matrice organo-minérale", organic_loose,
                         g.remap("Ouvertures discontinues", lobes, .35, .63, .18, .89))
    comp_weight = g.remap("Saillies réduites par tassement", compact, 0, 1, 1., .18)
    friability = g.remap("Exposition des structures", erosion, 0, 1, .73, 1.)
    structure = g.number("MULTIPLY", "État de la matrice", comp_weight, friability)
    aperture = g.number("MULTIPLY", "Pores de l’assemblage", contact,
                        g.number("MULTIPLY", "Faciès et ouverture", pore_local, structure))
    relief_max = g.number("MULTIPLY", "Amplitude cohérente au calibre", length, .46)
    pore_max = g.number("MULTIPLY", "Profondeur cohérente au calibre", length, .42)
    relief_depth = g.number("MINIMUM", "Hauteur bornée", relief_max,
                            g.clamp("Hauteur saisie (m)", incoming["Aggregate Relief (m)"], 0, .04))
    pore_depth = g.number("MINIMUM", "Profondeur de pore bornée", pore_max,
                          g.clamp("Profondeur saisie (m)", incoming["Pore Depth (m)"], 0, .04))
    hills = g.number("MULTIPLY", "Relief des agrégats (m)", relief_depth,
                     g.number("MULTIPLY", "Structure locale", block, structure))
    voids = g.number("MULTIPLY", "Profondeur effective (m)", aperture, pore_depth)
    z = g.number("ADD", "Hauteur du support évalué", macro,
                 g.number("SUBTRACT", "Mottes et porosité", hills, voids))
    offset = g.add("ShaderNodeCombineXYZ", "Déplacement vertical", {"Z": z}).outputs[0]
    geometry = g.add("GeometryNodeSetPosition", "Peau de pose", {
        "Geometry": incoming["Surface"], "Offset": offset,
    }).outputs["Geometry"]

    masks = {
        "soil_aggregate": g.remap("Fraction de surface structurée", block, -.15, 1, 0, 1),
        "soil_pore": aperture,
        **state,
        "soil_masks_valid": 1.0,
    }
    for key, field in masks.items():
        geometry = g.add("GeometryNodeStoreNamedAttribute", key, {
            "Geometry": geometry, "Name": key, "Value": field,
        }, data_type="FLOAT", domain="POINT").outputs["Geometry"]
    outgoing = g.add("NodeGroupOutput", "Support et champs de composition")
    g.connect(geometry, outgoing.inputs["Surface"])
    g.arrange()
    return group


def add_relief(surface, definition, *, seed, origin_offset_m=None, fields=None):
    """Attach the geometry group without replacing another modifier.

    Field keys use profile geometry names and values name POINT attributes.
    Set one modifier on the subdivision appropriate to the desired detail.
    """
    if surface.type != "MESH":
        raise TypeError("Soil relief requires a mesh.")
    matrix = surface.matrix_world
    for i in range(3):
        for j in range(3):
            if abs(matrix[i][j] - float(i == j)) > 1e-5:
                raise ValueError("Apply rotation and scale in the shared metric frame first.")
    selected_fields = fields or {}
    config = definition["geometry"]
    for key, (title, lo, hi) in RELIEF_FIELDS.items():
        if not lo <= config[key] <= hi:
            raise ValueError(f"{title} outside {lo}..{hi}")
    for key, attr in selected_fields.items():
        if key not in RELIEF_FIELDS or attr not in surface.data.attributes:
            raise ValueError(f"Unknown soil field or mesh attribute: {key} -> {attr}")
        mask = surface.data.attributes[attr]
        if mask.domain != "POINT" or mask.data_type != "FLOAT":
            raise ValueError(f"{attr} must be a FLOAT on POINT.")
    origin = tuple(matrix.translation) if origin_offset_m is None else tuple(origin_offset_m)
    if len(origin) != 3 or not all(map(math.isfinite, origin)):
        raise ValueError("Expected three finite offset coordinates in metres.")
    rng = random.Random(seed)
    group = relief_group()
    modifier = surface.modifiers.new("EVORIA · Sol microstructuré", "NODES")
    modifier.node_group = group
    sockets = {item.name: item.identifier for item in group.interface.items_tree
               if item.item_type == "SOCKET" and item.in_out == "INPUT"}
    properties = modifier.properties.inputs
    getattr(properties, sockets["Origin Offset (m)"]).value = origin
    getattr(properties, sockets["Seed Offset (m)"]).value = (rng.uniform(-57, 57), rng.uniform(-57, 57), 0)
    for key, (title, _, _) in RELIEF_FIELDS.items():
        item = getattr(properties, sockets[title])
        if key in selected_fields:
            item.type = "ATTRIBUTE"
            item.attribute_name = selected_fields[key]
        else:
            item.value = config[key]
    surface["evoria_soil_version"] = 2
    if "profile_id" not in surface:
        surface["profile_id"] = definition["profile_id"]
    surface["evoria_soil_sampling_seed"] = seed
    return modifier



def linear_color(srgb):
    hex_value = srgb.removeprefix("#")
    channels = [int(hex_value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels), 1.0)


def material_group():
    """Build the reusable dielectric shader and an optical height output in metres."""
    group = bpy.data.node_groups.get(MATERIAL_NAME)
    if group:
        if group.bl_idname != "ShaderNodeTree" or group.get("evoria_soil_version") != 2:
            raise ValueError(f"{MATERIAL_NAME} already names a different group.")
        return group

    group = bpy.data.node_groups.new(MATERIAL_NAME, "ShaderNodeTree")
    group["evoria_soil_version"] = 2
    input_socket(group, "Position (m)", "NodeSocketVector", (0, 0, 0))
    input_socket(group, "Matrix Color", "NodeSocketColor", linear_color("#604b38"))
    input_socket(group, "Organic Color", "NodeSocketColor", linear_color("#362d24"))
    input_socket(group, "Mineral Color", "NodeSocketColor", linear_color("#82715b"))
    for name, value in {
        "Organic Cover": .22, "Mineral Exposure": .18, "Compaction": .24,
        "Visual Wetness": .38, "Retention": .55, "Dry Roughness": .84,
        "Aggregate Mask": .5, "Pore Mask": .0,
        "Color Mix": 0., "Roughness Mix": 0., "Height Mix": 0.,
        "PBR Roughness": .84, "PBR Height": .5,
    }.items():
        input_socket(group, name, "NodeSocketFloat", value, (0, 1))
    input_socket(group, "Grain Size (m)", "NodeSocketFloat", .0014, (.00015, .012))
    input_socket(group, "Microheight (m)", "NodeSocketFloat", .00025, (0, .003))
    input_socket(group, "PBR Color", "NodeSocketColor", linear_color("#604b38"))
    input_socket(group, "Base Normal", "NodeSocketVector", (0, 0, 1))
    group.interface.new_socket(name="Soil BSDF", in_out="OUTPUT", socket_type="NodeSocketShader")
    group.interface.new_socket(name="Optical Height (m)", in_out="OUTPUT", socket_type="NodeSocketFloat")
    g = Nodes(group)
    v = g.add("NodeGroupInput", "Matière, état et échelle").outputs
    p = v["Position (m)"]
    size = g.clamp("Pas optique borné", v["Grain Size (m)"], .00015, .012)
    frequency = g.number("DIVIDE", "Fréquence du grain", 1., size)
    phase = g.noise("Contraste de composition", p, 16., 3.2)["Fac"]
    granules = g.noise("Exposition des particules minérales", p, frequency, 2.2)["Fac"]
    micro = g.noise("Microstructure de peau", g.vector("ADD", "Décalage des micropores", p, (.069, 1.37, 0)), frequency)["Fac"]
    rough = g.noise("Rugosité indépendante de la couleur", p, 146., 1.8)["Fac"]

    mix_accent = g.number("MULTIPLY", "Nuance minérale localisée",
                          g.clamp("Exposition minérale", v["Mineral Exposure"]),
                          g.remap("Fines et minéraux émergents", granules, .32, .78, .12, .98))
    organic = g.number("MULTIPLY", "Émergence organique",
                       g.clamp("Part d’organique visible", v["Organic Cover"]),
                       g.remap("Agrégats et débris humifiés", phase, .22, .76, .50, 1.))
    base = g.color("Phases de la terre fine", mix_accent, v["Matrix Color"], v["Mineral Color"])
    base = g.color("Part organique de la matrice", organic, base, v["Organic Color"])
    base = g.color("Albédo PBR au calibre du témoin", g.clamp("Part de couleur du scan", v["Color Mix"]), base, v["PBR Color"])

    retention = g.clamp("Rétention par composition",
                        g.number("ADD", "Apport organique à la rétention", v["Retention"],
                                 g.number("MULTIPLY", "Rétention additionnelle locale", organic, .12)))
    retained = g.number("MULTIPLY", "Rétention et fraîcheur", v["Visual Wetness"],
                        g.remap("Sensibilité de matière", retention, 0, 1, .34, 1.))
    shade = g.remap("Absorption en fonction de l’eau", retained, 0, 1, 1., .64)
    color = g.vector("SCALE", "Albédo humide sans ombre incorporée", base, shade)
    own_rough = g.number("ADD", "Réponse optique sèche",
                         v["Dry Roughness"], g.remap("Grain de rugosité", rough, 0, 1, -.10, .09))
    own_rough = g.number("SUBTRACT", "Surface tassée", own_rough,
                         g.number("MULTIPLY", "Effet du tassement", v["Compaction"], .075))
    own_rough = g.number("ADD", "Variation organique de rugosité", own_rough,
                         g.number("MULTIPLY", "Granularité des organiques", organic, .045))
    wet_rough = g.remap("Mouillage local", retained, 0, 1, 0, .22)
    own_rough = g.number("SUBTRACT", "Rugosité locale", own_rough, wet_rough)
    texture_weight = g.clamp("Part de rugosité mesurée", v["Roughness Mix"])
    measured = g.number("SUBTRACT", "Rugosité de référence sous état courant", v["PBR Roughness"], wet_rough)
    blend_rough = g.number("ADD", "Rugosité hybride",
                           g.number("MULTIPLY", "Contribution de la carte", texture_weight, measured),
                           g.number("MULTIPLY", "Contribution de la matrice",
                                    g.number("SUBTRACT", "Complément de la carte", 1., texture_weight), own_rough))
    roughness = g.clamp("Rugosité du diélectrique", blend_rough, .28, .99)

    # Real cavities are evaluated on the ground. Only fine surface texture is added here.
    height_from_pbr = g.number("MULTIPLY", "Détail fin de carte",
                                g.number("SUBTRACT", "Hauteur de carte centrée", v["PBR Height"], .5),
                                g.clamp("Part de relief de carte", v["Height Mix"]))
    detail = g.number("ADD", "Peau à deux sources", micro, height_from_pbr)
    detail = g.clamp("Détail de peau borné", detail)
    aperture = g.remap("Détails optiques dans le creux", v["Pore Mask"], 0, 1, 1., .57)
    strength = g.remap("Microrelief des mottes", v["Aggregate Mask"], 0, 1, .58, 1.)
    max_depth = g.number("MULTIPLY", "Amplitude de peau limitée par grain", size, .37)
    amplitude = g.number("MINIMUM", "Amplitude optique (m)", max_depth,
                         g.clamp("Microrelief optique", v["Microheight (m)"], 0, .003))
    amp = g.number("MULTIPLY", "Amplitude selon structure",
                   amplitude, g.number("MULTIPLY", "Réponse locale", strength, aperture))
    physical_height = g.number("MULTIPLY", "Hauteur optique signée (m)", amp,
                               g.number("SUBTRACT", "Niveau de référence", detail, .5))
    normal = g.add("ShaderNodeBump", "Peau des grains et microcavités", {
        "Height": detail, "Distance": amp, "Strength": .8, "Normal": v["Base Normal"],
    }).outputs["Normal"]
    bsdf = g.add("ShaderNodeBsdfPrincipled", "Matrice diélectrique", {
        "Base Color": color, "Roughness": roughness, "Normal": normal,
        "Metallic": 0., "IOR": 1.46, "Specular IOR Level": .40,
    })
    out = g.add("NodeGroupOutput", "Réponse de la matière")
    g.connect(bsdf.outputs["BSDF"], out.inputs["Soil BSDF"])
    g.connect(physical_height, out.inputs["Optical Height (m)"])
    g.arrange()
    return group


def soil_material(definition, *, name=None, textures=None, texture_size_m=None,
                  uv_map="Soil Metric XY", on_instances=False):
    """Create one editable material that uses the shared shader.

    Optional Blender Image keys: color, roughness, normal, height. Data maps
    use Non-Color and tangent normals use +Y. The named UV layer is expressed
    in metres and the physical image dimensions are specified separately.
    """
    sources = textures or {}
    invalid = set(sources).difference(("color", "roughness", "normal", "height"))
    if invalid:
        raise ValueError(f"Unknown soil maps: {sorted(invalid)}")
    if sources and (texture_size_m is None or len(texture_size_m) != 2 or
                    not all(math.isfinite(x) and x > 0 for x in texture_size_m)):
        raise ValueError("Provide the map width and height in metres.")
    for role, image in sources.items():
        if image.colorspace_settings.is_data != (role != "color"):
            raise ValueError(f"{role} image has an incompatible colour space: {image.name}")
    use = definition["surface"]
    for key, lo, hi in (("grain_m", .00015, .012), ("microheight_m", 0., .003),
                        ("dry_roughness", 0., 1.), ("retention", 0., 1.)):
        if not lo <= use[key] <= hi:
            raise ValueError(f"{key} outside {lo}..{hi}")
    tint = {key: linear_color(use[key]) for key in ("earth_srgb", "organic_srgb", "mineral_srgb")}
    core = material_group()
    material = bpy.data.materials.new(name or f"Soil · {definition['profile_id']}")
    material.use_nodes = True
    material.diffuse_color = tint["earth_srgb"]
    material.roughness = use["dry_roughness"]
    material.metallic = 0.
    material["evoria_soil_version"] = 2
    material["profile_id"] = definition["profile_id"]
    material["evoria_optical_detail_m"] = use["grain_m"]
    material.node_tree.nodes.clear()
    g = Nodes(material.node_tree)
    geo = g.add("ShaderNodeNewGeometry", "Repère de surface métrique")
    attribute_type = "INSTANCER" if on_instances else "GEOMETRY"

    def read(name):
        return g.add("ShaderNodeAttribute", name, attribute_type=attribute_type, attribute_name=name).outputs["Fac"]

    valid = g.clamp("Données de sol publiées", read("soil_masks_valid"))
    shape = definition["geometry"]
    inputs = {
        "Position (m)": geo.outputs["Position"], "Base Normal": geo.outputs["Normal"],
        "Matrix Color": tint["earth_srgb"], "Organic Color": tint["organic_srgb"],
        "Mineral Color": tint["mineral_srgb"], "Grain Size (m)": use["grain_m"],
        "Microheight (m)": use["microheight_m"], "Dry Roughness": use["dry_roughness"],
        "Retention": use["retention"],
    }
    for key, name, fallback in (
        ("Organic Cover", "soil_organic_cover", shape["organic_cover"]),
        ("Mineral Exposure", "soil_mineral_exposure", shape["mineral_exposure"]),
        ("Compaction", "soil_compaction", shape["compaction"]),
        ("Visual Wetness", "soil_wetness", shape["wetness"]),
        ("Aggregate Mask", "soil_aggregate", .5),
        ("Pore Mask", "soil_pore", .0),
    ):
        inputs[key] = g.remap(key, valid, 0., 1., fallback, read(name))

    if sources:
        uv = g.add("ShaderNodeUVMap", "UV en mètres du témoin", uv_map=uv_map).outputs["UV"]
        xy = g.vector("MULTIPLY", "Emprise physique de l’échantillon", uv,
                      (1 / texture_size_m[0], 1 / texture_size_m[1], 1.))
        for role, image in sources.items():
            tex = g.add("ShaderNodeTexImage", f"Carte {role} · {image.name}", {"Vector": xy}, image=image)
            if role == "normal":
                n = g.add("ShaderNodeNormalMap", "Normal tangent +Y",
                          {"Color": tex.outputs["Color"], "Strength": .35}, uv_map=uv_map)
                inputs["Base Normal"] = n.outputs["Normal"]
            else:
                channel, weight, strength = {
                    "color": ("PBR Color", "Color Mix", .27),
                    "roughness": ("PBR Roughness", "Roughness Mix", .44),
                    "height": ("PBR Height", "Height Mix", .44),
                }[role]
                inputs[channel], inputs[weight] = tex.outputs["Color"], strength
    node = g.add("ShaderNodeGroup", "Matériau commun de terre", inputs, node_tree=core)
    g.add("ShaderNodeOutputMaterial", "Matière éditable", {"Surface": node.outputs["Soil BSDF"]})
    g.arrange()
    return material
