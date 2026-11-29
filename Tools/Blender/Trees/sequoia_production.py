"""Authoring scene, native wind hierarchy, LODs and import-ready FBX for the giant sequoia."""

import json
import math
import random
import bpy
import numpy as np
from mathutils import Vector

from beech_growth import BeechMesh
from oak_geometry import Axis, UP, copy_mesh, create_guides, frame
from produce_oak import collection, locator, save
from sequoia_foliage import VARIANTS, add_vertex, awl_source, bake_sprays, canopy, node_preview, plume
from sequoia_geometry import bark_lamellae, clamp, environment_uv, fused_wood, ground_height, grow, root_axes, sweep, wind
from sequoia_organs import arbor_cones, floor_habitats, portable_assets, wood_endcaps
from sequoia_review import DEFAULT_STATION_VIEWS, VIEWS, ground, human, light, render, setup
from sequoia_surfaces import build_maps, materials, organ_maps, shared_lab_textures
from oak_review import base_material


def set_visibility(owner, hidden):
    owner.hide_viewport = hidden
    owner.hide_render = hidden


def rig_for(stem, boughs, owner):
    data = bpy.data.armatures.new("SequoiaWind")
    rig = bpy.data.objects.new(data.name, data)
    owner.objects.link(rig)
    rig.show_in_front = True
    rig.display_type = "WIRE"
    bpy.ops.object.select_all(action="DESELECT")
    rig.select_set(True)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")

    def bone(name, head, tail, parent=None):
        axis = data.edit_bones.new(name)
        axis.head = head
        axis.tail = tail
        axis.parent = parent
        return axis

    origin = Vector((0.0, 0.0, 0.0))
    fixed = bone("Wind_Anchored", origin, UP * 3.0)
    center = min(stem.points, key=lambda x: abs(x.z - 18.0))
    trunk = bone("Wind_Stem", center, center + UP * 5, fixed)
    pivots = {0: (trunk.name, fixed.name, center, None, None, None, 0.0)}
    for index, axis in enumerate(boughs, 1):
        head, direction, _ = axis.at(0.0)
        primary = bone("Wind_Bough_" + axis.name, head, head + direction * 0.60, trunk)
        head_fine, dir_fine, _ = axis.at(0.66)
        fine = bone("Wind_Spray_" + axis.name, head_fine, head_fine + dir_fine * 0.26, primary)
        tip, dir_tip, _ = axis.at(0.79)
        leaf = bone("Wind_Leaf_" + axis.name, tip, tip + dir_tip * 0.17, fine)
        pivots[index] = (primary.name, trunk.name, head, fine.name, leaf.name, head_fine, axis.lengths[-1])
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    return rig, pivots


