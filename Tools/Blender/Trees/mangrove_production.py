"""Assemble the hero source, manufacture game assets and track review evidence."""

import json
import math
from pathlib import Path
import random

import bpy
import numpy as np
from mathutils import Vector

from mangrove_canopy import blade_shape, build_canopy, editable_instances, grow_shoots, make_blades, organ_tube, stipule, Shoot
from mangrove_growth import MangroveMesh, fixed_axes, grow_fans, grow_roots, write_guides
from mangrove_materials import build_maps, materials
from mangrove_organs import cyme, epibionts, propagule, reproduce
from mangrove_review import VIEWS, collection, local_camera, move_object, setup_review, silt_material, station_mesh, water_surface
from mangrove_wood import bind_tree, fine_rhizophores, fuse, game_wood, high_wood, make_rig, marker, placement
from oak_geometry import Axis, UP
from oak_review import base_material, configure_scene, neutral_lighting, render_views


SCENE = "Rhizophora mangle — Hero"
STUDY = "Rhizophora mangle — Botanical Studies"
DEFAULT_VIEWS = ("05-hero", "07-roots", "08-under-crown", "09-far", "10-bark", "11-arch-join",
                 "12-fruit-in-crown", "13-leaf-upper", "14-leaf-lower", "15-flowering-cyme", "16-propagules")


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def source_hide(group):
    group.hide_render = True
    group.hide_viewport = True


def studies(material, organ):
    scene = bpy.data.scenes.new(STUDY)
    bpy.context.window.scene = scene
    review = collection("MACRO_REVIEW", scene.collection)
    setup = configure_scene(review, studio=True)
    setup.cycles.use_denoising = True
    setup.cycles.transparent_max_bounces = 10
    stem = Axis.make("StudyOppositePairs", 4, [(0, -0.13, 0, 0.0033), (0.009, 0.015, 0.001, 0.0025),
                                                       (0.01, 0.13, 0.015, 0.0012)], phase=0.31)
    twig, leaves = MangroveMesh(), MangroveMesh()
    organ_tube(twig, stem.points, stem.radii, 12, 0, -1, stem.phase)
    blades = make_blades(stem, random.Random(64), 4)
    for p, blade in blades:
        organ_tube(twig, [p, p.lerp(blade.p, 0.47) - UP*0.0019, blade.p], [0.00132, 0.0011, 0.00095], 8, 0, -1, stem.phase)
        blade_shape(leaves, blade, -1, 2)
    stipule(twig, Shoot(stem, -1, blades, blades[0][0], True, 0), 11)
    twig.object("Study_StipuleAndPetiole", [organ], review)
    leaves.object("Study_OppositeLaminas", [material], review)
    local_camera(review, "13-leaf-upper", (0.013, 0.028, 0.039), (0.13, -0.16, 0.29), 49)
    local_camera(review, "14-leaf-lower", (0.003, 0.027, 0.045), (-0.10, 0.16, -0.31), 48)
    cyme_data = MangroveMesh()
    flower_target = cyme(cyme_data, Vector((1.01, 0, 0.022)), -1, 0.27, both_open=True)
    cyme_data.object("Study_Cyme", [organ], review)
    local_camera(review, "15-flowering-cyme", flower_target + Vector((0.004, -0.006, 0.004)),
                 (0.051, -0.071, 0.068), 51)
    fruits = MangroveMesh()
    propagule(fruits, Vector((1.91, 0.05, 0.04)), -1, 0.58, 0.238)
    propagule(fruits, Vector((1.987, 0.066, 0.016)), -1, 0.20, 0.125, True)
    fruits.object("Study_GerminationMatureAndGreen", [organ], review)
    local_camera(review, "16-propagules", (1.96, 0.02, -0.117), (0.12, -0.39, 0.04), 44)
    scene.camera = scene.objects["13-leaf-upper"]


def stage_sets(review, base, library):
    stage = {}
    for name in ("flat", "slope", "mud"):
        group = collection("STATION_" + name.upper(), review)
        station_mesh(group, name, base)
        group.hide_render = name != "flat"
        group.hide_viewport = name != "flat"
        stage[name] = group
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.5))
    cube = bpy.context.object
    cube.name = "MangroveScaleReference_1m"
    cube.data.materials.append(base)
    move_object(cube, library)
    return stage, cube


