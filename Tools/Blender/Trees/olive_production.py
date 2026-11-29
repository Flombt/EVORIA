"""Assemble the reviewable Blender source and triangulated Unity export."""

import json
from math import cos, sin, tau
import random

import bpy
from mathutils import Vector

from beech_growth import bind
from oak_geometry import Axis, UP, apply, copy_mesh
from oak_materials import raw_image
from oak_review import base_material, camera_at
from olive_accessories import litter_assets, local_habitats, reproductive_modules
from olive_canopy import leaf_library, make_canopy
from olive_growth import Growth, OliveMesh, authored, axis_curves, fused_wood, grow_crown, sweep
from olive_materials import fruit_maps, leaf_maps, load_materials, spray_maps, wood_maps
from olive_review import capture, setup_review, terrain_height
from olive_rig import build_rig
from produce_oak import collection, locator, save, unit_reference


def read_guides(profile):
    for prefix, group in (("Root_", "roots"), ("", "limbs"), ("", "ribs"), ("", "trunk")):
        entries = {"Trunk": profile["trunk"]} if group == "trunk" else profile[group]
        for name in entries:
            curve = bpy.data.objects.get(f"Guide_{prefix}{name}")
            if curve is None or curve.type != "CURVE" or len(curve.data.splines) != 1:
                raise ValueError(f"Missing the editable axis Guide_{prefix}{name} in the current .blend")
            points = [(*(curve.matrix_world @ point.co.xyz), point.radius) for point in curve.data.splines[0].points]
            if len(points) < 2 or any(point[3] <= 0 for point in points):
                raise ValueError(f"Invalid radii or incomplete axis: {curve.name}")
            if group == "trunk":
                profile["trunk"] = points
            else:
                profile[group][name] = points


def displaced(obj, height, strength, midpoint=0.51):
    modifier = obj.modifiers.new("Longitudinal bark laminae", "DISPLACE")
    modifier.texture = height
    modifier.texture_coords = "UV"
    modifier.uv_layer = "SurfaceUV"
    modifier.mid_level = midpoint
    modifier.strength = strength
    return modifier


def extension(growth):
    # The voxel envelope closes the fork. A nested tip carries the sub-voxel
    # continuation and the exact branch attachments beyond that envelope.
    axis = growth.axis
    row = next((i for i, r in enumerate(axis.radii) if r < 0.059), len(axis.radii) - 1)
    start = max(0, min(len(axis.points) - 3, row - 2))
    sizes = axis.radii[start:].copy()
    sizes[0] *= 0.68
    sizes[1] *= 0.88
    tip = Axis(axis.name, axis.order, axis.guides, axis.points[start:], sizes, axis.lengths[start:], axis.base, axis.phase)
    return Growth(tip, growth.parent, growth.family)


def game_wood(solid, limbs, included, branches, lods, materials, heights, supported):
    result = []
    names = {growth.axis.name for growth in included}
    for index, (owner, reduction) in enumerate(zip(lods, (0.39, 0.107, 0.042))):
        body = copy_mesh(solid, f"Olive_FusedWood_LOD{index}", owner, reduction)
        if index == 0:
            apply(body, displaced(body, heights[0], 0.0175))
        result.append(body)
        wood = OliveMesh()
        for growth in limbs + branches[2]:
            selected = extension(growth) if growth.axis.order == 1 or growth.axis.name in names else growth
            sweep(wood, selected, (10, 7, 5)[index])
        parents = {name.rsplit(".", 1)[0] for name in supported[index]}
        for tier in range(3, 6 - index):
            for growth in branches[tier]:
                if tier == 5 and growth.axis.name not in supported[index] or tier == 4 and index > 0 and growth.axis.name not in parents:
                    continue
                sides = (6, 5, 4)[index] if tier < 5 else 4
                sweep(wood, growth, sides, step=1 if tier == 3 else 2)
        # Keep the small branch supports referenced by the LOD2 foliage.
        if index == 1:
            for growth in branches[5]:
                if growth.axis.name in supported[index]:
                    sweep(wood, growth, 3, step=4)
        elif index == 2:
            for growth in branches[4] + branches[5]:
                if growth.axis.name in parents or growth.axis.name in supported[index]:
                    sweep(wood, growth, 3, step=4)
        material_slots = [materials["OliveBark"], materials["OliveHeartwood"]]
        result.append(wood.object(f"Olive_Boughs_LOD{index}", material_slots, owner))
    return result