def bind(obj, rig, pivots):
    mesh = obj.data
    count = len(mesh.vertices)
    sections = np.empty(count, dtype=np.int32)
    points = np.empty(count * 3, dtype=np.float32)
    colors = np.empty(count * 4, dtype=np.float32)
    mesh.attributes["BranchIndex"].data.foreach_get("value", sections)
    mesh.vertices.foreach_get("co", points)
    mesh.color_attributes["Wind"].data.foreach_get("color", colors)
    points = points.reshape(-1, 3)
    colors = colors.reshape(-1, 4)

    def write(name, indices, weights):
        if not np.any(weights):
            return
        joint = obj.vertex_groups.get(name) or obj.vertex_groups.new(name=name)
        for weight in np.unique(weights):
            if weight:
                joint.add(indices[weights == weight].tolist(), int(weight) / 48, "REPLACE")

    roots = np.flatnonzero(sections < 0)
    write("Wind_Anchored", roots, np.full(len(roots), 48))
    for identifier, (axis, parent, base, fine, leaf, fine_base, extent) in pivots.items():
        indices = np.flatnonzero(sections == identifier)
        if not len(indices):
            continue
        if fine is None:
            bend = np.clip((points[indices, 2] - base.z + 2.5) / 6, 0, 1)
            bend = np.rint(48 * bend * bend * (3 - 2 * bend)).astype(np.int32)
            write(parent, indices, 48 - bend)
            write(axis, indices, bend)
            continue
        distance = np.linalg.norm(points[indices] - np.asarray(base), axis=1)
        bend = np.clip((distance - 0.48) / max(0.43, extent * 0.26), 0, 1)
        bend = np.rint(bend * bend * (3 - 2 * bend) * 48).astype(np.int32)
        beyond = (np.asarray(fine_base) - np.asarray(base))
        offset = np.linalg.norm(beyond)
        axis_projection = np.sum((points[indices] - np.asarray(base)) * (beyond / max(offset, 0.001)), axis=1)
        distal = np.clip((axis_projection - offset + extent * 0.12) / max(0.16, extent * 0.36), 0, 1)
        flexible = np.clip((colors[indices, 1] - 0.22) * 2.26, 0, 0.91)
        reach = np.rint(bend * distal * flexible).astype(np.int32)
        flutter = np.rint(reach * colors[indices, 3] * 0.50).astype(np.int32)
        write(parent, indices, 48 - bend)
        write(axis, indices, bend - reach)
        write(fine, indices, reach - flutter)
        write(leaf, indices, flutter)
    environment_uv(mesh)
    obj.parent = rig
    modifier = obj.modifiers.new("Inherited stem, bough, spray and leaf flexion", "ARMATURE")
    modifier.object = rig
    modifier.use_vertex_groups = True


def guides_for(stem, boughs, layers, roots, parents, owner):
    nodes = [stem, *boughs, *roots, *layers[2]]
    create_guides(nodes, owner)
    for axis in nodes:
        curve = owner.objects.get("Guide_" + axis.name)
        curve["parent_axis"] = parents.get(axis.name, stem.name if axis.root else "")
        curve["order"] = axis.order
        curve["tangent_base"] = list(axis.at(0)[1])
        curve["age_class"] = "old deadwood" if axis.dead else "mature" if axis.order <= 1 else "young"
        curve["flex_weight"] = 0.0 if axis.root else clamp(axis.order / 5.0, 0.03, 0.95)


def runtime_wood(profile, families, layers, frames, lods, rig, pivots, bark):
    triangle_targets = (152000, 48200, 14800)
    frames.data.calc_loop_triangles()
    high_count = len(frames.data.loop_triangles)
    for index, (owner, target) in enumerate(zip(lods, triangle_targets)):
        source = copy_mesh(frames, f"Sequoia_LOD{index}_FusedWood", owner, min(1, target / high_count))
        bind(source, rig, pivots)
        branches = [BeechMesh() for _ in range(4 if index == 0 else 2 if index == 1 else 1)]
        for order, axes in layers.items():
            for step, limb in enumerate(axes):
                if index == 2 and (order >= 4 or order == 3 and step % 3 != 0):
                    continue
                if index == 1 and order == 4 and step % 5 != 0:
                    continue
                family = families[limb.name.split(".", 1)[0]]
                data = branches[family % len(branches)]
                if order == 4:
                    twig_support(data, limb, family)
                else:
                    sides = (10, 8, 6)[index] if order == 2 else (5, 4, 4)[index]
                    spacing = (0.35, 0.48, 0.77)[index]
                    sweep(data, limb, family, profile["bark_tile_m"], sides, spacing, detail=0)
        for sector, material in enumerate(branches):
            skin = material.object(f"Sequoia_LOD{index}_Branches_{sector}", [bark], owner)
            bind(skin, rig, pivots)


def twig_support(data, axis, family):
    """Two triangular rings support a projected shoot without buried cap faces."""
    start = len(data.vertices)
    side, up = frame(axis.at(0.4)[1])
    for f in (0.0, 0.56):
        point, _, radius = axis.at(f)
        for index in range(3):
            a = index * math.tau / 3
            sample = point + (side * math.cos(a) + up * math.sin(a)) * radius
            add_vertex(data, sample, family, wind(sample, axis))
    tip = add_vertex(data, axis.points[-1], family, wind(axis.points[-1], axis))
    length = axis.lengths[-1]
    for side in range(3):
        following = (side + 1) % 3
        a, b = side / 3, (side + 1) / 3
        data.face((start+side,start+following,start+3+following,start+3+side), ((a,0),(b,0),(b,length*0.56),(a,length*0.56)))
        data.face((start+3+side,start+3+following,tip), ((a,length*0.56),(b,length*0.56),((a+b)*0.5,length)))