def audit_mesh(obj):
    mesh = obj.data
    mesh.calc_loop_triangles()
    areas = np.empty(len(mesh.loop_triangles), dtype=np.float32)
    mesh.loop_triangles.foreach_get("area", areas)
    degenerate = int(np.count_nonzero(areas < 1.0e-13))
    if degenerate or not len(areas) or not mesh.uv_layers:
        raise ValueError(f"Invalid mesh {obj.name}: {degenerate} degenerate / {len(areas)} triangles, {len(mesh.uv_layers)} UV maps")
    return {"vertices": len(mesh.vertices), "triangles": len(areas), "degenerate_triangles": degenerate,
            "material_slots": len(mesh.materials), "wind_groups": len(obj.vertex_groups),
            "uv_layers": list(mesh.uv_layers.keys())}


def export_fbx(path, objects):
    if path.exists():
        raise FileExistsError(f"Choose a new export folder: {path}")
    bpy.ops.object.select_all(action="DESELECT")
    hidden = [(obj, obj.hide_get(), obj.hide_viewport) for obj in objects]
    try:
        for obj, _, _ in hidden:
            obj.hide_viewport = False
            obj.hide_set(False)
            obj.select_set(True)
        bpy.ops.export_scene.fbx(filepath=str(path.resolve()), use_selection=True,
                                 object_types={"EMPTY", "MESH", "ARMATURE"}, axis_forward="-Z",
                                 axis_up="Y", global_scale=1, mesh_smooth_type="FACE",
                                 use_mesh_modifiers=True, use_tspace=False, use_triangles=True,
                                 bake_anim=False, add_leaf_bones=False, use_armature_deform_only=True,
                                 use_custom_props=True, path_mode="STRIP", colors_type="LINEAR")
    finally:
        for obj, was_hidden, was_disabled in hidden:
            obj.select_set(False)
            obj.hide_set(was_hidden)
            obj.hide_viewport = was_disabled


def export_tree(identifier, directory):
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    bpy.context.window.scene = bpy.data.scenes[SCENE]
    tree = bpy.data.collections[identifier]
    meshes = {obj.name: audit_mesh(obj) for obj in tree.all_objects if obj.type == "MESH"}
    collections = list(tree.children_recursive) + [bpy.data.collections["BOTANICAL_MODULES"], bpy.data.collections["ROOT_MODULES"]]
    states = [(group, group.hide_viewport) for group in collections]
    try:
        for group, _ in states:
            group.hide_viewport = False
        bpy.context.view_layer.update()
        export_fbx(directory / f"{identifier}.fbx", list(tree.all_objects))
        floating = bpy.data.objects["PROP_RED_MANGROVE_FLOATING_01"]
        audit_mesh(floating)
        export_fbx(directory / f"{floating.name}.fbx", [floating])
        export_fbx(directory / "MangroveScaleReference_1m.fbx", [bpy.data.objects["MangroveScaleReference_1m"]])
    finally:
        for group, state in states:
            group.hide_viewport = state
    geometry = [obj for obj in tree.all_objects if obj.type == "MESH" and obj.name.endswith("_LOD0")]
    low = [min(v.co[i] for obj in geometry for v in obj.data.vertices) for i in range(3)]
    high = [max(v.co[i] for obj in geometry for v in obj.data.vertices) for i in range(3)]
    write_json(directory / "MeshAudit.json", {"id": identifier, "blender": bpy.app.version_string,
                                              "lod0_bounds_metres": {"min": low, "max": high}, "meshes": meshes})


