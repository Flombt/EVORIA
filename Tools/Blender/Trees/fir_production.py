"""Assemble the editable Blender source, FBX, and repeatable review cameras."""

import json
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

from fir_canopy import ATLAS_INNER, MARGIN, atlas_cell, bake_atlas, foliage_meshes, geometric_shoot, instance_library, modules
from fir_growth import ROOT_STATIONS, canopy, guides, roots, scaffolds
from fir_habitats import accessory_library, anchors, epiphytes, litter, seasonal_meshes
from fir_materials import accessory_maps, bark_maps, materials, needle_maps
from fir_structure import body_geometry, build_rig, collision, skin, terrain_contacts, union_core
from oak_materials import image_pixels
from oak_review import camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, locator, save, unit_reference
from produce_silver_fir import VIEWS, cameras, ground, human_scale


PROJECT = Path(__file__).resolve().parents[3]
LAB_TEXTURES = PROJECT / "Assets/_Project/Environment/Trees/Textures"


def set_visibility(owner, visible):
    owner.hide_viewport = owner.hide_render = not visible


def macro_studies(owner, review, render_materials):
    """Use the real reusable modules as the photographed studies."""
    shade = bpy.data.objects["FirRamule_02"].copy()
    shade.name = "ReviewShadeRamule"
    owner.objects.link(shade)
    shade.location = (43.0, 0, 3.6)
    sun = bpy.data.objects["FirRamule_05"].copy()
    sun.name = "ReviewSunRamule"
    owner.objects.link(sun)
    sun.location = (43.02, 0.215, 3.59)
    sun.rotation_euler.z = -.29
    for index, label in enumerate(("Green", "Mature")):
        cone = bpy.data.objects["Fir_SeedCone_" + label].copy()
        cone.name = "ReviewCone" + label
        owner.objects.link(cone)
        cone.location = (44.1 + index * .105, 0, 3.6)
        cone.rotation_euler.y = -.085 + index * .22
    for name, spec in {
        "10-needle-upper": ((43.18, -.25, 3.967), (43.15, .066, 3.62), 49),
        "11-needle-reverse": ((43.12, -.20, 3.25), (43.138, -.002, 3.609), 77),
        "12-cones": ((44.18, -.36, 3.773), (44.15, 0, 3.67), 64)
    }.items():
        cam = camera_at(name, spec, review)
        cam.data.clip_start = .004


def select_profile_pose(review_owner, export_owner, cone_sites, shoots):
    specimen = min(cone_sites, key=lambda entry: (entry[0] - Vector((1.3, -1.5, 27.0))).length)
    p = specimen[0]
    locator("Anchor_ConeReview", p, export_owner, .06)
    cam = camera_at("13-cone-in-crown", (p + Vector((.74, -.83, .47)), p + Vector((0, 0, .08)), 58), review_owner)
    cam.data.clip_start = .007
    shoot = min((s for i, s in enumerate(shoots) if geometric_shoot(i, s)),
                key=lambda s: (s.position - Vector((-.8, -3.3, 5.8))).length)
    p = shoot.position + shoot.forward * shoot.length * .26
    locator("Anchor_RamuleReview", p, export_owner, .06)
    camera_at("09-branch", (p + Vector((1.25, -1.25, -.50)), p, 43), review_owner)
    return [float(round(value, 4)) for value in specimen[0]]