def next_family(name, boughs):
    root = name.split(".", 1)[0]
    return next(index for index, limb in enumerate(boughs, 1) if limb.name == root)


def snow_cover(boughs, lods, material, rig, pivots):
    for level, owner in enumerate(lods):
        data = BeechMesh()
        for index, axis in enumerate(boughs, 1):
            if axis.dead or axis.points[0].z < 33.0 or (index % 4 == 2):
                continue
            for patch in range(2 if level < 2 else 1):
                first = len(data.vertices)
                along = 0.24 + patch * 0.34 + 0.096 * math.sin(index)
                end = along + 0.22 + 0.070 * math.sin(index * 0.51 + patch)
                rows = (14, 9, 5)[level]
                columns = (10, 7, 5)[level]
                for i in range(rows):
                    f = i / (rows - 1)
                    p, tangent, r = axis.at(along + (end - along) * f)
                    up = (UP - tangent * tangent.dot(UP)).normalized()
                    side = tangent.cross(up)
                    waviness = math.sin(f * math.pi) ** 0.56
                    for j in range(columns):
                        u = j / (columns - 1)
                        angle = (2 * u - 1) * (0.13 + 1.00 * waviness)
                        radial = up * math.cos(angle) + side * math.sin(angle)
                        width = (r * 1.023 + 0.006 + waviness * math.cos(angle) ** 2 *
                                 (0.088 + 0.036 * math.sin(14.4 * f + index + 0.4 * j)))
                        q = p + width * radial
                        add_vertex(data, q, index, wind(q, axis))
                for i in range(rows - 1):
                    for j in range(columns - 1):
                        a = first + i * columns + j
                        u, v = j / (columns - 1), i / (rows - 1)
                        r = 1 / (columns - 1)
                        s = 1 / (rows - 1)
                        data.face((a, a + 1, a + columns + 1, a + columns), ((u,v),(u+r,v),(u+r,v+s),(u,v+s)))
        mesh = data.object(f"Sequoia_LOD{level}_Snow", [material], owner)
        bind(mesh, rig, pivots)
        mesh.hide_render = True


def collisions_targets(boughs, roots, owner, bark, rig, pivots):
    main = Axis.make("WalkableStem", 0, [(0,0,-0.76,3.15), (0,0,0.22,2.93), (0,0,1.3,2.38),
                     (-0.075,-0.03,4.65,2.04), (0.03,-0.16,10.50,1.84), (0.14,-0.32,20.50,1.58)])
    data = BeechMesh()
    sweep(data, main, -1, (1.1, 2.4), 16, 2.6, detail=0)
    data.object("COL_SequoiaStem", [bark], owner).hide_render = True
    for axis in roots:
        if axis.name.endswith(("Fork", "Split")):
            continue
        data = BeechMesh()
        # Approximate collisions inside the bark envelope, retaining the emerging shoulder.
        guides = [(x, y, z - 0.065, r * 0.79) for x, y, z, r in axis.guides]
        part = Axis.make(axis.name, 1, guides, root=True)
        sweep(data, part, -1, (1.1, 2.4), 10, 0.76, detail=0)
        data.object("COL_" + axis.name, [bark], owner).hide_render = True
    for name, position in (
        ("Anchor_Root_SouthFan", (1.21,-3.66,0.20)), ("Anchor_Habitat_Debris", (1.1,-6.3,0.06)),
        ("Anchor_Habitat_Moist", (-3.5,-2.2,0.2)), ("Axis_Front", (0,-1,0)), ("Axis_Right", (1,0,0)),
    ):
        locator(name, position, owner)
    for branch in ("NorthWestShoulder", "NorthCurtain", "EasternElbow"):
        family = next_family(branch, boughs)
        point, _, radius = boughs[family-1].at(0.57)
        anchor = locator("Anchor_Perch_" + branch, point + UP * radius, owner)
        bpy.context.view_layer.update()
        rest = anchor.matrix_world.copy()
        anchor.parent = rig
        anchor.parent_type = "BONE"
        anchor.parent_bone = pivots[family][0]
        anchor.matrix_world = rest
    unit = locator("UnitReference_1m", (0,0,1), owner)
    unit["height_m"] = 1.0
    scale_mesh = BeechMesh()
    scale_mesh.vertices.extend((x, y, z) for z in (0, 1) for x, y in ((0,0),(1,0),(1,1),(0,1)))
    for face in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
        scale_mesh.face(face, ((0,0),(1,0),(1,1),(0,1)))
    scale_mesh.object("ScaleGauge_1m_ReviewOnly", [bark], owner, smooth=False).hide_render = True


