"""Build a self-contained Blender source, audit the meshes and stage the Unity FBX."""

import json
import math

import bmesh
import bpy
from mathutils import Vector

from baobab_canopy import editable_canopy, leaf_modules, make_canopy, placements
from baobab_growth import architecture, guide_collection, joined_wood, make_lod_wood, rng_for, smooth_axis, sweep, wind
from baobab_materials import create_materials
from baobab_organs import SURFACES, flower, fruit, modules
from baobab_review import render_review, setup_review, station_height
from baobab_wind import WindRig
from oak_geometry import MeshData, copy_mesh
from oak_materials import raw_image
from oak_review import camera_at, configure_scene
from produce_oak import collection, locator, save, unit_reference


def anatomy_anchors(structural, roots, wood, owner):
    locator("Anchor_Ground", (0, 0, 0), owner)
    axes = {axis.name: axis for axis in structural + roots}
    for name, axis_name, t in [
        ("Anchor_Perch_West", "WestElbow", 0.70), ("Anchor_Fork_East", "EastCandelabra", 0.48),
        ("Anchor_Fork_North", "NorthArch", 0.52), ("Anchor_Root_Front", "Root_Front", 0.63),
    ]:
        p, _direction, radius = axes[axis_name].at(t)
        locator(name, p + Vector((0, 0, radius * (0.56 if "Root" in name else 0.91))), owner, 0.12)
    origin = Vector((0.30, -5.0, 1.78))
    found, hit, normal, _ = wood.ray_cast(origin, Vector((0, 1, 0)))
    if found:
        n = locator("Anchor_WeatheredScar", hit, owner, 0.08)
        n.rotation_euler = normal.to_track_quat("Z", "Y").to_euler()
        n["habitat"] = "Optional crustose lichen near a healed fold"
    return hit if found else Vector((0.30, -2.23, 1.78)), normal if found else Vector((0, -1, 0))


def make_collision(stem, roots, material, owner):
    points = [(*p[:3], p[3] * 0.948) for p in stem.guides if p[2] < 7.01]
    points.append((0.40, 0.49, 7.30, 1.24))
    body = smooth_axis("Stem", 0, points, root=False)
    stem_data, root_data = MeshData(), MeshData()
    sweep(stem_data, body, 16, step=6)
    for root in roots:
        actor = smooth_axis(root.name, root.order, [(*p[:3], p[3] * 0.91) for p in root.guides],
                            phase=root.phase, root=True)
        sweep(root_data, actor, 8, step=3)
    stem_data.object("COL_Baobab_Stem", [material], owner, smooth=False)
    root_data.object("COL_Baobab_Roots", [material], owner, smooth=False)


def reproductive_states(profile, levels, materials, owner, rig):
    surfaces = [materials[key] for key in SURFACES]
    candidates = [axis for axis in levels[3] if 2.0 < math.hypot(axis.points[-1].x, axis.points[-1].y) < 8.4]
    rng = rng_for(profile["seed"], "ReproductiveLayout")
    choices = rng.sample(candidates, min(34, len(candidates)))
    targets = {name: (MeshData(), []) for name in ("Flowering", "ImmatureFruit", "MatureFruit")}
    for i, axis in enumerate(choices):
        p, _d, r = axis.at(rng.uniform(0.52, 0.87))
        p.z -= r * 0.68
        seed = rng.getrandbits(32)
        if i < 19:
            data, axes = targets["Flowering"]
            before = len(data.vertices)
            flower(data, p, rng.uniform(0.24, 0.53), seed, "Bud" if i % 5 == 3 else "Open",
                   color=wind(p, axis, 0.32))
            axes.extend([axis.name] * (len(data.vertices) - before))
        if i % 2 == 0:
            data, axes = targets["ImmatureFruit"]
            before = len(data.vertices)
            fruit(data, p, rng.uniform(0.24, 0.47), seed, "Immature")
            axes.extend([axis.name] * (len(data.vertices) - before))
        data, axes = targets["MatureFruit"]
        before = len(data.vertices)
        fruit(data, p, rng.uniform(0.29, 0.57), seed, "Mature")
        axes.extend([axis.name] * (len(data.vertices) - before))
    for name, (data, axes) in targets.items():
        obj = data.object("Baobab_" + name, surfaces, owner)
        rig.bind(obj, iter(axes))
        obj.hide_render = obj.hide_viewport = True


