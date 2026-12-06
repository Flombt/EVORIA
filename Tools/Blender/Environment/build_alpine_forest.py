"""Assemble the EVORIA alpine integration plot in Blender 5.2.

Run in background with --factory-startup --offline-mode --disable-autoexec.
Pass --output after Blender's -- separator. The input library is read only.
"""

import argparse
from dataclasses import dataclass
import gc
import json
from math import cos, exp, hypot, radians, sin
from pathlib import Path
import random
import sys
import time

import bpy
import numpy as np
from mathutils import Quaternion, Vector
from mathutils.noise import noise

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
LIBRARY = REPO / "ASSETS_3D_READY"
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(REPO / ".agents/skills/evoria-advanced-soil-earth-engineering/scripts"))

from nature_tree_grounding import (  # noqa: E402
    RootBand, TreePose, TrunkSection, coordinates, fit_root_member, set_point_field,
    smoothstep,
)
import soil_v2  # noqa: E402

SEED = 487123
SCENE_NAME = "EVORIA · Alpine woodland 10 × 10 m"
GROUND = "SOIL-002 · Alpine forest floor 10 × 10 m"
PERIMETER = "SOIL-002 · Continuous woodland surrounds"
SUN_ELEVATION = 39.0
SUN_HEADING = 308.0  # Azimuth counter-clockwise from world +X.
PLOT = 5.0


@dataclass(frozen=True)
class Tree:
    taxon: str
    x: float
    y: float
    yaw_deg: float
    flare: float
    outer_root: float
    root_height: float
    height: float
    canopy_radius: float
    low_crown: float

    @property
    def source(self):
        return f"EVORIA_{self.taxon}_HD"


TREES = (
    Tree("Acer_Pseudoplatanus", -4.07, .06, 164, .585, .825, .46, 23.441, 9.0, 5.2),
    Tree("Larix_Decidua", -4.46, 4.79, 109, .475, .710, .35, 29.000, 5.3, 3.9),
    Tree("Pinus_Uncinata", -.49, 2.45, -10, .285, .455, .21, 10.728, 3.5, 1.8),
    Tree("Pinus_Cembra", 4.25, -.88, 137, .405, .620, .35, 15.288, 4.9, 3.4),
    Tree("Picea_Abies", 4.29, 4.18, 95, .515, .755, .31, 30.375, 5.2, 1.5),
)


def msg(*args):
    print("EVORIA", *args, flush=True)


def collection(name, parent=None):
    value = bpy.data.collections.new(name)
    if parent is not None:
        parent.children.link(value)
    return value


def mesh_object(name, vertices, faces, owner=None):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.update()
    obj = bpy.data.objects.new(name, data)
    if owner is not None:
        owner.objects.link(obj)
    return obj


def source_file(pattern):
    found = sorted(LIBRARY.glob(pattern))
    if len(found) != 1:
        raise ValueError(f"{pattern}: expected one Blender source, found {found}")
    return found[0]


def append(path, kind, names):
    with bpy.data.libraries.load(str(path), link=False) as (source, target):
        missing = set(names) - set(getattr(source, kind))
        if missing:
            raise ValueError(f"{path.name}: missing {kind} {sorted(missing)}")
        setattr(target, kind, names)
    items = list(getattr(target, kind))
    if not all(item is not None for item in items):
        raise ValueError(f"{path.name}: append incomplete")
    return items


def scene_instance(name, template, owner, position, yaw=0.0, scale=1.0, tilt=None):
    obj = bpy.data.objects.new(name, None)
    obj.instance_type = "COLLECTION"
    obj.instance_collection = template
    obj.empty_display_size = .10
    obj.location = position
    obj.scale = (scale,)*3
    if tilt is None:
        obj.rotation_euler.z = yaw
    else:
        obj.rotation_mode = "QUATERNION"
        obj.rotation_quaternion = tilt @ Quaternion((0, 0, 1), yaw)
    owner.objects.link(obj)
    return obj


def env_noise(x, y, frequency, seed):
    return noise(Vector((x*frequency + 19.31, y*frequency - 45.72, seed)), noise_basis="PERLIN_ORIGINAL")


def bell(x, y, px, py, sx, sy):
    return exp(-((x-px)/sx)**2 - ((y-py)/sy)**2)


