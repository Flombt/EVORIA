"""Assemble, inspect and export the versioned sycamore source."""

import json
import math
from pathlib import Path
import random

import bpy
import numpy as np
from mathutils import Vector

from beech_growth import BeechMesh, bind, build_rig, project_axial
from oak_geometry import Axis, UP, apply, copy_mesh, create_guides, frame
from oak_materials import raw_image
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, locator, save, unit_reference
from produce_sycamore import VIEWS, cameras, ground
from sycamore_canopy import blade, canopy, leaf_bank, shoot_leaves, tube
from sycamore_growth import family, grow, root_axes, sweep, terrain
from sycamore_habitats import anchors, dead_stub, flower_cluster, fruit_cluster, ground_modules, habitat, seasons, ellipsoid
from sycamore_materials import build_maps, load_materials


def slice_axis(axis, start, stop):
    return Axis(axis.name, axis.order, axis.guides, axis.points[start:stop], axis.radii[start:stop],
                axis.lengths[start:stop], axis.base, axis.phase, axis.root, axis.dead)


def collet_uv(mesh, stem):
    """Give the fused collar a continuous polar chart that follows radial growth."""
    points = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", points)
    x, y, z = points.reshape(-1, 3).T
    radius = np.hypot(x, y)
    angle = np.arctan2(-x, y)
    turns = max(1, round(math.tau * stem.radii[len(stem.radii) // 4] / 0.96))
    # Around the bole the chart matches the first transported sweep frame.
    u = turns * angle / math.tau
    v = (z - stem.points[0].z + np.maximum(0, radius - 0.45) * 0.86) / 1.2
    weight = np.clip((1.31 - z) / 0.77, 0, 1)
    weight = weight * weight * (3 - 2 * weight)
    junction = np.clip((1.02 - radius) / 0.42, 0, 1)
    weight *= 0.84 * junction * junction * (3 - 2 * junction)
    coordinates = np.column_stack((u, v))
    data = mesh.uv_layers["SurfaceUV"].uv
    for facet in mesh.polygons:
        indices = np.asarray(facet.vertices)
        shares = weight[indices]
        if not shares.any():
            continue
        mapped = coordinates[indices].copy()
        mapped[:, 0] -= turns * np.rint((mapped[:, 0] - mapped[0, 0]) / turns)
        original = np.array([data[i].vector for i in facet.loop_indices])
        mapped -= np.rint(np.mean(mapped - original, axis=0))
        blended = original * (1 - shares[:, None]) + mapped * shares[:, None]
        for i, uv in zip(facet.loop_indices, blended):
            data[i].vector = uv


def fuse(axes, owner, name, materials, indices, voxel, stub=None):
    data = BeechMesh()
    for axis in axes:
        sides = 72 if axis.order == 0 else 32 if axis.root else 24 if axis.order == 1 else 16
        sweep(data, axis, sides, family(axis, indices))
    raw = data.object("Axial projection source", [materials["MapleBark"]], owner)
    solid = copy_mesh(raw, name, owner, 1)
    join = solid.modifiers.new("Localized continuous wood and root junctions", "REMESH")
    join.mode = "VOXEL"
    join.voxel_size = voxel
    join.use_smooth_shade = True
    apply(solid, join)
    relax = solid.modifiers.new("Relax junctions at voxel scale", "SMOOTH")
    relax.factor = 0.68
    relax.iterations = 3
    apply(solid, relax)
    project_axial(raw.data, solid.data, data.families)
    collet_uv(solid.data, axes[0])
    old_mesh = raw.data
    bpy.data.objects.remove(raw, do_unlink=True)
    bpy.data.meshes.remove(old_mesh)
    if stub:
        solid.data.materials.append(materials["MapleWood"])
        cut, direction = stub.points[-1], (stub.points[-1] - stub.points[-2]).normalized()
        for facet in solid.data.polygons:
            difference = facet.center - cut
            if difference.length < 0.078 and difference.dot(direction) > -0.030 and facet.normal.dot(direction) > 0.58:
                facet.material_index = 1
    return solid


def relief(obj, texture, strength, apply_now):
    modifier = obj.modifiers.new("Exfoliating plate displacement", "DISPLACE")
    modifier.texture, modifier.texture_coords = texture, "UV"
    modifier.uv_layer = "SurfaceUV"
    modifier.strength = strength
    if apply_now:
        apply(obj, modifier)


def build_wood(primaries, roots, layers, stub, lods, source, materials, texture):
    indices = {axis.name: i for i, axis in enumerate(primaries)}
    woody_laterals = [axis for axis in layers[2] if axis.radii[0] > 0.072]
    core, outside = [], []
    for axis in primaries + woody_laterals:
        split = max((i for i, radius in enumerate(axis.radii) if radius >= 0.042), default=len(axis.radii) - 1)
        if split < len(axis.points) - 2 and split > 3:
            # Keep the high-resolution continuation seated inside the voxel-fused end.
            core.append(slice_axis(axis, 0, min(split + 3, len(axis.points))))
            outside.append(slice_axis(axis, split - 1, len(axis.points)))
        else:
            core.append(axis)
    solid = fuse(core + roots + [stub], source, "Maple_Bole_Master", materials, indices, 0.035, stub)
    art = copy_mesh(solid, "Maple_Bark_Sculpt_High", source, 1)
    resolution = art.modifiers.new("Near bark surface tessellation", "SUBSURF")
    resolution.subdivision_type = "SIMPLE"
    resolution.levels = resolution.render_levels = 1
    relief(art, texture, 0.081, False)
    objects = []
    rest = outside + [axis for axis in layers[2] if axis not in woody_laterals] + layers[3] + layers[4]
    for level, (owner, ratio) in enumerate(zip(lods, (1.0, 0.36, 0.12))):
        stem = copy_mesh(solid, f"Maple_FusedWood_LOD{level}", owner, ratio)
        if level == 0:
            relief(stem, texture, 0.051, True)
        twigs = BeechMesh()
        for axis in rest:
            if level == 2 and axis.order == 4:
                continue
            sides = (12, 8, 6, 4) if level == 0 else (8, 6, 4, 3) if level == 1 else (6, 5, 3, 3)
            number = min(axis.order, 4)
            sweep(twigs, axis, sides[max(0, number - 1)], family(axis, indices),
                  step=2 if number < 3 and level > 0 else 1, simple=level > 0)
        objects += [stem, twigs.object(f"Maple_YoungWood_LOD{level}", [materials["MapleYoung"]], owner)]
    print(f"Fused {len(core)} trunk/scaffold segments with {len(roots)} roots: {len(solid.data.polygons)} quads", flush=True)
    return objects, solid


def build_colliders(primaries, roots, owner, materials):
    trunk = Axis.make("CollisionStem", 0, primaries[0].guides[:6])
    for axis in [trunk] + roots[:-1]:
        data = BeechMesh()
        sweep(data, axis, 12 if axis.order == 0 else 8, -1, step=4, simple=True)
        data.object("COL_Maple_Stem" if axis is trunk else "COL_Maple_" + axis.name, [materials["MapleBark"]], owner, False)


def add_review(profile, primaries, roots, layers, assets, material, stage):
    root = collection("REVIEW")
    scene = configure_scene(root, studio=False)
    scene.name = "Sycamore Hero"
    ground(profile, "Flat", root, material["ReviewGround"], 116, 2)
    mark_group = collection("Metric reference, hidden from final renders", root)
    unit_reference(mark_group, base_material("Survey amber", (0.41, 0.27, 0.08)))
    mark_group.hide_render = True
    mark_group.hide_viewport = True
    views = cameras(root)
    views["08-bark"].data.lens = 39
    # Prefer an accessible lower lateral with enough space to frame real attached leaves.
    twig = min(layers[4], key=lambda a: (a.points[-1] - Vector((-4.6, -3.0, 8.25))).length_squared)
    origin, direction, _ = twig.at(0.62)
    offset = frame(direction)[0]
    close = camera_at("16-in-situ-leaves", (origin + offset * 0.53 + UP * 0.15, origin, 41), root)
    close.data.clip_start = 0.008
    views["16-in-situ-leaves"] = close
    scene.camera = views["04-three-quarter"]
    scene.render.resolution_x = scene.render.resolution_y = 1200
    stage["leaf_anchor"] = {
        "blender_m": list(origin), "view_from": list((offset * 0.53 + UP * 0.15).normalized())
    }
    locator("Anchor_Maple_LeafStudy", origin, assets, 0.06)


def organ_study(material):
    scene = bpy.data.scenes.new("Sycamore Organs")
    with bpy.context.temp_override(scene=scene, view_layer=scene.view_layers[0]):
        review = collection("ORGAN_STUDY")
        configure_scene(review, studio=True)
        foliage, stems, fruit, flowers = [BeechMesh() for _ in range(4)]
        twig = Axis.make("Opposite shoot", 4, [(0.012, -0.19, 0, 0.0041), (-0.015, -0.035, 0.025, 0.0033),
                                               (-0.007, 0.122, 0.052, 0.0021), (0.024, 0.213, 0.04, 0.0008)])
        sweep(stems, twig, 10, -1)
        for leaf, petiole in shoot_leaves(twig, 0, random.Random(162)):
            blade(foliage, leaf, detail=2)
            tube(stems, petiole, (0.00145, 0.00109, 0.00068), 6, 0, 0, 4)
        foliage.object("Maple study laminae", [material["MapleLeaf"]], review)
        stems.object("Maple study twig and petioles", [material["MaplePetiole"]], review)
        fruit_cluster(fruit, Vector((1.3, 0.0, 0.085)), Vector((1, 0, 0)), 0, 0, random.Random(779), False, close=True)
        fruit.object("Maple study paired fruits", [material["MapleSamara"], material["MaplePetiole"]], review)
        flower_cluster(flowers, Vector((-1.3, 0.0, 0.07)), Vector((1, 0, 0)), 0, 0, random.Random(629), close=True)
        flowers.object("Maple study spring thyrse", [material["MapleFlower"], material["MapleAnther"], material["MaplePetiole"]], review)
        dormant = BeechMesh()
        winter = Axis.make("Dormant sample", 4, [(2.55, -0.13, 0, 0.0035), (2.57, 0, 0.015, 0.0029), (2.56, 0.12, 0.024, 0.0012)])
        sweep(dormant, winter, 12, 0)
        for fraction in (0.34, 0.62, 0.90):
            p, heading, radius = winter.at(fraction)
            side = frame(heading)[0]
            for sign in (-1, 1):
                axis = (heading * 0.6 + side * sign * 0.65 + UP * 0.15).normalized()
                ellipsoid(dormant, p + side * sign * radius + axis * 0.004, axis, (0.0033, 0.0031, 0.0064), 0, 0, 1)
        dormant.object("Maple study opposite winter buds", [material["MapleYoung"], material["MapleBud"]], review)
        views = {
            "12-leaf-front": ((0.14, -0.12, 1.02), (0.026, 0.04, 0.035), 49),
            "13-leaf-back": ((0.024, -0.096, -1.02), (0.026, 0.04, 0.035), 51),
            "14-samaras": ((1.36, -0.248, 0.085), (1.30, 0, -0.015), 43),
            "15-flowers": ((-1.29, -0.198, 0.038), (-1.30, 0, 0.017), 46),
            "17-buds": ((2.59, -0.05, 0.225), (2.56, 0.02, 0.013), 51),
        }
        for name, view in views.items():
            cam = camera_at(name, view, review)
            cam.data.clip_start = 0.003
        scene.camera = scene.objects["12-leaf-front"]
    return scene


def root_stations(profile, primaries, materials):
    report = {}
    for station in profile["stations"]:
        scene = bpy.data.scenes.new(f"Sycamore station {station}")
        roots = root_axes(profile, station)
        with bpy.context.temp_override(scene=scene, view_layer=scene.view_layers[0]):
            owner = collection("ROOT_MODULES")
            stem = Axis.make("StationStem", 0, primaries[0].guides[:5])
            fuse([stem] + roots, owner, f"Collet_{station}", materials, {"StationStem": 0}, 0.027)
            configure_scene(owner, studio=True)
            ground(profile, station, owner, materials["ReviewGround"], 4.6, 86)
            if station == "Scree":
                stones = BeechMesh()
                for point, dimensions in (((-1.56, -0.49), (0.24, 0.34, 0.17)),
                                          ((-0.98, -0.95), (0.28, 0.21, 0.11)),
                                          ((-2.36, -0.76), (0.37, 0.29, 0.13)),
                                          ((-1.13, 0.72), (0.23, 0.36, 0.13))):
                    x, y = point
                    origin = Vector((x, y, terrain(profile, station, x, y) - 0.045))
                    ellipsoid(stones, origin, Vector((0.08, -0.24, 0.97)).normalized(), dimensions, -1, 0, 0, sides=7, rings=4)
                stones.object("Scree limestone fragments", [materials["MapleScree"]], owner, False)
            scene.camera = camera_at(f"station-{station.lower()}", ((-3.43, -3.15, 1.69), (-0.37, -0.25, 0.44), 46), owner)
        checks = []
        for root in roots:
            x, y, z = root.points[-1]
            terminal = round(z + root.radii[-1] - terrain(profile, station, x, y), 3)
            emergence = max(float(p.z) + r * 0.83 - terrain(profile, station, p.x, p.y)
                            for p, r in zip(root.points, root.radii))
            checks.append({"axis": root.name, "terminal_top_below_ground_m": terminal, "maximum_top_above_ground_m": round(emergence, 3)})
        report[station] = checks
    if any(item["terminal_top_below_ground_m"] >= 0 for station in report.values() for item in station):
        raise ValueError("One or more root tips protrude above a station's ground.")
    return report


def add_anatomy_metadata(guides, axes, roots, profile, stats):
    for axis in axes + roots:
        obj = guides.objects["Guide_" + axis.name]
        obj["order"] = axis.order
        obj["parent_axis"] = "Leader" if (axis.root or axis.order == 1) else axis.name.rsplit(".", 1)[0] if axis.order > 1 else ""
        obj["anatomical_age"] = "structural" if axis.order < 2 or axis.root else "young wood"
        obj["flexion"] = 0.0 if axis.root else min(1, axis.order * 0.21)
        obj["initial_tangent"] = list((axis.points[1] - axis.points[0]).normalized())
        for i, control in enumerate(obj.data.splines[0].points):
            control.radius = axis.guides[i][3]
    for name, data in (("Sycamore species profile.json", profile), ("Sycamore scene and axis audit.json", stats)):
        txt = bpy.data.texts.new(name)
        txt.write(json.dumps(data, indent=2, ensure_ascii=False))
        txt.use_fake_user = True


def production(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    stage = args.assets.resolve()
    textures, source_maps = stage / "Textures", stage / "SourceTextures"
    build_maps(textures, source_maps)
    shared = Path(__file__).resolve().parents[3] / "Assets/_Project/Environment/Trees/Textures"
    materials = load_materials(textures, shared)
    tree = collection(profile["id"])
    tree["species"] = profile["species"]
    tree["seed"] = profile["seed"]
    tree["units"] = profile["units"]
    lods = [collection(f"GAME_LOD{i}", tree) for i in range(3)]
    rig_group = collection("Wind rig", tree)
    harvest = collection("Seasonal organs", tree)
    attachments = collection("COLLISION and anchors", tree)
    habitats = collection("Microhabitats", tree)
    modules = collection("ACCESSORIES")
    guides = collection("SOURCE_GUIDES")
    sculpt = collection("HIGH_POLY")
    leaves_edit = collection("FOLIAGE_MODULES")

    primaries, roots, layers = grow(profile, "Flat")
    stub = dead_stub(primaries[0])
    create_guides(primaries + roots + [stub] + layers[2] + layers[3], guides)
    height = bpy.data.textures.new("Exfoliation height at 0.96 x 1.20 m", type="IMAGE")
    height.image = raw_image(source_maps / "T_Sycamore_Bark_Height.png", True)
    masks = raw_image(source_maps / "T_Sycamore_Bark_Layers.png", True)
    masks.use_fake_user = True
    wood, solid = build_wood(primaries, roots, layers, stub, lods, sculpt, materials, height)
    print("Constructing opposing petioles, four lamina forms and shared LOD silhouettes", flush=True)
    crowns, points, counts = canopy(layers, primaries, lods, materials, profile["seed"])
    leaf_bank(leaves_edit, points, materials["MapleLeaf"])
    seasonal = seasons(primaries, layers, harvest, materials, profile["seed"])
    micro = habitat(wood[0], stub, habitats, materials, profile["seed"])
    assets = ground_modules(modules, materials, profile["seed"])
    build_colliders(primaries, roots, attachments, materials)
    anchors(primaries, roots, stub, attachments)
    rig, pivots = build_rig(primaries, rig_group)
    rig.name = "MapleWindStructure"
    rig["weather"] = "Wind in m/s; R=height, G=flexion, B=phase, A=lamina. UV2=retention and upward exposure."
    for ob in [*wood, *crowns, *seasonal, micro[2]]:
        bind(ob, rig, pivots)
    stats = {
        "diameter_at_1_3_m": profile["diameter_at_1_3_m"],
        "branch_counts": {"primary": len(primaries) - 1, **{str(k): len(v) for k, v in layers.items()}},
        "laminae": len(points), "shoots_by_scaffold": counts,
        "root_stations": root_stations(profile, primaries, materials),
    }
    add_review(profile, primaries, roots, layers, attachments, materials, stats)
    organ_study(materials)
    add_anatomy_metadata(guides, primaries + [stub] + layers[2] + layers[3], roots, profile, stats)
    for group in [*lods[1:], guides, sculpt, leaves_edit, modules, attachments]:
        group.hide_render = True
        group.hide_viewport = True
    for obj in seasonal:
        obj.hide_render = obj.hide_viewport = obj.name != "Maple_SummerSamaras"
    bpy.ops.file.pack_all()
    save(args.output)
    export(profile, stage / "Models")
    (stage / "BotanicalAudit.json").write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    if args.renders:
        review(args)


def export(profile, directory):
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=False)
    group = bpy.data.collections[profile["id"]]
    modules = bpy.data.collections["ACCESSORIES"]
    unit = bpy.data.collections["Metric reference, hidden from final renders"]
    hidden = [(col, col.hide_viewport) for col in [*group.children_recursive, modules, unit]]
    season_states = [(obj, obj.hide_viewport) for obj in bpy.data.collections["Seasonal organs"].objects]
    audit = {}
    try:
        for owner, _ in hidden:
            owner.hide_viewport = False
        for obj, _ in season_states:
            obj.hide_viewport = False
        bpy.context.view_layer.update()

        def fbx(name, objects, types):
            bpy.ops.object.select_all(action="DESELECT")
            for obj in objects:
                obj.select_set(True)
            bpy.ops.export_scene.fbx(filepath=str(directory / f"{name}.fbx"), use_selection=True, object_types=types,
                                     axis_forward="-Z", axis_up="Y", global_scale=1, mesh_smooth_type="OFF",
                                     use_mesh_modifiers=True, use_tspace=False, bake_anim=False, add_leaf_bones=False,
                                     use_armature_deform_only=True, use_custom_props=True, use_triangles=True,
                                     path_mode="STRIP", colors_type="LINEAR")

        geometry = list(group.all_objects)
        for obj in geometry + list(modules.objects):
            if obj.type != "MESH":
                continue
            mesh = obj.data
            mesh.calc_loop_triangles()
            if not mesh.loop_triangles or not mesh.uv_layers:
                raise ValueError(f"Missing triangles or UVs in {obj.name}")
            audit[obj.name] = {"triangles": len(mesh.loop_triangles), "vertices": len(mesh.vertices),
                               "degenerates": sum(t.area < 1e-12 for t in mesh.loop_triangles),
                               "wind_groups": len(obj.vertex_groups), "uv": list(mesh.uv_layers.keys())}
        fbx(profile["id"], geometry, {"ARMATURE", "EMPTY", "MESH"})
        fbx("SYCAMORE_DRY_LEAF", [modules.objects["SYCAMORE_DRY_LEAF"]], {"MESH"})
        fbx("SYCAMORE_DRY_SAMARAS", [modules.objects["SYCAMORE_DRY_SAMARAS"]], {"MESH"})
        fbx("SYCAMORE_LITTER_PATCH", [modules.objects["Maple_LitterPatch"]], {"MESH"})
        fbx("SYCAMORE_UNIT_REFERENCE", list(unit.objects), {"MESH", "EMPTY"})
    finally:
        for obj, state in season_states:
            obj.hide_viewport = state
        for owner, state in hidden:
            owner.hide_viewport = state
    (directory / "MeshAudit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")


def review(args):
    hero = bpy.data.scenes["Sycamore Hero"]
    names = args.views or [*VIEWS, "12-leaf-front", "13-leaf-back", "14-samaras", "15-flowers", "16-in-situ-leaves", "17-buds",
                           "station-flat", "station-slope", "station-scree"]
    for scene in bpy.data.scenes:
        scene_views = [scene.objects[n] for n in names if n in scene.objects and scene.objects[n].type == "CAMERA"]
        if not scene_views:
            continue
        with bpy.context.temp_override(scene=scene, view_layer=scene.view_layers[0]):
            if args.neutral and scene is hero:
                neutral_lighting(scene)
            normalized = [cam for cam in scene_views if cam.name not in {"12-leaf-front", "13-leaf-back"}]
            if normalized:
                render_views(scene, normalized, args.renders, args.size, args.size, args.samples)
            for cam in scene_views:
                if cam.name not in {"12-leaf-front", "13-leaf-back"}:
                    continue
                sun = next(obj for obj in scene.objects if obj.type == "LIGHT" and obj.data.type == "SUN")
                sun.rotation_euler = Vector((-0.4, 0.35, -0.84 if cam.location.z > 0 else 0.71)).to_track_quat("-Z", "Y").to_euler()
                render_views(scene, [cam], args.renders, args.size, args.size, args.samples)
