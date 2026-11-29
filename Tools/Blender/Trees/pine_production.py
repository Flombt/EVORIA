"""Assemble, inspect and export the Scots pine authoring scene."""

import json
import math
import random

import bmesh
import bpy
import numpy as np
from mathutils import Vector

from beech_growth import build_rig
from oak_geometry import Axis
from oak_review import base_material, configure_scene, neutral_lighting, render_views
from pine_canopy import instanced_source, placed_canopy
from pine_details import habitats, litter, reproductive
from pine_growth import distal_growth, framework, guide_object
from pine_materials import prepare
from pine_wood import collar, root_station, wood
from produce_oak import collection, locator, save
from produce_scots_pine import reviewed_poses


TREE = "TREE_SCOTS_PINE_HERO_01"
PIVOTS = "COLLISION"
VIEWS = {
    "01-front": ((0, -48, 16), (0, 0, 12.2), 27.0),
    "02-profile": ((48, 0, 16), (0, 0, 12.2), 27.0),
    "03-rear": ((0, 49, 16), (0, 0, 12.2), 27.0),
    "04-three-quarter": ((-16, -35, 8.6), (-0.08, 0, 12.05), 42),
    "05-under": ((2.85, -5.4, 1.70), (0.12, 0, 12.5), 24),
    "06-roots": ((-2.29, -3.13, 0.96), (-0.49, -0.39, 0.16), 44),
    "07-basal-20cm": ((-0.44, -0.52, 1.26), (-0.24, -0.28, 1.25), 36),
    "08-basal-50cm": ((-0.30, -0.84, 1.72), (-0.08, -0.37, 1.60), 42),
    "09-upper-bark": ((2.41, -2.79, 11.95), (-0.26, 0.14, 11.60), 61),
    "10-branch-10m": ((-2.2, -9.8, 16.12), (-0.58, -0.44, 18.02), 38),
    "11-eye-30m": ((4.3, -29.7, 1.7), (0.11, 0, 11.9), 32),
    "12-shoot": ((85.23, -0.38, 0.35), (85, 0, 0.25), 34),
    "13-needle-pairs": ((85.18, -0.11, 0.35), (85, 0, 0.29), 47),
    "14-shoot-underside": ((84.79, 0.25, 0.28), (85, 0, 0.23), 26),
    "15-cones": ((85.23, 0.32, 0.205), (85.162, 0.088, 0.037), 46),
    "16-pollen-bud": ((85.34, 0.24, 0.059), (85.29, 0.117, 0.022), 52),
    "17-rocky-slope": ((-2.29, -3.13, 0.96), (-0.49, -0.39, 0.16), 44),
    "18-flat-station": ((-2.29, -3.13, 0.96), (-0.49, -0.39, 0.16), 44),
}


def print_step(label):
    print(f"Scots Pine | {label}", flush=True)


def design_surface(name, dark, light, scale, rough):
    material = base_material(name, dark, rough)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    geometry = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 6
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.32
    ramp.color_ramp.elements[0].color = (*dark, 1)
    ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[1].color = (*light, 1)
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.026
    bump.inputs["Strength"].default_value = 0.42
    links.new(geometry.outputs["Object"], noise.inputs["Vector"])
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return material


def stage_rocks(owner, profile, ground_height):
    rng = random.Random(profile["seed"] + 129)
    rock = design_surface("Weathered schist", (0.048, 0.049, 0.046), (0.163, 0.174, 0.162), 23, 0.83)
    for index in range(88):
        angle = rng.uniform(0, math.tau)
        radius = rng.uniform(0.72, 4.7)
        x, y = math.cos(angle) * radius, math.sin(angle) * radius
        side = rng.uniform(0.022, 0.19) ** 0.98
        if any(math.dist((x, y), p) < 0.30 for p in [(-1.05, -0.90), (0.92, 0.27), (-0.32, 0.65)]):
            continue
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1)
        stone = bpy.context.object
        stone.name = f"Schist_{index:02d}"
        for prior in list(stone.users_collection):
            prior.objects.unlink(stone)
        owner.objects.link(stone)
        for vertex in stone.data.vertices:
            vertex.co *= rng.uniform(0.81, 1.16)
        stone.location = (x, y, ground_height(x, y)[2] + 0.012)
        stone.scale = (side * rng.uniform(1, 1.68), side * rng.uniform(0.52, 1.15), side * rng.uniform(0.28, 0.63))
        stone.rotation_euler = (rng.uniform(-0.25, 0.25), rng.uniform(-0.25, 0.25), angle)
        stone.data.materials.append(rock)
        for face in stone.data.polygons:
            face.use_smooth = True