def corridor(x, y):
    center = .72 + .84*sin(y*.47 + .63) - .19*y
    span = .62 + .18*sin(y*.66 - .91)
    return exp(-((x-center)/span)**2)


def hills(x, y):
    return (.059*x + .079*y
            + .35*bell(x, y, 3.83, .67, 2.7, 4.4)
            + .42*bell(x, y, -3.8, 3.8, 2.8, 3.0)
            - .23*bell(x, y, -1.85, .58, 1.5, 2.10)
            - .098*corridor(x, y)
            + .075*env_noise(x, y, .49, 5.0)
            + .029*env_noise(x, y, 1.53, 8.3)
            + .009*env_noise(x, y, 5.20, 2.6))


def land_height(x, y):
    z = hills(x, y)
    extent = max(abs(x), abs(y))
    if extent > 6:
        t = min(1., (extent-6)/18)
        t = t*t*(3-2*t)
        z += 1.95*t + 1.10*t*env_noise(x, y, .103, 1.9)
        z += 3.40*bell(x,y,-4.,30.,17.,11.) + 2.9*bell(x,y,15.,27.,13.,14.)
        z += t*2.35*bell(x,y,-16.,15.,12.,11.)
    for tree in TREES:
        distance = hypot(x-tree.x, y-tree.y)
        if distance < tree.outer_root:
            strength = 1.0 - float(smoothstep(tree.flare*.58, tree.outer_root, distance))
            z += .68*strength*(hills(tree.x, tree.y) - z)
    return z


def station(x, y):
    damp = (.35 + .35*bell(x, y, -2.2, .4, 2.05, 2.8)
            + .24*bell(x, y, -1.4, 3.5, 2.0, 1.1)
            + .12*env_noise(x, y, .56, 1.23) - .15*bell(x, y, 3.3, -1.7, 2.2, 2.4))
    mineral = (.12 + .49*bell(x, y, 2.91, .54, 1.75, 4.0)
               + .23*bell(x, y, -3.7, 4.0, 1.4, 1.5))
    track = corridor(x, y)
    return damp, mineral, track


class SurfaceGrid:
    """The evaluated triangles used for placement, with the original XY grid."""

    def __init__(self, x, y, heights, name):
        self.x, self.y, self.heights, self.name = x, y, heights, name

    def inside(self, x, y):
        return (x >= self.x[0]) & (x <= self.x[-1]) & (y >= self.y[0]) & (y <= self.y[-1])

    def sample(self, x, y):
        i = np.clip(np.searchsorted(self.x, x, side="right")-1, 0, len(self.x)-2)
        j = np.clip(np.searchsorted(self.y, y, side="right")-1, 0, len(self.y)-2)
        u = (x - self.x[i]) / (self.x[i+1] - self.x[i])
        v = (y - self.y[j]) / (self.y[j+1] - self.y[j])
        z00 = self.heights[j, i]
        z10 = self.heights[j, i+1]
        z01 = self.heights[j+1, i]
        z11 = self.heights[j+1, i+1]
        return z00 + np.where(u >= v, u*(z10-z00) + v*(z11-z10),
                              u*(z11-z01) + v*(z01-z00))


class Support:
    def __init__(self, grids):
        self.grids = grids

    def z_array(self, x, y):
        x, y = np.broadcast_arrays(np.asarray(x), np.asarray(y))
        z = np.full(x.shape, np.nan)
        for grid in self.grids:
            selection = np.isnan(z) & grid.inside(x, y)
            z[selection] = grid.sample(x[selection], y[selection])
        if not np.all(np.isfinite(z)):
            raise ValueError("The terrain does not cover all requested locations")
        return z

    def z(self, x, y):
        for grid in self.grids:
            if grid.inside(x, y):
                return float(grid.sample(x, y))
        raise ValueError(f"Outside the evaluated terrain: {x:.3f}, {y:.3f}")

    def normal(self, x, y, step=.065):
        return Vector((self.z(x-step, y)-self.z(x+step, y),
                       self.z(x, y-step)-self.z(x, y+step), 2*step)).normalized()

    def selector(self, x, y):
        return next(grid.name for grid in self.grids if grid.inside(x, y))