def contact_stations(profile, owner, bark, soil):
    # Each station is visible only for its corresponding review camera.
    report = {}
    for index, name in enumerate(profile["root_stations"]):
        group = collection("Station_" + name, owner)
        center = (index * 23 - 23, 28)
        elevation = 11
        stem = Axis.make("RootStation", 0, profile["trunk"][:7] + [[-0.04,-0.06,6.3,2.10]])
        roots = root_axes(profile, name)
        single = dict(profile, collar_voxel_m=0.058)
        fused, raw = fused_wood(single, stem, [], roots, group, bark)
        fused.name = "StationWood_" + name
        fused.location = (center[0], center[1], elevation)
        bpy.data.objects.remove(raw, do_unlink=True)
        terrain = ground(group, soil, name, "Terrain_" + name, center, 9.5)
        terrain.location.z = elevation
        rows = []
        from mathutils.bvhtree import BVHTree
        mesh = fused.data
        mesh.calc_loop_triangles()
        tree = BVHTree.FromPolygons([v.co for v in mesh.vertices], [tuple(t.vertices) for t in mesh.loop_triangles],
                                   all_triangles=True)
        for axis in roots:
            x, y, z, r = axis.guides[-1]
            clearance = z + r - ground_height(x, y, name)
            sampled = []
            for point in axis.guides[1:-1]:
                sx, sy = point[:2]
                p, _, _, _ = tree.ray_cast(Vector((sx, sy, 3)), -UP, 5)
                if p is not None:
                    sampled.append(p.z - ground_height(sx, sy, name))
            rows.append({"axis": axis.name, "tip_clearance_upper_m": round(clearance, 4),
                         "highest_visible_m": round(max(sampled, default=0.0), 4)})
        report[name] = rows
        group.hide_render = True
    return report


def arrange_studies(portable, variants, review):
    detail = collection("Macro studies", review)
    twig = variants[0].copy()
    twig.data = variants[0].data
    detail.objects.link(twig)
    twig.name = "Review_LeafAttachment"
    twig.location = (10, 17.61, 2.36)
    twig.rotation_euler = (math.radians(11), math.radians(-3), math.radians(12))
    for index, label in enumerate(("ConeOpen", "ConeMature", "ConeGreen", "WingedSeed")):
        replica = portable[label].copy()
        replica.data = portable[label].data
        detail.objects.link(replica)
        replica.name = "Review_" + label
        replica.location = ((index - 1) * 0.061, 18.3 + 0.019 * math.sin(index * 2.32), 2.305)
        replica.rotation_euler = (math.radians(82 if index < 3 else 0), math.radians(24 * index), math.radians(16 * index))
    fill = bpy.data.lights.new("MacroFill", "AREA")
    fill.energy = 15
    fill.shape = "DISK"
    fill.size = 0.54
    lamp = bpy.data.objects.new(fill.name, fill)
    detail.objects.link(lamp)
    # One fill accompanies each documented camera. Main direct light still provides the reference.
    lamp.location = (0.0, 17.74, 2.83)
    lamp.rotation_euler = (Vector((0, 18.27, 2.33)) - lamp.location).to_track_quat("-Z", "Y").to_euler()