def test_terrain(roots):
    return {
        station: {
            root.axis.name: round(terrain_height(root.axis.points[-1].x, root.axis.points[-1].y, station)
                                  - root.axis.points[-1].z - root.axis.radii[-1] * 0.83, 3)
            for root in roots
        } for station in ("Flat", "Slope", "Limestone")
    }


def metadata(structure, limbs, roots, owner, collision, materials, bvh, scene):
    stalk = structure[0]
    for growth in [stalk, *roots]:
        data = OliveMesh()
        sweep(data, growth, 9 if growth is stalk else 7, step=3)
        data.object("COL_Olive_" + growth.axis.name, [materials["OliveBark"]], collision)
    unit_reference(owner, materials["OliveBark"])
    for vertex in owner.objects["UnitReference_1m"].data.vertices:
        vertex.co.x /= 0.248
        vertex.co.y /= 0.170
    for name, point in (
        ("Anchor_Cavity", (-0.32, -0.63, 0.95)),
        ("Anchor_Fork", limbs[0].axis.at(0.32)[0]),
        ("Anchor_Perch", limbs[3].axis.at(0.61)[0]),
        ("Anchor_MoistPocket", (-0.38, 0.56, 0.29)),
        ("Anchor_LichenSurface", (0.55, -0.68, 0.81)),
        ("Anchor_GroundDebris", (0.75, -1.04, 0.05)),
        ("Anchor_Root_West", roots[1].axis.at(0.43)[0]),
    ):
        locator(name, point, owner, 0.11)
    spot, normal, _, _ = bvh.ray_cast(Vector((0.67, -2.65, 0.66)), Vector((-0.12, 1.0, 0)).normalized())
    if spot is None:
        raise ValueError("The bark macro does not intersect the collet.")
    for distance, name in ((0.20, "11-bark-20cm"), (0.50, "12-bark-50cm")):
        camera_at(name, (spot + normal * distance, spot, 46), scene)


def limestone(owner, seed):
    rng = random.Random(seed + 191)
    pale = base_material("Limestone Chips", (0.36, 0.321, 0.258), 0.90)
    litter = bpy.data.collections["Detached Accessories"]
    for index in range(42):
        angle = rng.uniform(0, tau)
        distance = rng.uniform(1.06, 7.25)
        x, y = cos(angle) * distance, sin(angle) * distance
        z = terrain_height(x, y, "Limestone")
        if index % 3 == 0:
            prototype = litter.objects["Accessory_OliveLitter"]
            patch = prototype.copy()
            patch.location = (x, y, z + 0.002)
            patch.rotation_euler.z = angle
            owner.objects.link(patch)
        else:
            radius = rng.uniform(0.029, 0.139)
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1 if index % 4 else 2, radius=radius, location=(x, y, z + radius * 0.11))
            rock = bpy.context.object
            rock.name = "Limestone flake"
            rock.users_collection[0].objects.unlink(rock)
            owner.objects.link(rock)
            rock.rotation_euler.z = angle
            rock.scale = (1.33, rng.uniform(0.67, 1.14), rng.uniform(0.39, 0.61))
            rock.data.materials.append(pale)


def add_studies(owner, review, cameras, fruit, bloom, materials):
    shoot = leaf_library(owner, materials)
    shoot.location = (17, 0, 1.35)
    for name, eye, target, optics in (
        ("13-leaf-upper", (17.054, 0.17, 1.60), (17.00, 0.164, 1.38), 43),
        ("14-leaf-lower", (16.97, 0.19, 1.18), (17.00, 0.155, 1.38), 46),
    ):
        cameras[name] = camera_at(name, (eye, target, optics), review)
    point, lateral = fruit
    offset = (Vector((0, -1, -0.15)) + lateral * 0.26).normalized()
    cameras["15-fruit"] = camera_at("15-fruit", (point + offset * 0.21, point - UP * 0.009, 52), review)
    point, lateral = bloom
    offset = (Vector((0, -1, 0.12)) + lateral * 0.36).normalized()
    cameras["16-flower"] = camera_at("16-flower", (point + offset * 0.24, point + lateral * 0.013, 54), review)
    key = bpy.data.lights.new("Leaf underside inspection", "AREA")
    key.energy, key.shape, key.size = 24, "DISK", 0.65
    lamp = bpy.data.objects.new(key.name, key)
    lamp.location = (17, -0.12, 0.96)
    lamp.rotation_euler = (Vector((17.00, 0.155, 1.38)) - lamp.location).to_track_quat("-Z", "Y").to_euler()
    review.objects.link(lamp)