def forest_soil_grain(material):
    """Additional metric humus and mineral grain inside the common Soil V2 shader."""
    nodes,links = material.node_tree.nodes,material.node_tree.links
    core = next(node for node in nodes if node.type=="GROUP")
    position = next(node for node in nodes if node.type=="NEW_GEOMETRY")
    structure = nodes.new("ShaderNodeTexNoise")
    structure.label = "Humified crumbs at centimetre scale"
    structure.inputs["Scale"].default_value = 46.
    structure.inputs["Detail"].default_value = 3.8
    structure.inputs["Roughness"].default_value = .73
    micro = nodes.new("ShaderNodeTexNoise")
    micro.label = "Millimetric fractions"
    micro.inputs["Scale"].default_value = 338.
    micro.inputs["Detail"].default_value = 2.4
    micro.inputs["Roughness"].default_value = .77
    links.new(position.outputs["Position"],structure.inputs["Vector"])
    links.new(position.outputs["Position"],micro.inputs["Vector"])
    composition = nodes.new("ShaderNodeMixRGB")
    composition.blend_type = "MIX"
    composition.inputs[0].default_value = .46
    links.new(structure.outputs["Fac"],composition.inputs[1])
    links.new(micro.outputs["Fac"],composition.inputs[2])
    pigments = nodes.new("ShaderNodeValToRGB")
    pigments.label = "Humus, woody fines and exposed parent mineral"
    ramp = pigments.color_ramp
    ramp.elements[0].position = .26
    ramp.elements[0].color = soil_v2.linear_color("#30261c")
    ramp.elements[1].position = .79
    ramp.elements[1].color = soil_v2.linear_color("#8b7557")
    ramp.elements.new(.50).color = soil_v2.linear_color("#51402c")
    ramp.elements.new(.64).color = soil_v2.linear_color("#6b583e")
    links.new(composition.outputs["Color"],pigments.inputs[0])
    links.new(pigments.outputs[0],core.inputs["PBR Color"])
    core.inputs["Color Mix"].default_value = .63
    bump = nodes.new("ShaderNodeBump")
    bump.label = "Fine granular attrition between geometric aggregates"
    bump.inputs["Strength"].default_value = .68
    bump.inputs["Distance"].default_value = .0032
    links.new(composition.outputs["Color"],bump.inputs["Height"])
    links.new(position.outputs["Normal"],bump.inputs["Normal"])
    links.new(bump.outputs["Normal"],core.inputs["Base Normal"])
    x,y = core.location
    for node,where in ((structure,(x-810,y+590)),(micro,(x-800,y+295)),(composition,(x-610,y+495)),
                       (pigments,(x-402,y+630)),(bump,(x-210,y+382))):
        node.location=where