def station_audit(trunk, roots, surface, owner, materials, height):
    data = {}
    stem_piece = Axis.make("Trunk", 0, [tuple(row) for row in trunk.guides if row[2] <= 3.6])
    for case, title in enumerate(("Flat", "Slope", "Rocky")):
        fixed = []
        for root in roots:
            guides = []
            for i, (x, y, z, radius) in enumerate(root.guides):
                if case == 1:
                    z += surface(x, y)[case] * min(1.0, i / 2.3)
                guides.append((x, y, z, radius))
            fixed.append(Axis.make(root.name, 1, guides, root=True))
        if case == 1:
            adapted = collar(stem_piece, fixed, materials, height, owner, 0, "Pine_RootStation_Slope")
            adapted.hide_render = True
            adapted.hide_set(True)
        data[title] = {}
        for root in fixed:
            p0, _, radius0 = root.at(0.49)
            p1, _, radius1 = root.at(1)
            surface_at = lambda p: surface(p.x, p.y)[case]
            data[title][root.name] = {
                "mid_root_envelope_m": round(p0.z + radius0 - surface_at(p0), 4),
                "tip_envelope_m": round(p1.z + radius1 - surface_at(p1), 4),
            }
    return data


def collision_and_anchors(trunk, roots, limbs, shoots, owner, reference, material):
    for name, p in (("Anchor_Ground", (0, 0, 0)), ("Anchor_Debris", (-1.3, -0.5, 0.045)),
                    ("Anchor_MoistBark", (-0.29, -0.34, 0.34)), ("Anchor_BarkGraze", (-0.33, -0.25, 1.3)),
                    ("Anchor_Root_SouthWest", (-0.81, -0.70, 0.07))):
        locator(name, p, owner, 0.10)
    for name, limb, f in (("Anchor_Fork", "WestCrook", 0.41), ("Anchor_Perch", "SouthFork", 0.59)):
        branch = next(axis for axis in limbs if axis.name == limb)
        p, _, radius = branch.at(f)
        locator(name, (p.x, p.y, p.z + radius), owner, 0.14)
    for name, limb, offset in (("Anchor_SpringPollen", "LowerSouth", 0.048), ("Anchor_WinterBud", "LowerNorthEast", 0.36)):
        point, direction, scale, _, _, _ = next(shoot for shoot in shoots if shoot[4] == limb and shoot[3] == 4)
        anchor = locator(name, point + direction * (scale * offset), owner, 0.055)
        anchor.rotation_euler = direction.to_track_quat("Z", "Y").to_euler()
    # Exported points keep capsule geometry independent of Unity's axis conversion.
    for name, axis, start, end in [("TrunkBase", trunk, 0.035, 0.195), ("TrunkMid", trunk, 0.181, 0.412),
                                   ("TrunkUpper", trunk, 0.404, 0.665),
                                   *((root.name, root, 0.17, 0.74) for root in roots[:3])]:
        for suffix, f in (("A", start), ("B", end)):
            p, _, _ = axis.at(f)
            locator(f"COL_{name}_{suffix}", p, owner, 0.052)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(2.9, 0.0, 0.50))
    marker = bpy.context.object
    marker.name = "Pine_UnitReference_1m"
    for prior in list(marker.users_collection):
        prior.objects.unlink(marker)
    reference.objects.link(marker)
    marker.data.materials.append(material)
    for v in marker.data.vertices:
        v.co.x *= 0.21
        v.co.y *= 0.36
    reference.hide_render = True


def macro_setup(objects, review):
    props = [(bpy.data.objects["Annual_Shoot_02"], (85.0, 0.0, 0.075)),
             (objects[0], (85.133, 0.086, 0.022)), (objects[2], (85.205, 0.099, 0.023)),
             (objects[3], (85.281, 0.123, 0.023)), (objects[4], (85.315, 0.114, 0.018))]
    for source, p in props:
        obj = source.copy()
        review.objects.link(obj)
        obj.name = source.name + " Study"
        obj.location = p
    chip = bpy.data.objects["Pine_Bark_Chips"].copy()
    review.objects.link(chip)
    chip.location = (85.25, 0.35, 0.012)