def production(profile, args):
    stage = args.stage.resolve()
    if stage.exists():
        raise FileExistsError(f"Choose a new staging directory: {stage}")
    if args.guides_from_current:
        read_guides(profile)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    textures, source = stage / "Textures", stage / "SourceTextures"
    textures.mkdir(parents=True)
    source.mkdir()
    print("Preparing original olive bark and leaf maps", flush=True)
    wood_maps(textures, source, profile["seed"])
    leaf_maps(textures, profile["seed"])
    spray_maps(textures, profile["seed"])
    fruit_maps(textures, profile["seed"])
    materials = load_materials(textures)
    tree = collection(profile["id"])
    game = collection("GAME_LOD", tree)
    lods = [collection(f"Olive LOD {i}", game) for i in range(3)]
    accessory = collection("Seasonal Structures", tree)
    habitat = collection("Optional Microhabitats", tree)
    collision = collection("COLLISION", tree)
    anchors = collection("EXPORT", tree)
    guide_collection = collection("SOURCE_GUIDES")
    sculpture = collection("HIGH_POLY")
    leaves = collection("FOLIAGE_MODULES")
    root_modules = collection("ROOT_MODULES")
    detached = collection("Detached Accessories")
    armatures = collection("Common Wind Rig", tree)

    structure, limbs, roots = authored(profile)
    branches = grow_crown(limbs, profile["seed"])
    axis_curves([item for item in structure if not item.axis.root] + branches[2] + branches[3], guide_collection)
    axis_curves(roots, root_modules)
    included = [growth for growth in branches[2] if growth.axis.radii[0] > 0.052]
    print("Fusing collet and branches and cutting the recessed cavity", flush=True)
    solid = fused_wood(structure, included, profile["cavity"], sculpture, [materials["OliveBark"], materials["OliveHeartwood"]])
    heights = []
    for tissue in ("Bark", "Heartwood"):
        tex = bpy.data.textures.new(f"Olive {tissue.lower()} authored height", type="IMAGE")
        tex.image = raw_image(source / f"T_Olive_{tissue}_Height.png", True)
        heights.append(tex)
    high = copy_mesh(solid, "Olive_HighDefinitionWood", sculpture, 1)
    subdivision = high.modifiers.new("Surface for bark laminae and fine fibers", "SUBSURF")
    subdivision.subdivision_type = "SIMPLE"
    subdivision.levels = subdivision.render_levels = 1
    displaced(high, heights[0], 0.031)

    print("Building three meshes from live axes and decussate shoots", flush=True)
    foliage, counts, sprays, supported = make_canopy(branches[5], lods, materials, profile["seed"])
    wood = game_wood(solid, limbs, included, branches, lods, materials, heights, supported)
    print(f"Leaf counts {counts}; spray counts {sprays}; binding shared branches and seasonal structures", flush=True)
    ripe_shoots = [growth for growth in branches[5] if growth.axis.name in supported[0]]
    seasonal, fruit, bloom = reproductive_modules(ripe_shoots, accessory, materials, profile["seed"])
    seasonal[1].hide_viewport = False
    rig, pivots = build_rig(limbs, structure[0], armatures)
    for obj in wood + foliage + list(seasonal):
        bind(obj, rig, pivots)
    seasonal[1].hide_viewport = True
    litter_assets(detached, materials, profile["seed"])
    _, surface = local_habitats(wood[0], habitat, materials, profile["seed"])
    scene, review, cameras = setup_review()
    metadata(structure, limbs, roots, anchors, collision, materials, surface, review)
    cameras.update({obj.name: obj for obj in review.objects if obj.type == "CAMERA"})
    limestone(collection("Limestone ground dressing", bpy.data.collections["Limestone contact study"]), profile["seed"])
    add_studies(leaves, review, cameras, fruit, bloom, materials)
    profile_text = bpy.data.texts.new("Olive authored anatomy.json")
    profile_text.write(json.dumps(profile, ensure_ascii=False, indent=2))
    profile_text.use_fake_user = True
    tree["Scientific name"], tree["Seed"] = profile["species"], profile["seed"]
    tree["Leaf counts by LOD"] = counts
    tree["Spray counts by LOD"] = sprays
    tree["Wind and weather data"] = "Wind: R=height, G=flexibility, B=phase, A=blade tip; Environment UV: U=retention, V=deposition"
    for owner in [*lods[1:], collision, anchors, sculpture, guide_collection, root_modules, detached]:
        owner.hide_viewport = owner.hide_render = True
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = None
    bpy.ops.file.pack_all()
    save(args.output)
    export_tree(profile["id"], stage)
    (stage / "Stations.json").write_text(json.dumps(test_terrain(roots), indent=2) + "\n", encoding="utf-8")
    if args.renders:
        render_current(args)