def export_fbx(path, owner, with_audit):
    if path.exists():
        raise FileExistsError(path)
    bpy.ops.object.select_all(action="DESELECT")
    prior = [(group, group.hide_viewport) for group in [owner, *owner.children_recursive]]
    stats = {}
    try:
        for group, _ in prior:
            group.hide_viewport = False
        bpy.context.view_layer.update()
        for node in owner.all_objects:
            if node.type not in {"MESH", "EMPTY", "ARMATURE"}:
                continue
            node.hide_set(False)
            node.select_set(True)
            if not with_audit or node.type != "MESH":
                continue
            mesh = node.data
            mesh.calc_loop_triangles()
            degenerate = sum(tri.area < 1e-12 for tri in mesh.loop_triangles)
            stats[node.name] = {"triangles": len(mesh.loop_triangles), "vertices": len(mesh.vertices),
                                "faces_below_1e-12_m2": degenerate, "skin_joints": len(node.vertex_groups),
                                "uv": list(mesh.uv_layers.keys())}
        bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"MESH", "EMPTY", "ARMATURE"},
                                 axis_forward="-Z", axis_up="Y", global_scale=1, mesh_smooth_type="OFF",
                                 use_mesh_modifiers=True, use_tspace=False, bake_anim=False, add_leaf_bones=False,
                                 use_armature_deform_only=True, use_custom_props=True, use_triangles=True,
                                 path_mode="STRIP", colors_type="LINEAR")
    finally:
        for group, hidden in prior:
            group.hide_viewport = hidden
    return stats


def export(profile, path):
    path.mkdir(parents=True, exist_ok=True)
    identifier = profile["id"]
    meshes = export_fbx(path / (identifier + ".fbx"), bpy.data.collections["EXPORT"], True)
    export_fbx(path / "SEQUOIADENDRON_GIGANTEUM_PARTS.fbx", bpy.data.collections["ACCESSORIES"], False)
    (path / "MeshAudit.json").write_text(json.dumps({"asset": identifier, "version": profile["generator_version"],
                                      "blender": bpy.app.version_string, "meshes": meshes}, indent=2) + "\n", encoding="utf-8")


def review(path, names, samples, scale, neutral, cpu=False):
    scene = bpy.context.scene
    cameras = {name: scene.objects[name] for name in VIEWS}
    light(scene, not neutral)
    for name in names:
        for station, camera in DEFAULT_STATION_VIEWS.items():
            scene.collection.children["REVIEW"].children["ROOT_MODULES"].children["Station_" + station].hide_render = camera != name
        study = bpy.data.collections["Macro studies"]
        study.hide_render = not name.startswith(("12-", "13-", "14-"))
        if name.startswith(("12-", "13-")):
            lamp = scene.objects["MacroFill"]
            lamp.location = (10.1,17.29,2.82)
            lamp.rotation_euler = (Vector((10,18.0,2.36)) - lamp.location).to_track_quat("-Z", "Y").to_euler()
        elif name.startswith("14-"):
            lamp = scene.objects["MacroFill"]
            lamp.location = (0.0,17.74,2.83)
            lamp.rotation_euler = (Vector((0,18.27,2.33)) - lamp.location).to_track_quat("-Z", "Y").to_euler()
        render(scene, cameras, path, [name], samples, scale, "-neutral" if neutral else "", cpu)