def production(profile, args):
    from produce_mangrove import clean_start, save_new

    if args.assets.exists() or args.output.exists():
        raise FileExistsError("Choose a fresh staging folder and Blender path.")
    clean_start()
    scene = bpy.context.scene
    scene.name = SCENE
    tree = collection(profile["id"], scene.collection)
    game = collection("GAME_LOD", tree)
    lods = [collection(f"LOD{i}", game) for i in range(3)]
    attached = collection("ACCESSORIES", tree)
    source = collection("SOURCE_GUIDES", scene.collection)
    high_poly = collection("HIGH_POLY", scene.collection)
    foliage = collection("FOLIAGE_MODULES", scene.collection)
    roots_source = collection("ROOT_MODULES", scene.collection)
    accessories = collection("BOTANICAL_MODULES", scene.collection)
    collision = collection("COLLISION", scene.collection)
    anchors = collection("ATTACHMENTS", tree)
    review = collection("REVIEW", scene.collection)
    staging = args.assets.resolve()
    textures, height_maps = staging / "Textures", staging / "SurfaceSource"
    build_maps(textures, height_maps, profile["seed"])
    mats = materials(textures)
    print("PBR maps generated", flush=True)

    scaffold, primary, parents = fixed_axes(profile)
    roots = primary + grow_roots(profile, primary, parents, random.Random(profile["seed"] + 63))
    fans = grow_fans(profile, scaffold, parents, random.Random(profile["seed"] + 11))
    branches, shoots = grow_shoots(profile, fans, parents)
    solid_roots = [root for root in roots if root.radii[0] >= 0.022]
    fine_roots = [root for root in roots if root.radii[0] < 0.022]
    wood = fuse(scaffold, solid_roots, source, high_poly, mats)
    high_wood(wood, high_poly, height_maps)
    runtime = game_wood(wood, lods)
    fine_rhizophores(fine_roots, lods, mats)
    canopy = build_canopy(fans, branches, shoots, lods, mats, profile["seed"])
    print(f"Canopy: {len(fans)} fans, {len(branches)} supports, {len(shoots)} shoots, {sum(len(s.blades) for s in shoots)} blades", flush=True)
    editable_instances(shoots, foliage, mats["leaf"])
    organs, _, best, nearby = reproduce(shoots, attached, accessories, mats["organ"], profile["seed"])
    marker("Anchor_PropaguleStudy", best, anchors)
    blade = nearby.blades[-1][1]
    marker("Anchor_LeafStudy", blade.p + blade.forward * blade.length * 0.50, anchors)
    epibionts(runtime[0], roots, attached, mats["organ"], profile["seed"])
    rig, pivots = make_rig(scaffold, game)
    bind_tree(runtime + canopy + organs, rig, pivots)
    write_guides(scaffold + [axis for _, axis in fans] + [axis for _, axis in branches] + [s.axis for s in shoots], parents, source)
    write_guides(roots, parents, roots_source)
    collider_material = base_material("Review_Collisions", (0.11, 0.29, 0.32))
    data = placement(scaffold, roots, profile, collision, anchors, collider_material)
    write_json(staging / "MangrovePlacement.json", data)
    stations, _ = stage_sets(review, silt_material(), roots_source)
    scene, cameras = setup_review(review, neutral=False)
    local_camera(review, "12-fruit-in-crown", best, (0.12, -0.54, -0.06), 41)
    plane = water_surface(review, profile["water_levels"][1])
    plane.hide_render = True
    plane.hide_set(True)
    for group in (source, high_poly, foliage, roots_source, accessories, collision, lods[1], lods[2]):
        source_hide(group)
    for name, group in stations.items():
        if name != "flat":
            source_hide(group)
    studies(mats["leaf"], mats["organ"])
    bpy.context.window.scene = scene
    bpy.context.scene.camera = cameras["05-hero"]
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"
                area.spaces.active.overlay.show_overlays = False
    bpy.ops.file.pack_all()
    try:
        save_new(args.output)
    except RuntimeError:
        # The evaluated export is independent of the on-disk authoring file.
        export_tree(profile["id"], staging)
        raise
    export_tree(profile["id"], staging)
    if args.renders:
        render_selected(args)


def render_selected(args):
    views = args.views or DEFAULT_VIEWS
    for name in (SCENE, STUDY):
        scene = bpy.data.scenes[name]
        cameras = [scene.objects.get(view) for view in views]
        cameras = [camera for camera in cameras if camera is not None]
        if not cameras:
            continue
        bpy.context.window.scene = scene
        if args.neutral:
            neutral_lighting(scene)
        if name == SCENE:
            for station in ("flat", "slope", "mud"):
                group = bpy.data.collections["STATION_" + station.upper()]
                group.hide_render = station != args.station
                group.hide_viewport = station != args.station
            water = scene.objects["Review_WaterPlane"]
            water.hide_render = args.tide < 0
            water.hide_set(args.tide < 0)
            if args.tide >= 0:
                water.location.z = args.tide
        render_views(scene, cameras, args.renders, args.width, args.height, args.samples)


def bake(args):
    from bake_collar import generate

    if not bpy.data.filepath:
        raise ValueError("Open the produced Blender source before baking.")
    generate(Path(bpy.data.filepath), args.assets, args.output, 1024, "mangrove")