def production(profile, args, overrides):
    print_step("PBR and projected needle atlas")
    materials, height = prepare(args.output, profile, args.scratch / "scans", args.prepared_maps)
    materials["PineGround"] = design_surface("Gravel and organic horizons", (0.043, 0.034, 0.021), (0.181, 0.144, 0.103), 5.6, 0.89)
    authors = collection("SOURCE_GUIDES")
    high = collection("HIGH_POLY")
    runtime = collection(TREE)
    levels = [collection(f"GAME_LOD{i}", runtime) for i in range(3)]
    attachments = collection("OPTIONAL_ATTACHED", runtime)
    collision = collection(PIVOTS, runtime)
    reference = collection("UNIT_REFERENCE", runtime)
    library = collection("FOLIAGE_MODULES")
    accessories = collection("ACCESSORIES")
    root_mods = collection("ROOT_MODULES")
    stage = collection("REVIEW")
    rocks = collection("ROCKY_SUBSTRATE", stage)
    trunk, roots, limbs = framework(profile, overrides)
    distal, shoots = distal_growth(trunk, limbs, profile, overrides)
    for axis, parent in [(trunk, ""), *((r, "Root_SouthWest" if "Fork" in r.name else "Trunk") for r in roots),
                         *((a, "Trunk") for a in limbs), *distal]:
        guide = guide_object(axis, authors, parent)
        guide.name = "Guide_" + axis.name
    rig, pivots = build_rig([trunk, *limbs], runtime)
    rig.name = "PineWindStructure"
    rig.data.name = rig.name
    rig["StationHeightM"] = profile["target_height"]
    rig["GenerationSeed"] = profile["seed"]
    groups = {axis.name: i for i, axis in enumerate([trunk, *limbs])}
    print_step(f"Wood and fused collet | {len(distal)} distal axes | {len(shoots)} shoot placements")
    stem = wood(trunk, roots, limbs, distal, materials, height, high, levels, rig, pivots, groups)
    print_step("High-detail instanced shoots and baked runtime LODs")
    instanced_source(shoots, profile, materials, library, high)
    placed_canopy(shoots, profile, materials, levels, rig, pivots, groups)
    print_step("Seed cones, microhabitats and three terrain cases")
    bpy.context.view_layer.update()
    habitats(stem, materials, attachments, profile["seed"])
    props = reproductive(shoots, profile, materials, accessories, attachments, rig, pivots, groups)
    litter_props = litter(profile, materials, accessories)
    ground_height = root_station(materials, stage)
    contacts = station_audit(trunk, roots, ground_height, root_mods, materials, height)
    stage_rocks(rocks, profile, ground_height)
    stage_profile = ((-1.46, -0.92), (0.93, -0.76), (-0.57, 0.46), (0.81, 0.64))
    for index, (x, y) in enumerate(stage_profile):
        patch = litter_props[index % 2].copy()
        stage.objects.link(patch)
        patch.name = f"LitterStudy_{index+1:02d}"
        patch.location = (x, y, ground_height(x, y)[2])
        patch.rotation_euler.z = 0.57 * index
    cone = props[0].copy()
    stage.objects.link(cone)
    cone.location = (-0.86, -0.41, ground_height(-0.86, -0.41)[2])
    collision_and_anchors(trunk, roots, limbs, shoots, collision, reference, materials["PineGround"])
    macro_setup(props, stage)
    scene = configure_scene(stage, studio=False)
    scene.name = "Scots Pine — Artist Review"
    scene["Generator"] = str(profile["generator_version"])
    scene["Taxon"] = profile["taxon"]
    scene["SourceGuides"] = "Set GUIDE curve point positions and radii, regenerate with --guides in a fresh output directory."
    cameras = {camera.name: camera for camera in reviewed_poses(stage, VIEWS)}
    scene.camera = cameras["04-three-quarter"]
    for hidden in [authors, library, accessories, root_mods, reference, *levels]:
        hidden.hide_render = True
    for hidden in [library, accessories, root_mods, reference, *levels]:
        hidden.hide_viewport = True
    (args.output / "RootContacts.json").write_text(json.dumps(contacts, indent=2) + "\n", encoding="utf-8")
    bpy.ops.file.pack_all()
    save(args.output / (TREE + ".blend"))
    export_tree(args.output / "Export")