def sculpt(master, height, owner):
    high = copy_mesh(master, "Baobab_Wood_Sculpt", owner, 1)
    sub = high.modifiers.new("Editable bark sculpt topology", "SUBSURF")
    sub.subdivision_type = "SIMPLE"
    sub.levels = sub.render_levels = 1
    texture = bpy.data.textures.new("Baobab relief in metres", type="IMAGE")
    texture.image = raw_image(height, True)
    relief = high.modifiers.new("Slits, thalli and fiber relief", "DISPLACE")
    relief.texture = texture
    relief.texture_coords = "UV"
    relief.uv_layer = "SurfaceUV"
    relief.strength = 0.028
    relief.mid_level = 0.56


def study_scene(tree_scene, sources, leaves):
    scene = bpy.data.scenes.new("Baobab Botanical Studies")
    bpy.context.window.scene = scene
    owner = collection("Botanical lighting and optics")
    configure_scene(owner, studio=True)
    scene.view_settings.exposure = 0.45
    angular = next(obj for obj in owner.objects if obj.type == "LIGHT")
    angular.rotation_euler = Vector((0.32, 0.51, -0.78)).to_track_quat("-Z", "Y").to_euler()
    subjects = collection("Botanical modules")

    def place(source, location, rotation=(0, 0, 0)):
        instance = source.copy()
        instance.name = "Study " + source.name
        instance.location = location
        instance.rotation_euler = rotation
        subjects.objects.link(instance)
        return instance

    place(sources["Flower_Open"], (0, 0, 0.38))
    place(sources["Flower_Bud"], (-0.24, 0.23, 0.315))
    place(leaves[1], (3.0, -0.096, 0.15), (0.19, 0.0, -0.09))
    place(sources["Capsule_Mature"], (6.08, 0.0, 0.52), (0.06, 0.11, 0.08))
    place(sources["Capsule_Immature"], (5.85, 0.16, 0.49), (0.02, -0.21, -0.15))
    place(sources["Fallen_Section"], (9, 0, 0), (0, 0, -0.28))
    for name, spec in {
        "10-flower": ((0.18, -0.62, -0.094), (0.01, 0.03, 0.027), 69),
        "11-leaf-face": ((3.09, -0.18, 0.64), (3.0, 0.012, 0.13), 65),
        "12-leaf-back": ((2.94, -0.20, -0.29), (3.0, 0.005, 0.144), 64),
        "13-pods": ((5.86, -0.87, 0.24), (6.01, 0.07, 0.098), 64),
        "14-section": ((9.10, -0.32, 0.64), (9.0, 0.006, 0.076), 67),
        "19-bud": ((-0.32, -0.075, 0.06), (-0.23, 0.23, 0.036), 66),
    }.items():
        cam = camera_at(name, spec, owner)
        cam.data.clip_start = 0.005
        scene.camera = cam if name == "10-flower" or scene.camera is None else scene.camera
    bpy.context.window.scene = tree_scene


def mesh_audit(obj):
    mesh = obj.data
    mesh.calc_loop_triangles()
    triangles = mesh.loop_triangles
    if not triangles or not mesh.uv_layers:
        raise RuntimeError(f"Missing triangles or UVs on {obj.name}")
    degenerates = sum(t.area < 1e-12 for t in triangles)
    if degenerates:
        raise RuntimeError(f"{obj.name}: {degenerates} degenerate triangles")
    return {
        "vertices": len(mesh.vertices), "triangles": len(triangles),
        "uvLayers": list(mesh.uv_layers.keys()), "surfaceAreaM2": round(sum(t.area for t in triangles), 5),
        "wind": "Wind" in mesh.color_attributes,
        "skinJoints": len(obj.vertex_groups),
        "materials": [m.name for m in mesh.materials], "degenerates": degenerates,
    }