def asset_audit(objects):
    report = {}
    for obj in objects:
        mesh = obj.data
        mesh.calc_loop_triangles()
        xyz = np.empty(len(mesh.vertices) * 3, np.float32)
        mesh.vertices.foreach_get("co", xyz)
        xyz = xyz.reshape((-1, 3))
        triangles = np.empty(len(mesh.loop_triangles) * 3, np.int32)
        mesh.loop_triangles.foreach_get("vertices", triangles)
        p = xyz[triangles.reshape((-1, 3))].astype(np.float64)
        areas = np.linalg.norm(np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]), axis=1) * .5
        report[obj.name] = {
            "vertices": len(xyz), "triangles": len(areas),
            "degenerate_at_1e-11_m2": int(np.count_nonzero(areas < 1e-11)),
            "min_m": [float(round(x, 5)) for x in xyz.min(axis=0)],
            "max_m": [float(round(x, 5)) for x in xyz.max(axis=0)],
            "uv": [uv.name for uv in mesh.uv_layers],
            "materials": [slot.name for slot in obj.material_slots],
            "bone_groups": len(obj.vertex_groups)
        }
    return report


def export_fbx(filepath, objects):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        for owner in obj.users_collection:
            set_visibility(owner, True)
        obj.hide_set(False)
        obj.select_set(True)
    if not bpy.ops.export_scene.fbx.poll():
        raise RuntimeError("FBX export is unavailable")
    bpy.ops.export_scene.fbx(filepath=str(filepath), use_selection=True,
                             axis_forward="-Z", axis_up="Y", global_scale=1, apply_unit_scale=True,
                             apply_scale_options="FBX_SCALE_UNITS", use_triangles=True, use_custom_props=True,
                             object_types={"MESH", "EMPTY", "ARMATURE"}, use_mesh_modifiers=True, colors_type="LINEAR",
                             add_leaf_bones=False, bake_anim=False, mesh_smooth_type="OFF", path_mode="STRIP")


def export_saved_tree(output):
    scene = bpy.context.scene
    identifier = scene.get("botanical_asset")
    if not identifier:
        raise ValueError("Open the silver fir source to export it")
    paths = [output / (identifier + ".fbx"), output / "Fir_NeedleLitter.fbx"]
    if any(path.exists() for path in paths):
        raise FileExistsError("Choose a fresh export directory")
    output.mkdir(parents=True, exist_ok=True)
    owners = ("GAME_LOD", "ACCESSORIES", "EXPORT", "COLLISION")
    for name in owners:
        set_visibility(bpy.data.collections[name], True)
    branches = [obj for name in ("LOD0", "LOD1", "LOD2", "Basal epiphytes", "COLLISION", "EXPORT", "Wind rig")
                for obj in bpy.data.collections[name].objects]
    export_fbx(paths[0], branches)
    export_fbx(paths[1], list(bpy.data.collections["Independent litter"].objects))


def rename_runtime(entries, lod):
    for obj, _ in entries:
        # Blender makes duplicate in-memory names unique before this stable export label is assigned.
        label = obj.name.split(".")[0]
        obj.name = obj.data.name = f"{label}_L{lod}"