def terrain(groups):
    definition = soil_v2.profile("humus")
    definition["geometry"]["aggregate_size_m"] = .035
    definition["geometry"]["aggregate_relief_m"] = .017
    definition["geometry"]["macro_relief_m"] = .021
    definition["geometry"]["pore_depth_m"] = .010
    definition["surface"]["microheight_m"] = .00062
    # Merge a drier, more mineral shoulder through the V2 fields.
    material = soil_v2.soil_material(definition, name="SOIL-002 · Humus, mineral shoulder and wet depressions")
    forest_soil_grain(material)
    surrounds = material.copy()
    surrounds.name = "SOIL-002 · Distant humus and understory"
    nodes = surrounds.node_tree.nodes
    links = surrounds.node_tree.links
    soil = next(node for node in nodes if node.type == "GROUP")
    geo = next(node for node in nodes if node.type == "NEW_GEOMETRY")
    mix = nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MIX"
    mix.inputs[1].default_value = soil.inputs["Matrix Color"].default_value
    mix.inputs[2].default_value = (.077,.110,.030,1.)
    patch = nodes.new("ShaderNodeTexNoise")
    patch.inputs["Scale"].default_value = 1.15
    patch.inputs["Detail"].default_value = 2.
    links.new(geo.outputs["Position"],patch.inputs["Vector"])
    edge = nodes.new("ShaderNodeVectorMath")
    edge.operation = "ABSOLUTE"
    links.new(geo.outputs["Position"],edge.inputs[0])
    separate = nodes.new("ShaderNodeSeparateXYZ")
    links.new(edge.outputs["Vector"],separate.inputs["Vector"])
    distance = nodes.new("ShaderNodeMath")
    distance.operation = "MAXIMUM"
    links.new(separate.outputs["X"],distance.inputs[0])
    links.new(separate.outputs["Y"],distance.inputs[1])
    blend = nodes.new("ShaderNodeMapRange")
    blend.inputs["From Min"].default_value = 5.2
    blend.inputs["From Max"].default_value = 10.4
    links.new(distance.outputs[0],blend.inputs["Value"])
    mask = nodes.new("ShaderNodeMath")
    mask.operation = "MULTIPLY"
    links.new(blend.outputs[0],mask.inputs[0])
    links.new(patch.outputs["Fac"],mask.inputs[1])
    links.new(mask.outputs[0],mix.inputs[0])
    links.new(mix.outputs[0],soil.inputs["Matrix Color"])
    for node, where in ((patch,(-1050,-360)),(edge,(-1360,-600)),(separate,(-1170,-600)),
                       (distance,(-965,-600)),(blend,(-780,-600)),(mask,(-585,-610)),(mix,(-385,-575))):
        node.location = where
    core = np.linspace(-5., 5., 641, dtype=np.float32)
    border = np.r_[np.linspace(5, 8, 46, dtype=np.float32),
                   np.linspace(8.13, 12, 31, dtype=np.float32),
                   np.linspace(12.32, 23, 35, dtype=np.float32),
                   np.linspace(23.62, 46, 37, dtype=np.float32)]
    full = np.r_[-border[:0:-1],core,border[1:]]
    pieces = ((GROUND, core, core, groups["Terrain"]),
              (PERIMETER+" · West", -border[::-1], full, groups["Periphery"]),
              (PERIMETER+" · East", border, full, groups["Periphery"]),
              (PERIMETER+" · North", core, border, groups["Periphery"]),
              (PERIMETER+" · South", core, -border[::-1], groups["Periphery"]))
    made = []
    for name, xs, ys, owner in pieces:
        verts, derived = [], []
        for y in ys:
            for x in xs:
                x, y = float(x), float(y)
                verts.append((x, y, land_height(x,y)))
                damp, mineral, track = station(x, y)
                flecks = env_noise(x,y,1.22,7.40)
                compaction = .107 + .40*track*(.68+.26*flecks)
                cover = max(.13,min(.90, .28 + .58*damp + .18*flecks - .18*track))
                derived.append((damp, mineral, compaction, cover))
        stride = len(xs)
        faces = []
        for i in range(len(ys)-1):
            for j in range(len(xs)-1):
                a = i*stride+j
                faces.extend(((a,a+1,a+stride+1), (a,a+stride+1,a+stride)))
        obj = mesh_object(name, verts, faces, owner)
        obj.data.polygons.foreach_set("use_smooth",np.ones(len(faces), dtype=np.bool_))
        values = np.asarray(derived, dtype=np.float32)
        fields = {}
        for index, field in enumerate(("wetness", "mineral_exposure", "compaction", "organic_cover")):
            key = "station_" + field
            set_point_field(obj.data, key, values[:,index])
            fields[field] = key
        obj.data.materials.append(material if name == GROUND else surrounds)
        soil_v2.add_relief(obj, definition, seed=SEED, fields=fields)
        obj["evoria_ground_surface_id"] = "Alpine-10x10-V01"
        obj["evoria_primary_area_m2"] = 100.0 if name == GROUND else 0.0
        made.append((obj, xs, ys))
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    grids = [SurfaceGrid(xs, ys, coordinates(obj.evaluated_get(graph).data)[:,2].reshape(len(ys),len(xs)).copy(),
                         obj.name) for obj,xs,ys in made]
    msg("SOIL", min(grids[0].heights.flat), max(grids[0].heights.flat))
    return Support(grids), definition