def export_model(profile, directory):
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    model = directory / (profile["id"] + ".fbx")
    if model.exists():
        raise FileExistsError(f"Choose a new export directory: {model}")
    root = bpy.data.collections["EXPORT"]
    states = [(group, group.hide_viewport) for group in [root, *root.children_recursive]]
    objects = [(obj, obj.hide_viewport) for obj in root.all_objects]
    try:
        for group, _ in states:
            group.hide_viewport = False
        for obj, _ in objects:
            obj.hide_viewport = False
        bpy.context.view_layer.update()
        bpy.ops.object.select_all(action="DESELECT")
        audit = {}
        bounds, lods = {}, {}
        for obj, _ in sorted(objects, key=lambda item: item[0].name):
            obj.select_set(True)
            if obj.type == "MESH":
                audit[obj.name] = mesh_audit(obj)
        for lod in range(3):
            names = [name for name in audit if name.endswith(f"_LOD{lod}")]
            lods[lod] = {key: sum(audit[name][key] for name in names) for key in ("vertices", "triangles")}
            extrema = [obj.matrix_world @ Vector(p) for obj, _ in objects if obj.name in names for p in obj.bound_box]
            bounds[lod] = [[round(fn(v[i] for v in extrema), 4) for i in range(3)] for fn in (min, max)]
        bpy.ops.export_scene.fbx(filepath=str(model), use_selection=True, object_types={"MESH", "EMPTY", "ARMATURE"},
                                 axis_forward="-Z", axis_up="Y", global_scale=1.0, apply_unit_scale=True,
                                 use_custom_props=True, use_mesh_modifiers=True, mesh_smooth_type="OFF",
                                 bake_anim=False, add_leaf_bones=False, use_armature_deform_only=True,
                                 use_triangles=True, path_mode="STRIP", colors_type="LINEAR")
        (directory / "MeshAudit.json").write_text(json.dumps({
            "asset": profile["id"], "blender": bpy.app.version_string, "seed": profile["seed"],
            "axis": "Blender Z-up, metre; FBX Y-up, -Z front", "lodTotals": lods,
            "boundsBlenderM": bounds, "meshes": audit,
        }, indent=2) + "\n", encoding="utf-8")
    finally:
        for obj, hide in objects:
            obj.hide_viewport = hide
        for group, hide in states:
            group.hide_viewport = hide


def root_audit(master, roots, output):
    bm = bmesh.new()
    bm.from_mesh(master.data)
    weld = {
        "nonManifoldEdges": sum(not e.is_manifold for e in bm.edges),
        "signedVolumeM3": round(bm.calc_volume(signed=True), 4),
    }
    bm.free()
    if weld["nonManifoldEdges"] or weld["signedVolumeM3"] <= 0:
        raise RuntimeError(f"Expected closed outward welded wood: {weld}")
    stations = {}
    for station in ("Flat", "Slope", "Laterite"):
        readings = []
        for axis in roots:
            p = axis.points[-1]
            top = p.z + axis.radii[-1] * 0.64
            finish = station_height(p.x, p.y, station) - top
            if finish <= 0:
                raise RuntimeError(f"{axis.name} exits the ground in {station}.")
            readings.append(dict(axis=axis.name, terminalDepthM=round(finish, 3),
                                 terminalPositionM=[round(v, 3) for v in p]))
        stations[station] = readings
    stem = []
    for theta in (0.0, math.pi / 2, math.pi / 4, -math.pi / 4):
        u = Vector((math.cos(theta), math.sin(theta), 0))
        shift = Vector((0, 0, 1.3))
        hits = [master.ray_cast(shift + u * (5.0 * sign), u * -sign) for sign in (1, -1)]
        if all(hit[0] for hit in hits):
            stem.append(round((hits[0][1] - hits[1][1]).length, 3))
    (output / "AnatomyAudit.json").write_text(json.dumps({
        "wood": weld, "diametersAt1_3M": stem, "stations": stations,
    }, indent=2) + "\n", encoding="utf-8")