def fbx(path):
    bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"EMPTY", "MESH", "ARMATURE"},
                             axis_forward="-Z", axis_up="Y", global_scale=1, mesh_smooth_type="OFF",
                             use_mesh_modifiers=True, use_tspace=False, bake_anim=False, add_leaf_bones=False,
                             use_armature_deform_only=True, use_custom_props=True, use_triangles=True,
                             path_mode="STRIP", colors_type="LINEAR")


def audit_mesh(obj):
    mesh = obj.data
    mesh.calc_loop_triangles()
    if not mesh.uv_layers or not mesh.loop_triangles:
        raise ValueError(f"No UVs or triangles on {obj.name}")
    points = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    ids = np.empty(len(mesh.loop_triangles) * 3, dtype=np.int32)
    mesh.vertices.foreach_get("co", points)
    mesh.loop_triangles.foreach_get("vertices", ids)
    triangles = points.reshape(-1, 3)[ids.reshape(-1, 3)]
    area2 = np.linalg.norm(np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0]), axis=1)
    degenerate = int(np.count_nonzero(area2 < 2e-12))
    report = {"triangles": len(triangles), "vertices": len(mesh.vertices), "degenerate_below_1e-12_m2": degenerate,
              "slots": len(mesh.materials), "wind_groups": len(obj.vertex_groups), "UV": list(mesh.uv_layers.keys())}
    if "_Stem_" in obj.name or obj.name.endswith("_Sculpt") and "Collar" in obj.name:
        bm = bmesh.new()
        bm.from_mesh(mesh)
        report["non_manifold_edges"] = sum(not e.is_manifold for e in bm.edges)
        bm.free()
    return report


def select_only(objects):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)


def export_tree(directory):
    directory.mkdir(exist_ok=False, parents=True)
    tree = bpy.data.collections[TREE]
    accessories = bpy.data.collections["ACCESSORIES"]
    states = [(owner, owner.hide_viewport) for owner in [*tree.children_recursive, accessories]]
    try:
        for owner, _ in states:
            owner.hide_viewport = False
        bpy.context.view_layer.update()
        select_only(tree.all_objects)
        meshes = {obj.name: audit_mesh(obj) for obj in tree.all_objects if obj.type == "MESH"}
        high = bpy.data.objects["Pine_Collar_Sculpt"]
        meshes[high.name] = audit_mesh(high)
        totals = {f"LOD{i}": sum(a["triangles"] for name, a in meshes.items() if name.endswith(f"_LOD{i}")) for i in range(3)}
        print_step(f"Export | {totals}")
        fbx(directory / (TREE + ".fbx"))
        for accessory in accessories.objects:
            select_only([accessory])
            fbx(directory / (accessory.name + ".fbx"))
    finally:
        for owner, initial in states:
            owner.hide_viewport = initial
    audit = {"asset": TREE, "units": "m", "blender": bpy.app.version_string, "totals": totals, "meshes": meshes}
    (directory / "MeshAudit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")


def render_selected(args):
    scene = bpy.context.scene
    if args.neutral:
        neutral_lighting(scene)
    views = args.views or list(VIEWS)
    directory = args.scratch / ("neutral" if args.neutral else "natural")
    station_objects = {obj.name.removeprefix("Station_"): obj for obj in scene.objects if obj.name.startswith("Station_")}
    rocks = bpy.data.collections["ROCKY_SUBSTRATE"]
    for name in views:
        station = "Slope" if name.startswith("17") else "Flat" if name.startswith("18") else "Rocky"
        for variant, obj in station_objects.items():
            obj.hide_render = variant != station
        high = bpy.data.objects["Pine_Collar_Sculpt"]
        source = bpy.data.collections["ROOT_MODULES"]
        adapted = bpy.data.objects["Pine_RootStation_Slope"]
        source.hide_viewport = source.hide_render = station != "Slope"
        adapted.hide_render = station != "Slope"
        high.hide_render = station == "Slope"
        rocks.hide_render = station != "Rocky"
        portrait = name.startswith(("01", "02", "03", "04", "11"))
        render_views(scene, [scene.objects[name]], directory,
                     args.resolution if portrait else round(args.resolution * 1.23),
                     round(args.resolution * 1.22) if portrait else args.resolution, args.samples)