def adapt_bark_materials(model, tree):
    """Retain the master film response and enrich bark only in this assembly."""
    species = tree.taxon.replace("_", " ")
    warmth = {
        "Acer pseudoplatanus": ((.57,.54,.48),(.94,.88,.79)),
        "Larix decidua": ((.49,.33,.23),(.93,.78,.62)),
        "Pinus uncinata": ((.57,.45,.34),(.89,.80,.69)),
        "Pinus cembra": ((.53,.39,.27),(.96,.84,.69)),
        "Picea abies": ((.49,.35,.27),(.94,.82,.71)),
    }
    low, high = warmth[species.capitalize()]
    variants = {}
    for member in model.all_objects:
        if member.type != "MESH":
            continue
        for slot in member.material_slots:
            original = slot.material
            if original is None or not original.use_nodes or "bark" not in original.name.lower():
                continue
            if original in variants:
                slot.material = variants[original]
                continue
            surface = next((node for node in original.node_tree.nodes if node.type == "BSDF_PRINCIPLED"),None)
            if surface is None or not surface.inputs["Base Color"].is_linked:
                continue
            material = original.copy()
            material.name = f"{original.name} · alpine forest response"
            nodes,links = material.node_tree.nodes,material.node_tree.links
            bsdf = nodes[surface.name]
            color = bsdf.inputs["Base Color"]
            old_color = color.links[0].from_socket
            old_normal = bsdf.inputs["Normal"]
            tex = nodes.new("ShaderNodeTexCoord")
            direction = nodes.new("ShaderNodeVectorMath")
            direction.operation = "MULTIPLY"
            direction.inputs[1].default_value = (28.5,26.8,7.3)
            fibers = nodes.new("ShaderNodeTexNoise")
            fibers.inputs["Scale"].default_value = 2.3
            fibers.inputs["Detail"].default_value = 4.7
            fibers.inputs["Roughness"].default_value = .79
            palette = nodes.new("ShaderNodeValToRGB")
            palette.color_ramp.elements[0].position = .26
            palette.color_ramp.elements[0].color = (*low,1.)
            palette.color_ramp.elements[1].position = .76
            palette.color_ramp.elements[1].color = (*high,1.)
            tint = nodes.new("ShaderNodeMixRGB")
            tint.blend_type = "MULTIPLY"
            tint.inputs[0].default_value = .67
            bump = nodes.new("ShaderNodeBump")
            bump.inputs["Strength"].default_value = .44
            bump.inputs["Distance"].default_value = .0032
            links.new(tex.outputs["Object"],direction.inputs[0])
            links.new(direction.outputs[0],fibers.inputs["Vector"])
            links.new(fibers.outputs["Fac"],palette.inputs["Fac"])
            links.new(palette.outputs["Color"],tint.inputs[2])
            links.new(old_color,tint.inputs[1])
            links.new(tint.outputs["Color"],color)
            links.new(fibers.outputs["Fac"],bump.inputs["Height"])
            if old_normal.is_linked:
                links.new(old_normal.links[0].from_socket,bump.inputs["Normal"])
            links.new(bump.outputs["Normal"],old_normal)
            x,y = bsdf.location
            for node, where in ((tex,(x-800,y-430)),(direction,(x-620,y-430)),
                               (fibers,(x-445,y-430)),(palette,(x-270,y-430)),
                               (tint,(x-205,y+210)),(bump,(x-200,y-165))):
                node.location=where
            material["evoria_variant"] = "Restrained pigment and fibre microrelief for scene daylight"
            variants[original] = material
            slot.material = material