def produce(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    root = collection("EXPORT")
    lods = [collection(f"GAME_LOD{level}", root) for level in range(3)]
    colliders = collection("COLLISION", root)
    habitats = collection("Optional floor habitats", root)
    studies = collection("REVIEW")
    high = collection("HIGH_POLY")
    guide = collection("SOURCE_GUIDES")
    stations = collection("ROOT_MODULES", studies)
    variant_collection = collection("FOLIAGE_MODULES")
    accessories = collection("ACCESSORIES")
    textures = args.output / "Textures"
    source_maps = args.output / "SourceMaps"
    print("Building tileable surfaces", flush=True)
    map_names = ["Bark_BaseColor", "Bark_Normal", "Bark_Mask", "Bark_Coat", "Bark_Detail", "Wood_BaseColor",
                 "Wood_Normal", "Wood_Mask", "Awl_BaseColor", "Awl_Normal", "Awl_Mask", "Awl_Thickness",
                 "Cone_BaseColor", "Cone_Normal", "Cone_Mask"]
    maps_exist = (source_maps / "T_Sequoia_Bark_Height.png").is_file() and all((textures / f"T_Sequoia_{name}.png").is_file() for name in map_names)
    if not args.resume_transfer or not maps_exist:
        build_maps(textures, source_maps, profile, args.bark_reference.resolve())
        organ_maps(textures, profile["seed"])
    models = [plume(i, profile["seed"]) for i in range(4)]
    bake_sprays(models, args.output / "SprayTransfer", textures, args.resume_transfer, args.cpu)
    mats = materials(textures, shared_lab_textures())
    snow = base_material("Sequoia_Snow", (0.76, 0.79, 0.79), 0.72)
    variants = [awl_source(model, variant_collection, name, mats["Awl"], mats["Bark"]) for model, name in zip(models, VARIANTS)]
    parts = portable_assets(accessories, mats, profile["seed"])
    for variant in variants:
        module = variant.copy()
        module.name = "Sequoia_" + variant.name
        accessories.objects.link(module)
    print("Growing species axes and welding the structural surface", flush=True)
    stem, boughs, layers, parents, families = grow(profile)
    roots = root_axes(profile)
    guides_for(stem, boughs, layers, roots, parents, guide)
    primary, raw = fused_wood(profile, stem, boughs, roots, high, mats["Bark"])
    print(f"Fused mesh: {len(primary.data.vertices)} vertex points", flush=True)
    rig, pivots = rig_for(stem, boughs, root)
    runtime_wood(profile, families, layers, primary, lods, rig, pivots, mats["Bark"])
    fibrous = bark_lamellae(primary, lods[0], mats["Bark"], profile["seed"])
    bind(fibrous, rig, pivots)
    points = canopy(layers, families, lods, mats, profile["seed"])
    for owner in lods:
        for obj in owner.objects:
            if "_Spray_" in obj.name:
                bind(obj, rig, pivots)
    for fracture in wood_endcaps(boughs, lods[0], mats, profile["seed"]):
        bind(fracture, rig, pivots)
    cones = arbor_cones(layers, families, high, mats["Cone"], profile["seed"])
    reduced = copy_mesh(cones, "Sequoia_LOD0_Cones", lods[0], 0.17)
    bind(reduced, rig, pivots)
    snow_cover(boughs, lods, snow, rig, pivots)
    node_preview(points, variants, variant_collection, high)
    print("Placing optional habitats and testing terrain contacts", flush=True)
    floor_habitats(primary, habitats, mats, profile["seed"])
    collisions_targets(boughs, roots, colliders, mats["Bark"], rig, pivots)
    arrange_studies(parts, variants, studies)
    station_stats = contact_stations(profile, stations, mats["Bark"], mats["Ground"])
    (args.output / "RootStations.json").write_text(json.dumps(station_stats, indent=2) + "\n", encoding="utf-8")
    ground(studies, mats["Ground"], reach=285)
    human(studies)
    scene, cameras = setup(studies)
    scene["taxon"] = profile["taxon"]
    scene["seed"] = profile["seed"]
    scene["units"] = profile["units"]
    scene["generator_version"] = profile["generator_version"]
    scene.camera = cameras["07-panorama"]
    for owner in (high, guide, variant_collection, accessories, lods[1], lods[2], colliders):
        set_visibility(owner, True)
    bpy.data.collections["Macro studies"].hide_render = True
    bpy.context.view_layer.objects.active = None
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.file.pack_all()
    save(args.output / (profile["id"] + ".blend"))
    print("Saved native scene. Exporting the three skinned levels and botanical kit", flush=True)
    export(profile, args.output / "FBX")
    if args.views is not None:
        review(args.output / "renders", args.views, args.samples, args.scale, args.neutral, args.cpu)
