"""Assemble the original silver birch, authored studies and constrained FBX exports."""

import json
import math
import random
import shutil

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from beech_growth import BeechMesh, bind, build_rig
from birch_canopy import add_leaf, foliage, leaf_library, node_branchlet, sample_pose
from birch_details import (BOTANY_MATS, BarkSurface, attachments, bark_peels, bud, litter, mosses,
                           seasons, textures_from_stem, winged_seed, with_catkin)
from birch_growth import grow, make_roots, pose_record, station_height
from birch_surfaces import WOOD_SLOTS, material_maps, materials, raw_image
from birch_wood import fuse, motion_families, runtime_wood, segment, split_structure, wood_relief
from oak_geometry import Axis, MeshData, UP, create_guides, copy_mesh
from oak_materials import image_pixels
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, save, unit_reference
from produce_birch import VIEWS, edited_guides, review_ground, setup_cameras


MAIN = "Betula pendula / Hero"
BOTANY = "Betula pendula / Botanical studies"
EXPORT = "EXPORT"
ACCESSORIES = "ACCESSORIES"
GROUPS = ("SOURCE_GUIDES", "HIGH_POLY", "GAME_LOD", "FOLIAGE_MODULES", "ROOT_MODULES", ACCESSORIES,
          "COLLISION", "REVIEW")


def plain_copy(name, orig, owner, position):
    ob = orig.copy()
    ob.name = name
    owner.objects.link(ob)
    ob.location = position
    ob.asset_mark()
    return ob


def guide_sources(growth, owner, profile, prototypes, sample):
    structure = [growth.stem, *growth.roots, *growth.boughs, *growth.levels[2]]
    create_guides(structure, owner)
    for obj, axis in zip(owner.objects, structure):
        obj["parent_axis"] = growth.parent.get(axis.name, "")
        obj["branch_order"] = axis.order
        obj["relative_age_seed_years"] = 46 if axis.order == 0 else 16 / axis.order**1.8
        obj["flexion_at_tip"] = pose_record(axis)["flex"][-1]
    profile_asset = bpy.data.texts.new("Birch generation profile.json")
    profile_asset.write(json.dumps(profile, indent=2))
    profile_asset.use_fake_user = True
    anatomy = bpy.data.texts.new("Birch anatomy graph.json")
    records = []
    for axis in growth.wood:
        record = {"parent": growth.parent.get(axis.name), "phase": axis.phase, **pose_record(axis)}
        records.append(json.dumps(axis.name) + ": " + json.dumps(record, separators=(",", ":")))
    anatomy.from_string("{\n" + ",\n".join(records) + "\n}\n")
    anatomy.use_fake_user = True
    axis, poses = sample
    # An actual branchlet from this tree with independently addressable leaf points and five prototypes.
    node_branchlet("Editable branchlet " + axis.name, axis, poses, prototypes, owner)


def set_context(scene):
    bpy.context.window.scene = scene


def studio_scene(name, parent, sun, world):
    scene = bpy.data.scenes.new(name)
    scene.world = world
    scene.use_fake_user = True
    scene.unit_settings.system = "METRIC"
    scene.render.engine = "CYCLES"
    scene.cycles.use_denoising = True
    scene.cycles.adaptive_threshold = 0.025
    scene.cycles.max_bounces = 8
    scene.view_settings.view_transform = "AgX"
    scene.render.image_settings.file_format = "PNG"
    scene.collection.children.link(parent)
    local_sun = sun.copy()
    local_sun.data = sun.data.copy()
    parent.objects.link(local_sun)
    return scene