def plant_trees(support, groups, library):
    source_dir = LIBRARY / "Trees/Arbre version 2"
    scratch = collection("Root fitting workspace", bpy.context.scene.collection)
    planted, contours, root_checks = [], [], []
    for tree in TREES:
        z = support.z(tree.x, tree.y)
        pose = TreePose(tree.x, tree.y, z, radians(tree.yaw_deg))
        path = source_dir / (tree.source + ".blend")
        model, = append(path, "collections", [tree.source])
        model.name = f"Model · {tree.taxon.replace('_',' ')} · HD terrain variant"
        model["evoria_source_file"] = path.relative_to(REPO).as_posix()
        library.children.link(model)
        root_members = []
        bole_shape = None
        for member in list(model.all_objects):
            if member.type != "MESH":
                continue
            if (not member.name.startswith(("Bole ·", "Wood ·", "Branchwork ·", "Bark ·", "Bark lips"))
                    or min(v[2] for v in member.bound_box) > tree.root_height + .12):
                continue
            member.data.name = f"{tree.taxon} · {member.data.name}"
            scratch.objects.link(member)
            bpy.context.view_layer.update()
            obj_eval = member.evaluated_get(bpy.context.evaluated_depsgraph_get())
            band = RootBand(tree.flare, tree.outer_root, tree.root_height)
            shape, gap, count = fit_root_member(member, obj_eval, pose, support.z_array, band)
            if member.name.startswith("Bole ·"):
                bole_shape = TrunkSection.from_basal_wood(tree.x, tree.y, shape, gap, tree.flare)
            if count:
                root_members.append(member.name)
            scratch.objects.unlink(member)
        adapt_bark_materials(model,tree)
        if bole_shape is None:
            raise ValueError(f"Basal shape unavailable for {tree.taxon}")
        inst = scene_instance(tree.taxon.replace("_"," "), model, groups["Trees"], (tree.x, tree.y, z), pose.yaw)
        inst["evoria_ground_anchor_kind"] = "anatomical_collar"
        inst["evoria_ground_anchor_local_m"] = (0.,0.,0.)
        inst["evoria_ground_surface_id"] = "Alpine-10x10-V01"
        inst["evoria_ground_support_z_m"] = z
        inst["evoria_ground_tolerance_m"] = .002
        inst["evoria_wood_contour_bands_m"] = bole_shape.radii.ravel().tolist()
        inst["evoria_species_nominal_height_m"] = tree.height
        contours.append(bole_shape)
        planted.append((tree, inst))
        root_checks.append({"id":f"{tree.taxon}-collar", "type":"contacts", "object":inst.name,
                            "support":GROUND,"samples":[{"id":"planting datum","anchor":True}]})
        root_checks.append({"id":f"{tree.taxon}-buried-roots","type":"root_burial","object":inst.name,
                            "supports":[grid.name for grid in support.grids],
                            "members":root_members,"max_gap_m":-.018})
        msg("TREE",inst.name, (tree.x,tree.y,round(z,3)), "root members", root_members,
            "basal ranges", np.min(bole_shape.radii,axis=1),np.max(bole_shape.radii,axis=1))
        gc.collect()
    bpy.data.collections.remove(scratch)
    return planted, contours, root_checks


def exposure(x, y):
    # Integrated crown envelopes projected along the current sun direction.
    azimuth = radians(SUN_HEADING)
    vx = cos(azimuth)
    vy = sin(azimuth)
    attenuation = 1.0
    for tree in TREES:
        dx,dy = tree.x-x, tree.y-y
        along = dx*vx+dy*vy
        cross = -dx*vy+dy*vx
        branch_z = max(0.,along)*.78
        vertical = max(0.,min(1.,(branch_z-tree.low_crown+.8)/2.3))
        if along > -tree.canopy_radius*.3 and branch_z < tree.height:
            attenuation *= 1.0 - .79*float(vertical)*exp(-(cross/(tree.canopy_radius*.74))**2)
    return max(.06, attenuation)


def lighting(scene, groups):
    elevation, azimuth = radians(SUN_ELEVATION), radians(SUN_HEADING)
    solar = Vector((cos(elevation)*cos(azimuth),cos(elevation)*sin(azimuth),sin(elevation)))
    light = bpy.data.lights.new(f"Late spring sun · {SUN_ELEVATION:.0f}°", "SUN")
    light.energy = 4.12
    light.angle = radians(.72)
    light.color = (1.0,.964,.867)
    sun = bpy.data.objects.new(light.name,light)
    groups["Lighting"].objects.link(sun)
    sun.rotation_euler = (-solar).to_track_quat("-Z","Y").to_euler()
    world = bpy.data.worlds.new("Alpine daylight · calibrated skylight")
    world.use_nodes = True
    sky = world.node_tree.nodes.new("ShaderNodeTexSky")
    sky.name = "Physical sky · same bearing as sun"
    sky.sky_type = "MULTIPLE_SCATTERING"
    sky.sun_disc = False
    sky.sun_elevation = elevation
    sky.sun_rotation = azimuth
    sky.altitude = 1450.
    sky.air_density = .95
    sky.aerosol_density = .44
    sky.ozone_density = .98
    sky.location = (-310,60)
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Strength"].default_value = .375
    haze = world.node_tree.nodes.new("ShaderNodeHueSaturation")
    haze.label = "Broad diffuse skylight with slight atmospheric neutralization"
    haze.inputs["Saturation"].default_value = .65
    haze.location = (-120,60)
    bg.location = (100,60)
    world.node_tree.nodes.get("World Output").location = (320,60)
    world.node_tree.links.new(sky.outputs["Color"],haze.inputs["Color"])
    world.node_tree.links.new(haze.outputs["Color"],bg.inputs["Color"])
    scene.world = world
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 32
    scene.cycles.preview_samples = 12
    scene.render.preview_pixel_size = '2'
    scene.cycles.use_denoising = True
    scene.cycles.use_preview_denoising = True
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 4
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 5
    scene.render.resolution_x = 1440
    scene.render.resolution_y = 960
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Base Contrast"
    scene.view_settings.exposure = .20
    scene.display.light_direction = tuple(solar)
    scene["evoria_sun_elevation_deg"] = SUN_ELEVATION
    scene["evoria_sun_heading_ccw_from_x_deg"] = SUN_HEADING
    scene["evoria_phenology"] = "Late spring to early summer"
    groups["Atmosphere"]["evoria_atmospheric_source"] = world.name
    return sun