def produce(profile, args):
    directory = args.assets.resolve()
    directory.mkdir(parents=True)
    textures, source_maps = directory / "Textures", directory / "SourceMaps"
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene, _cameras = setup_review()
    scene["asset"] = profile["id"]
    scene["seed"] = profile["seed"]
    scene["taxon"] = profile["taxon"]
    source_profile = bpy.data.texts.new("Adansonia digitata profile.json")
    source_profile.write(json.dumps(profile, indent=2))
    source_guides = collection("SOURCE_GUIDES")
    high = collection("HIGH_POLY")
    leaf_library = collection("FOLIAGE_MODULES")
    organs = collection("ACCESSORIES")
    tree = collection("EXPORT")
    game = collection("GAME_LOD", tree)
    groups = [collection(f"LOD{i}", game) for i in range(3)]
    colliders = collection("COLLISION", tree)
    rig_owner = collection("WIND_RIG", tree)
    anchors = collection("HABITAT_ANCHORS", tree)
    states = collection("SEASONAL_ORGANS", tree)
    markers = collection("UNIT_REFERENCE", tree)
    stock = collection("ACCESSORY_EXPORT", tree)

    material = create_materials(textures, source_maps, profile["seed"])
    structural, roots, levels = architecture(profile)
    guide_collection(structural + roots + [axis for group in levels.values() for axis in group], source_guides)
    fused = structural + roots + [axis for axis in levels[2] if axis.radii[0] >= 0.14]
    master = joined_wood(fused, profile, material["wood"], high)
    root_audit(master, roots, directory)
    rig = WindRig(structural, roots, levels, rig_owner)
    print("Welded body and measured root stations", flush=True)
    make_lod_wood(fused, levels, master, profile, material["wood"], groups, rig)
    sculpt(master, source_maps / "T_Baobab_Bark_Height.png", high)
    spot, normal = anatomy_anchors(structural, roots, master, anchors)
    cameras = bpy.data.collections["REVIEW"]
    for prefix, distance in (("15-bark20cm", 0.20), ("16-bark50cm", 0.50), ("18-bark2m", 2.0)):
        cam = camera_at(prefix, (spot + normal * distance, spot, 42), cameras)
        cam.data.clip_start = 0.005
    make_collision(structural[0], roots, material["wood"], colliders)
    unit_reference(markers, material["wood"])
    leaves = placements(profile, structural, levels)
    print(f"Making {len(leaves)} compound leaves in three LODs", flush=True)
    make_canopy(leaves, material, groups, rig)
    prototypes = leaf_modules(leaf_library, material)
    editable_canopy(leaves, prototypes, source_guides)
    accessories = modules(organs, material, profile["seed"])
    for key, obj in accessories.items():
        copy = obj.copy()
        copy.name = "Module_" + key
        stock.objects.link(copy)
    reproductive_states(profile, levels, material, states, rig)
    study_scene(scene, accessories, prototypes)
    for group in [source_guides, high, leaf_library, organs, colliders, anchors, states, markers, stock, *groups[1:]]:
        group.hide_render = group.hide_viewport = True
    bpy.ops.file.pack_all()
    save(args.output)
    export_model(profile, directory)
    render_review(scene, args)


def refresh_organs(profile, args):
    """Regenerate the botanical modules from an open source without changing its wood or foliage."""
    scene = bpy.data.scenes["Baobab Field Review"]
    bpy.context.window.scene = scene
    guides = bpy.data.texts["Adansonia digitata profile.json"].as_string()
    if json.loads(guides) != profile:
        raise ValueError("Use the same anatomical profile as the open Blender source.")
    material = {key: bpy.data.materials[name] for key, name in (
        ("wood", "Baobab_Bark"), ("leaf", "Baobab_Leaf"), ("organs", "Baobab_Organs"), ("petals", "Baobab_Petals"))}
    study = bpy.data.scenes["Baobab Botanical Studies"]
    groups = [bpy.data.collections[name] for name in ("ACCESSORIES", "ACCESSORY_EXPORT", "SEASONAL_ORGANS")]
    previous = set(study.objects)
    for group in groups:
        previous.update(group.objects)
    for obj in previous:
        bpy.data.objects.remove(obj, do_unlink=True)
    for group in list(study.collection.children):
        bpy.data.collections.remove(group)
    bpy.data.scenes.remove(study)
    structural, roots, levels = architecture(profile)
    rig = WindRig(structural, roots, levels, bpy.data.collections["WIND_RIG"], bpy.data.objects["Baobab_WindRig"])
    accessories = modules(groups[0], material, profile["seed"])
    for key, obj in accessories.items():
        copy = obj.copy()
        copy.name = "Module_" + key
        groups[1].objects.link(copy)
    reproductive_states(profile, levels, material, groups[2], rig)
    leaf_library = bpy.data.collections["FOLIAGE_MODULES"]
    study_scene(scene, accessories, [leaf_library.objects[f"Leaf_{name}"] for name in
                ("FiveElliptic", "SevenExtended", "SixBroad", "FiveCompact")])
    save(args.output)
    export_model(profile, args.assets)
    render_review(scene, args)