def export_tree(identifier, directory):
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    owner = bpy.data.collections[identifier]
    detached = bpy.data.collections["Detached Accessories"]
    audit = {}
    for name, group in ((identifier, owner), ("Olive_Accessories", detached)):
        path = directory / f"{name}.fbx"
        pending = directory / f"{name}.writing.fbx"
        if path.exists() or pending.exists():
            raise FileExistsError(f"Choose a new export destination: {path}")
        visibility = [(collection, collection.hide_viewport) for collection in [group, *group.children_recursive]]
        objects = [(obj, obj.hide_viewport) for obj in group.all_objects]
        try:
            for node, _ in visibility + objects:
                node.hide_viewport = False
            bpy.context.view_layer.update()
            bpy.ops.object.select_all(action="DESELECT")
            for obj, _ in objects:
                obj.select_set(True)
                if obj.type != "MESH":
                    continue
                mesh = obj.data
                mesh.calc_loop_triangles()
                if not mesh.loop_triangles or not mesh.uv_layers:
                    raise ValueError(f"Incomplete export mesh: {obj.name}")
                vertices = mesh.vertices
                audit[obj.name] = {"triangles": len(mesh.loop_triangles), "vertices": len(vertices),
                                   "degenerates": sum(t.area < 1.0e-12 for t in mesh.loop_triangles),
                                   "wind_groups": len(obj.vertex_groups), "uv_layers": list(mesh.uv_layers.keys())}
            bpy.ops.export_scene.fbx(filepath=str(pending), use_selection=True, object_types={"EMPTY", "MESH", "ARMATURE"},
                                     axis_forward="-Z", axis_up="Y", global_scale=1, mesh_smooth_type="OFF",
                                     use_mesh_modifiers=True, use_tspace=False, bake_anim=False, add_leaf_bones=False,
                                     use_armature_deform_only=True, use_custom_props=True, use_triangles=True,
                                     path_mode="STRIP", colors_type="LINEAR")
            pending.rename(path)
        finally:
            for node, state in visibility + objects:
                node.hide_viewport = state
    (directory / "MeshAudit.json").write_text(json.dumps({"tree": identifier,
        "leaf_counts": list(owner["Leaf counts by LOD"]), "spray_counts": list(owner["Spray counts by LOD"]),
        "meshes": audit}, indent=2) + "\n", encoding="utf-8")


def render_current(args):
    scene = bpy.context.scene
    cameras = {camera.name: camera for camera in scene.objects if camera.type == "CAMERA"}
    names = args.views or [name for name in sorted(cameras) if name not in {"04-top", "16-flower"}]
    fruit, bloom = scene.objects["Olive_Fruiting"], scene.objects["Olive_Flowering"]
    previous = args.views
    try:
        for flower_state in (False, True):
            args.views = [name for name in names if (name == "16-flower") == flower_state]
            if not args.views:
                continue
            fruit.hide_render = flower_state
            bloom.hide_render = bloom.hide_viewport = not flower_state
            capture(scene, cameras, args)
    finally:
        fruit.hide_render = False
        bloom.hide_render = bloom.hide_viewport = True
        args.views = previous