def view_camera(name, owner, eye, target, lens, clip_start=.025):
    data = bpy.data.cameras.new(name)
    camera = bpy.data.objects.new(name, data)
    owner.objects.link(camera)
    camera.location = eye
    camera.rotation_euler = (Vector(target)-Vector(eye)).to_track_quat("-Z","Y").to_euler()
    data.lens = lens
    data.clip_start = clip_start
    data.clip_end = 175.
    data.passepartout_alpha = .9
    return camera


def cameras(scene, owner, support):
    def human(name, xy, target, lens):
        x,y = xy
        z = support.z(x,y)
        camera = view_camera(name, owner, (x,y,z+1.65),target,lens)
        camera["evoria_eye_above_ground_m"] = 1.65
        return camera
    camera = human("01 · Understory entrance · 1.65 m", (.46,-4.90),(.30,2.92,1.18),19.6)
    human("02 · Shaded slope · 1.65 m", (-2.47,-2.83),(2.62,2.76,1.37),25)
    human("03 · Towards the crowns · 1.65 m", (.46,-4.33),(-2.64,.94,7.56),22)
    human("04 · From the ledge · 1.65 m", (2.24,3.54),(-2.01,-1.92,.98),25)
    human("06 · Spruce, spring tips · 1.65 m", (1.21,.45),(4.05,3.82,4.85),29)
    human("07 · Larch through the canopy · 1.65 m", (-3.82,2.24),(-4.42,4.83,7.20),25)
    human("08 · Swiss stone pine · 1.65 m", (1.39,-3.96),(4.11,-.86,7.85),24)
    view_camera("05 · General arrangement", owner, (4.0,-29.4,36.),(-.45,1.3,13.2),27)
    for number, tree in enumerate(TREES, 1):
        for side, bearing in (("downslope", -1.50),("upslope",1.33)):
            d = tree.outer_root + .89
            x,y = tree.x + d*cos(bearing),tree.y + d*sin(bearing)
            view_camera(f"Collar {number:02d} · {tree.taxon.replace('_',' ')} · {side}",
                        owner,(x,y,support.z(x,y)+.48),
                        (tree.x,tree.y,support.z(tree.x,tree.y)+.11),34)
    x,y = -.86,-2.79
    view_camera("PREVIEW_SOIL · 14 cm", owner,(x,y,support.z(x,y)+.14),
                (x-.035,y+.19,support.z(x-.035,y+.19)-.009),43,.006)
    scene.camera = camera
    return camera


def opening_view(camera, *, material=False):
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type != "VIEW_3D":
                continue
            view = area.spaces.active
            view.overlay.show_overlays = False
            view.clip_start = .016
            view.clip_end = 220.
            view.lens = 26.
            view.shading.type = "MATERIAL" if material else "SOLID"
            view.shading.use_scene_world = True
            view.shading.use_scene_lights = True
            view.shading.use_scene_world_render = True
            view.shading.use_scene_lights_render = True
            view.shading.color_type = "MATERIAL"
            view.shading.light = "STUDIO"
            view.shading.use_world_space_lighting = True
            view.shading.studiolight_rotate_z = radians(SUN_HEADING)
            view.shading.show_shadows = True
            view.shading.shadow_intensity = .43
            view.shading.show_cavity = True
            view.shading.cavity_type = "BOTH"
            view.region_3d.view_camera_zoom = 11.0
            view.region_3d.view_perspective = "CAMERA"
            view.region_3d.view_location = (0,0,1.3)
            view.region_3d.view_rotation = camera.rotation_euler.to_quaternion()