def build(profile, output, overrides, reuse_maps=False):
    filename = output / (profile["id"] + ".blend")
    if filename.exists():
        raise FileExistsError(f"Choose a fresh staging directory to preserve {filename}")
    textures = output / "Textures"
    sources = output / "SourceTextures"
    for folder in (textures, sources):
        folder.mkdir(parents=True, exist_ok=True)

    print("Making botanical curves and ramule atlas", flush=True)
    stem, boughs = scaffolds(profile, overrides)
    root_axes = roots(profile, "Rocky", overrides)
    branches, shoots, cone_sites = canopy(profile, stem, boughs, overrides)
    library = modules()
    if reuse_maps:
        image = bpy.data.images.load(str(textures / "T_Fir_Sprays_BaseColor.png"), check_existing=True)
        pixels = image_pixels(image)
        coverage = {}
        for variant, _ in enumerate(library):
            for reverse in (False, True):
                x, y = atlas_cell(variant, reverse)
                area = pixels[y + MARGIN:y + MARGIN + ATLAS_INNER, x + MARGIN:x + MARGIN + ATLAS_INNER, 3]
                coverage[f"{variant}:{'underside' if reverse else 'top'}"] = round(float(area.mean()), 4)
    else:
        bark_maps(textures, sources, profile["seed"])
        needle_maps(textures)
        accessory_maps(textures, profile["seed"])
        coverage = bake_atlas(textures, library)
    pbr = materials(textures, LAB_TEXTURES)

    high = collection("HIGH_POLY")
    canopy_high = collection("Ramule instances", high)
    modules_owner = collection("FOLIAGE_MODULES")
    game_root = collection("GAME_LOD")
    game = [collection(f"LOD{i}", game_root) for i in range(3)]
    accessories = collection("ACCESSORIES")
    models = collection("Accessory modules", accessories)
    appendices = collection("Basal epiphytes", accessories)
    debris = collection("Independent litter", accessories)
    guide = collection("SOURCE_GUIDES")
    terrain = collection("ROOT_MODULES")
    colliders = collection("COLLISION")
    export_owner = collection("EXPORT")
    rig_owner = collection("Wind rig", export_owner)
    review_owner = collection("REVIEW")
    macro_owner = collection("Detached studies", review_owner)
    guides(guide, stem, boughs, root_axes, branches)

    print(f"Making wood and {len(shoots)} attached ramules", flush=True)
    runtime = body_geometry(stem, root_axes, boughs, branches, game, high, pbr, sources)
    rig = build_rig(stem, boughs, rig_owner)
    for lod, owner in enumerate(game):
        print(f"Making runtime LOD {lod}", flush=True)
        runtime[lod].extend(foliage_meshes(shoots, library, lod, owner, pbr))
        runtime[lod].extend(seasonal_meshes(shoots, cone_sites, lod, owner, pbr))
        for obj, data in runtime[lod]:
            skin(obj, data, rig, boughs)
        rename_runtime(runtime[lod], lod)
    instance_library(canopy_high, modules_owner, shoots, library, pbr)
    habitat = epiphytes(runtime[0][0][0], root_axes, appendices, pbr, profile["seed"])
    litter_mesh = litter(debris, pbr["NeedleLitter"], profile["seed"])
    accessory_library(models, pbr)
    cols = collision(stem, root_axes, boughs, colliders, pbr["Bark"])
    limb = next(b for b in boughs if b.name == "Bough_01_2")
    anchors(export_owner, limb, root_axes)
    for name in ("Anchor_Perch", "Anchor_Fork"):
        obj = bpy.data.objects[name]
        obj["wind_bone"] = f"Wind_Bough_{boughs.index(limb) + 1:03}"
    unit_reference(export_owner, pbr["EndGrain"])

    ground(review_owner, pbr["Ground"], size=145, steps=10).location.z = -.23
    ground(review_owner, pbr["Ground"], "Rocky", 15, 156)
    marker = human_scale(review_owner)
    marker.hide_render = True
    scene = configure_scene(review_owner, studio=False)
    poses = cameras(review_owner)
    bpy.data.objects.remove(poses["09-branch"], do_unlink=True)
    cone_local = select_profile_pose(review_owner, export_owner, cone_sites, shoots)
    macro_studies(macro_owner, review_owner, pbr)
    scene.camera = poses["04-whole"]
    scene["botanical_asset"] = profile["id"]
    scene["generator_version"] = profile["version"]
    scene["seed"] = profile["seed"]
    scene["staging"] = "Generate to a fresh directory. The editable source and guide overrides are inputs."

    print("Checking flat, sloped and rocky root profiles", flush=True)
    station_audit = {}
    for station in ROOT_STATIONS:
        local_roots = root_axes if station == "Rocky" else roots(profile, station)
        station_audit[station] = terrain_contacts(local_roots, station)
        if station == "Rocky":
            continue
        owner = collection(station, terrain)
        piece = union_core(stem, local_roots, owner, pbr["Bark"], False)
        piece.name = "FirRootTest_" + station
        ground(owner, pbr["Ground"], station, 15, 140)
        set_visibility(owner, False)

    meshes = [obj for part in runtime for obj, _ in part]
    result = {
        "profile": profile["id"], "seed": profile["seed"], "version": profile["version"], "blender": bpy.app.version_string,
        "primary_live_axes": sum(not b.dead for b in boughs), "secondary_axes": len(branches),
        "shoots": len(shoots), "summer_cone_sites": len(cone_sites), "cone_camera_site_blender_m": cone_local,
        "spray_atlas_coverage": coverage, "meshes": asset_audit([*meshes, *habitat, *cols, litter_mesh])
    }
    (output / "MeshAudit.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    (output / "RootStations.json").write_text(json.dumps(station_audit, indent=2), encoding="utf-8")
    print("Exporting the skinned FBX and independent litter", flush=True)
    exported = [obj for obj in export_owner.objects] + [rig, *meshes, *habitat, *cols]
    export_fbx(output / (profile["id"] + ".fbx"), exported)
    export_fbx(output / "Fir_NeedleLitter.fbx", [litter_mesh])

    for owner in (high, modules_owner, models, colliders, export_owner, macro_owner, terrain, game[1], game[2]):
        set_visibility(owner, False)
    # The rig is the parent of the game meshes and is needed during evaluation.
    export_owner.hide_viewport = False
    export_owner.hide_render = False
    for obj in export_owner.objects:
        obj.hide_set(True)
        obj.hide_render = True
    rig.hide_set(True)
    for lod, part in enumerate(runtime):
        for obj, _ in part:
            if obj.name.startswith(("Season_Autumn", "Season_Spring", "Season_Winter")):
                obj.hide_render = True
                obj.hide_set(True)
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.file.pack_all()
    save(filename)
    print(f"Generated {filename}", flush=True)


def review(args):
    scene = bpy.context.scene
    if "botanical_asset" not in scene:
        raise RuntimeError("Open the generated fir .blend in Blender before calling review")
    if args.neutral:
        neutral_lighting(scene)
    direction = args.output / ("neutral" if args.neutral else "natural")
    names = args.views or ["01-front", "02-profile", "03-rear", "04-whole", "05-eye", "06-top",
                           "07-collar", "08-bark", "09-branch", "10-needle-upper", "11-needle-reverse", "12-cones"]
    bpy.data.collections["Detached studies"].hide_render = False
    for name in names:
        station = {"14-root-flat": "Flat", "15-root-slope": "Slope", "16-root-rocky": "Rocky"}.get(name)
        if station:
            render_station(scene, name, station, direction)
            continue
        if name in {"04-whole", "05-eye"} and args.neutral:
            bpy.data.objects["Reference_1.70m"].hide_render = False
        else:
            bpy.data.objects["Reference_1.70m"].hide_render = True
        camera = scene.objects[name]
        width, height = (1040, 1220) if name[:2] in {"01", "02", "03", "04"} else (1192, 924)
        render_views(scene, [camera], direction, width, height, 26)


def render_station(scene, name, station, direction):
    review_owner = bpy.data.collections["REVIEW"]
    camera = camera_at(name, VIEWS["07-collar"], review_owner)
    original_collections = ("GAME_LOD", "Basal epiphytes", "Independent litter")
    ordinary_ground = [obj for obj in review_owner.objects if obj.name.startswith("ReviewGround_")]
    has_alternate = station != "Rocky"
    if has_alternate:
        for coll in original_collections:
            bpy.data.collections[coll].hide_render = True
        for obj in ordinary_ground:
            obj.hide_render = True
        bpy.data.collections["ROOT_MODULES"].hide_render = False
        bpy.data.collections[station].hide_render = False
    try:
        render_views(scene, [camera], direction, 1192, 924, 26)
    finally:
        if has_alternate:
            bpy.data.collections[station].hide_render = True
            bpy.data.collections["ROOT_MODULES"].hide_render = True
            for coll in original_collections:
                bpy.data.collections[coll].hide_render = False
            for obj in ordinary_ground:
                obj.hide_render = False