def botanical_study(main, owner, mats):
    surface = base_material("Warm gray specimen backdrop", (0.094, 0.095, 0.080), 0.89)
    studio = studio_scene(BOTANY, owner, main.objects["Raking daylight"], main.world.copy())
    neutral_lighting(studio)
    light = next(obj for obj in owner.objects if obj.type == "LIGHT")
    light.data.color = (1, 1, 1)
    light.data.energy = 1.75
    floor = MeshData()
    floor.vertices.extend(((-1, -1, -0.03), (1, -1, -0.03), (1, 1, -0.03), (-1, 1, -0.03)))
    floor.face((0, 1, 2, 3), ((0, 0), (1, 0), (1, 1), (0, 1)))
    floor.object("Specimen background", [surface], owner)
    lamina = BeechMesh()
    for i in range(5):
        p = sample_pose(((i % 3) * 0.071 - 0.070, 0.11 - (i // 3) * 0.092, 0.001),
                        i, length=0.056 + i * 0.003, phase=i * 0.18,
                        angle=(-0.28, 0.04, 0.22, -0.25, 0.43)[i], invert=i in (1, 4))
        add_leaf(lamina, p, -1, "study")
    lamina.object("Five leaf morphologies, both faces", [mats["Birch_Leaf"]], owner)
    specimens = BeechMesh()
    for i, width in enumerate((0.0035, 0.0044, 0.0032)):
        p = Vector((-0.091 + i * 0.0095, -0.19 + (0.010 if i == 2 else 0), 0.018))
        with_catkin(specimens, p, Vector((0.04 + i * 0.05, -1, -0.11)), 0.049 + i * 0.005,
                    width, "Birch_Male", -1, i / 3)
    with_catkin(specimens, Vector((-0.013, -0.229, 0.015)), Vector((0.14, 0.85, 0.54)), 0.022,
                0.00265, "Birch_Female", -1, 0.16)
    with_catkin(specimens, Vector((0.058, -0.197, 0.020)), Vector((0.30, -0.94, -0.13)), 0.035,
                0.0051, "Birch_Fruit", -1, 0.67)
    bud(specimens, Vector((0.058, -0.21, 0.014)), Vector((1, 0.2, 0.1)).normalized(), -1, 0.6, 0.007)
    specimens.object("Male / Female flowering / Fruiting", [mats[slot] for slot in BOTANY_MATS], owner)
    seed = winged_seed(owner, mats, (0.24, 0.18, 0.0001))
    seed.name = "Silver birch nutlet and membranous wings"
    cameras = [
        camera_at("13-leaf-recto-verso", ((0, 0.072, 0.275), (0, 0.105, 0.0), 43), owner),
        camera_at("14-catkins", ((0.0, -0.294, 0.24), (-0.009, -0.215, 0.01), 48), owner),
        camera_at("15-winged-nutlet", ((0.24, 0.171, 0.016), (0.24, 0.18, 0.0002), 58), owner),
    ]
    cameras[-1].data.clip_start = 0.001
    studio.camera = cameras[0]
    return studio


def root_study(growth, profile, owner, mats, main, fields):
    roots_by_station = {"flat": growth.roots}
    report = {}
    stem = Axis.make("Stem", 0, growth.stem.guides[:5])
    for station in ("flat", "slope", "drained"):
        root_owner = bpy.data.collections.new("Root contact " + station)
        owner.children.link(root_owner)
        scene = studio_scene("Birch roots / " + station, root_owner, main.objects["Raking daylight"], main.world.copy())
        set_context(scene)
        roots = roots_by_station.get(station) or make_roots(profile, station)
        families = {a.name: -1 for a in [stem, *roots]}
        collar = fuse([stem, *roots], families, root_owner, mats, 0.009, "Birch collar " + station)
        wood_relief(collar, fields, 0.020)
        collar.asset_mark()
        ground = review_ground(root_owner, mats["Ground"], station, extent=3.8)
        ground.data.calc_loop_triangles()
        bvh = BVHTree.FromPolygons([v.co for v in ground.data.vertices],
                                   [t.vertices for t in ground.data.loop_triangles], all_triangles=True)
        station_report = []
        for root in roots:
            clearances = []
            for t in (0.15, 0.32, 0.50, 0.72, 1):
                point, _, radius = root.at(t)
                hit, _, _, _ = bvh.ray_cast(Vector((point.x, point.y, 3)), -UP, 6)
                if hit is None:
                    raise RuntimeError("Root station terrain is too small for sampled roots.")
                clearances.append(round(point.z + radius * 0.79 - hit.z, 5))
            if clearances[-1] > -0.025:
                raise ValueError(f"Unburied root endpoint in {station}: {root.name}")
            station_report.append({"root": root.name, "top_minus_terrain_m": clearances})
        report[station] = station_report
        camera = camera_at(f"16-root-{station}", ((1.68, -2.84, 0.64), (0.03, -0.12, 0.27), 38), root_owner)
        scene.camera = camera
    set_context(main)
    return report


def export_collection(collection, target, filepath):
    hide = [(coll, coll.hide_viewport) for coll in [collection, *collection.children_recursive]]
    audits = {}
    try:
        for coll, _ in hide:
            coll.hide_viewport = False
        bpy.context.view_layer.update()
        bpy.ops.object.select_all(action="DESELECT")
        for obj in target:
            obj.select_set(True)
            if obj.type != "MESH":
                continue
            mesh = obj.data
            mesh.calc_loop_triangles()
            areas = [tri.area for tri in mesh.loop_triangles]
            if not areas or not mesh.uv_layers:
                raise ValueError(f"Missing triangles or surface UV on {obj.name}")
            zero = sum(area < 1.0e-14 for area in areas)
            if zero:
                raise ValueError(f"{obj.name}: {zero} degenerate triangles, minimum area {min(areas):g} m²")
            audits[obj.name] = {
                "triangles": len(areas),
                "vertices": len(mesh.vertices),
                "minimum_triangle_area_m2": min(areas),
                "degenerate_triangle_count": zero,
                "wind_bone_groups": len(obj.vertex_groups),
                "uv": list(mesh.uv_layers.keys()),
                "materials_used": [mesh.materials[index].name for index in sorted({f.material_index for f in mesh.polygons})],
            }
        bpy.ops.export_scene.fbx(filepath=str(filepath), use_selection=True, object_types={"MESH", "ARMATURE", "EMPTY"},
                                 axis_forward="-Z", axis_up="Y", global_scale=1, mesh_smooth_type="OFF",
                                 use_mesh_modifiers=True, use_tspace=False, bake_anim=False, add_leaf_bones=False,
                                 use_armature_deform_only=True, use_custom_props=True, use_triangles=True,
                                 path_mode="STRIP", colors_type="LINEAR")
    finally:
        for coll, state in hide:
            coll.hide_viewport = state
    return audits


def export_tree(profile, destination):
    destination.mkdir(parents=True, exist_ok=True)
    output = destination / (profile["id"] + ".fbx")
    rest = destination / "Birch_BotanicalModules.fbx"
    if output.exists() or rest.exists():
        raise FileExistsError("Use a fresh folder for an FBX export.")
    set_context(bpy.data.scenes[MAIN])
    tree = bpy.data.collections[EXPORT]
    objects = list(tree.all_objects)
    audit = export_collection(tree, objects, output)
    accessories = bpy.data.collections["Exportable botanical modules"]
    modules = export_collection(accessories, list(accessories.objects), rest)
    summary = {f"LOD{i}": sum(m["triangles"] for key, m in audit.items() if key.endswith(f"_LOD{i}"))
               for i in range(3)}
    (destination / "MeshAudit.json").write_text(json.dumps({
        "id": profile["id"], "blender": bpy.app.version_string,
        "seed": profile["seed"], "triangles_by_lod": summary, "meshes": audit, "modules": modules,
    }, indent=2) + "\n", encoding="utf-8")
    print(f"LOD statistics: {summary}", flush=True)


def produce(profile, args, project):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    stage = args.assets.resolve()
    textures, sources = stage / "Textures", stage / "SourceTextures"
    overrides = edited_guides(args.guide_source)
    if args.maps_stage:
        shutil.copytree(args.maps_stage / "Textures", textures)
        shutil.copytree(args.maps_stage / "SourceTextures", sources)
        fields = {
            slot: np.ascontiguousarray(image_pixels(raw_image(sources / f"T_{slot}_Height.png", True))[..., 0] - 0.50)
            for slot in WOOD_SLOTS
        }
    else:
        fields = material_maps(textures, sources, profile["seed"])
    mats = materials(textures, project / "Assets/_Project/Environment/Trees/Textures")
    tree = collection(EXPORT)
    groups = {name: collection(name, tree if name in ("GAME_LOD", "COLLISION") else None) for name in GROUPS}
    lods = [collection(f"LOD{i}", groups["GAME_LOD"]) for i in range(3)]
    anchors = collection("Habitat and impact anchors", tree)
    rig_objects = collection("Wind skeleton and seasonal groups", tree)
    season_groups = {label: collection("Season " + label, rig_objects) for label in ("Spring", "Fruit", "Buds")}
    prototypes = leaf_library(groups["FOLIAGE_MODULES"], mats)
    modules = collection("Exportable botanical modules", groups[ACCESSORIES])
    review_objects = groups["REVIEW"]
    scene = configure_scene(review_objects, studio=False)
    scene.name = MAIN
    scene.unit_settings.length_unit = "METERS"
    ground = review_ground(review_objects, mats["Ground"], extent=87)
    cameras = setup_cameras(review_objects)

    rng = random.Random(profile["seed"] + 566)
    growth = grow(profile, overrides=overrides)
    family = motion_families(growth)
    structure, tails = split_structure(growth, profile["wood_voxel_m"])
    print(f"Growing {len(growth.wood):,} woody axes and fusing {len(structure)} collars and bough starts", flush=True)
    master = fuse(structure, family, groups["HIGH_POLY"], mats, profile["wood_voxel_m"], "Birch_FusedMaster")
    sculpt = copy_mesh(master, "Birch_WoodSculpt", groups["HIGH_POLY"], 1.0)
    dense = sculpt.modifiers.new("Refine ridges in the editable sculpt", "SUBSURF")
    dense.subdivision_type = "SIMPLE"
    dense.levels, dense.render_levels = 1, 1
    # Keep the profile's heights in a selectable shape key; packing keeps review independent of staging.
    sculpt_range = wood_relief(sculpt, fields, 0.031)
    for file in sources.glob("*.png"):
        original = raw_image(file, True)
        original.use_fake_user = True

    print("Retopologizing fused axes and generating leaf LODs", flush=True)
    wood = runtime_wood(master, growth, tails, family, mats, lods, fields)
    print("Wood LODs ready. Building the three foliage representations.", flush=True)
    leaves, leaf_counts, representative = foliage(growth, family, lods, mats, profile["seed"])
    print(f"Foliage ready: {leaf_counts}. Assembling the editable guides and habitats.", flush=True)
    guide_sources(growth, groups["SOURCE_GUIDES"], profile, prototypes, representative)
    surface = BarkSurface(wood[0], growth.stem)
    peels = bark_peels(surface, lods[0], mats, rng)
    moss = mosses(surface, growth, lods[0], mats, rng)
    lichen = textures_from_stem(surface, lods[0], mats, rng)
    botany = seasons(growth, family, season_groups, mats, rng)
    attachments(growth, anchors)
    unit_reference(anchors, mats["Birch_Stem"])
    bpy.data.objects["UnitReference_1m"].hide_render = True
    bpy.ops.object.select_all(action="DESELECT")
    rig, pivots = build_rig([growth.stem, *growth.boughs], rig_objects)
    rig.name = "BirchWindStructure"
    rig["channel_contract"] = "Wind RGBA = height, order, phase, leaf flex. UV1 = retention, sky exposure."
    for obj in [*wood, *leaves, peels, moss, lichen, *botany]:
        bind(obj, rig, pivots)
    scene.camera = cameras["04-three-quarter"]
    scene.render.resolution_x = 1300
    scene.render.resolution_y = 1470
    scene["Species"] = profile["species"]
    scene["Season"] = "Summer"

    litter(modules, mats, rng, lambda x, y: 0)
    winged_seed(modules, mats)
    specimen_objects = bpy.data.collections.new("Botanical specimen study")
    botanical_study(scene, specimen_objects, mats)
    print("Evaluating three root-contact stations", flush=True)
    roots = root_study(growth, profile, groups["ROOT_MODULES"], mats, scene, fields)
    (stage / "RootContact.json").write_text(json.dumps({
        "sample_axis_fractions": [0.15, 0.32, 0.50, 0.72, 1.00], "stations": roots
    }, indent=2) + "\n", encoding="utf-8")
    (stage / "Generation.json").write_text(json.dumps({
        "species": profile["species"], "seed": profile["seed"], "version": profile["generator_version"],
        "primary_boughs": len(growth.boughs), "roots_and_forks": len(growth.roots),
        "axis_counts_by_order": {str(k): len(v) for k, v in growth.levels.items()},
        "blade_counts_lod0_lod1_and_sprays_lod2": leaf_counts, "sculpt_displacement_m": sculpt_range,
    }, indent=2) + "\n", encoding="utf-8")

    for group in [*lods[1:], groups["HIGH_POLY"], groups["SOURCE_GUIDES"], groups["FOLIAGE_MODULES"],
                  modules, season_groups["Spring"], season_groups["Buds"]]:
        group.hide_render = group.hide_viewport = True
    # Root stations are in their own scenes and excluded from this view layer only.
    scene.view_layers[0].layer_collection.children[groups["ROOT_MODULES"].name].exclude = True
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = None
    bpy.ops.file.pack_all()
    save(args.output)
    export_tree(profile, stage)


def review(args):
    available = [*VIEWS, "13-leaf-recto-verso", "14-catkins", "15-winged-nutlet",
                 "16-root-flat", "16-root-slope", "16-root-drained"]
    chosen = args.views or available
    for name in chosen:
        if name not in available:
            raise ValueError(f"Unknown birch review view: {name}")
    for scene_name, names in [(MAIN, [n for n in chosen if n in VIEWS]),
                              (BOTANY, [n for n in chosen if 13 <= int(n[:2]) <= 15]),
                              *((f"Birch roots / {s}", [f"16-root-{s}"] if f"16-root-{s}" in chosen else [])
                                for s in ("flat", "slope", "drained"))]:
        if names:
            scene = bpy.data.scenes[scene_name]
            set_context(scene)
            if args.neutral:
                neutral_lighting(scene)
            render_views(scene, [scene.objects[name] for name in names], args.renders,
                         args.width, args.height, args.samples)