def make_scene(args):
    started = time.perf_counter()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = SCENE_NAME
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.view_layers[0].name = "Alpine daylight"
    scene.frame_start = scene.frame_end = 1
    scene["evoria_scope"] = "MODEL_ONLY"
    scene["evoria_plot_xy_bounds_m"] = (-5.,-5.,5.,5.)
    scene["evoria_plot_m2"] = 100.0
    scene["evoria_placement_seed"] = SEED
    labels = {"Terrain":"01 · Terrain", "Trees":"02 · Five alpine masters",
              "Understory":"03 · Understory", "Grass":"04 · Grasses",
              "Flowers":"05 · Wildflowers", "Moss":"06 · Moss",
              "Litter":"07 · Organic debris", "Rocks":"08 · Rocks",
              "Micro":"09 · Soil microstructure", "Lighting":"EVORIA_ENVIRONMENT_LIGHTING",
              "Atmosphere":"11 · Atmosphere", "Cameras":"12 · Inspection cameras",
              "Periphery":"13 · Woodland surrounds"}
    groups = {key:collection(name, scene.collection) for key,name in labels.items()}
    library = collection("14 · Local instance sources", scene.collection)
    scene.view_layers[0].layer_collection.children[library.name].exclude = True
    support, definition = terrain(groups)
    planted, contours, checks = plant_trees(support, groups, library)
    lighting(scene, groups)
    camera = cameras(scene, groups["Cameras"], support)
    from alpine_understory import assemble
    data = assemble(support, definition, contours, groups, library)
    checks.extend(data["checks"])
    profile = {"scene":scene.name,"view_layer":scene.view_layers[0].name,"checks":checks}
    bpy.data.texts.new("EVORIA · NAT-12 profile.json").write(json.dumps(profile,ensure_ascii=False,indent=2))
    bpy.data.texts.new("EVORIA · Inspection").write(
        "Parcelle alpine de 10 × 10 m sur XY [−5, +5], en mètres.\n"
        "Ouverture en vue ombrée de travail. Utiliser Rendu Cycles pour l’éclairage complet au même cadrage.\n"
        "La caméra 01 ouvre la scène à 1,65 m. Les caméras 02–04 inspectent le sous-bois\n"
        "et le couvert. La vue 05 cadre l’ensemble et les vues 06 à 08 isolent les conifères.\n"
        "Les caméras Collar cadrent les cinq implantations. La caméra et le calque PREVIEW_SOIL lisent le sol nu.\n"
        "Le monde et le soleil forment le profil environnemental. AgX est le profil de lecture.\n"
        "Le terrain hors parcelle raccorde les horizons et permet de garder les silhouettes adultes.\n"
        "Les collections HD locales contiennent les variantes de collet. Les maîtres restent en bibliothèque.\n"
        "Les répartitions résolues sont des points éditables portant orientations et indices de prototype.\n"
        "Reproduction avec Tools/Blender/Environment/build_alpine_forest.py\n"
        "Audit avec Tools/Blender/audit_nature.py -- --profile-text 'EVORIA · NAT-12 profile.json'\n")
    opening_view(camera,material=args.material_preview)
    scene.camera = camera
    soil_review = scene.view_layers.new("PREVIEW_SOIL · bare matrix")
    for layer in soil_review.layer_collection.children:
        layer.exclude = layer.name not in {groups[label].name for label in
                                          ("Terrain","Lighting","Micro","Cameras")}
    bpy.ops.outliner.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
    bpy.ops.file.pack_all()
    scene.render.filepath = "//"
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output), compress=True, relative_remap=False)
    data["build_elapsed_s"] = round(time.perf_counter()-started,2)
    data["objects"] = len(bpy.data.objects)
    data["meshes"] = len(bpy.data.meshes)
    data["materials"] = len(bpy.data.materials)
    data["scene_terrain_range_m"] = [float(np.min(support.grids[0].heights)),float(np.max(support.grids[0].heights))]
    data["matched_species"] = [obj.name for _,obj in planted]
    data["unpacked_external_images"] = [i.name for i in bpy.data.images
                                        if i.source == "FILE" and i.filepath and not i.packed_file]
    msg("BUILD",json.dumps(data,ensure_ascii=False,default=str))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--material-preview",action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    if args.output.exists():
        raise FileExistsError(args.output)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    make_scene(args)


if __name__ == "__main__":
    # The companion imports this module while Blender executes this file as __main__.
    sys.modules[Path(__file__).stem] = sys.modules[__name__]
    sys.path.insert(0,str(HERE))
    main()
