"""Black alder production, authoring collections, review scenes and deterministic FBX export."""

import json
import math
from pathlib import Path
import random
import shutil

import bmesh
import bpy
import numpy as np
from mathutils import Vector

from alder_canopy import Leaf, bake_canopy, basis, build_shoots, leaf_geometry, leaf_library, petiole_geometry, template
from alder_growth import build_guides, ground_height
from alder_habitat import accessories, ovoid, rooted_surfaces, seasonal_parts, strobile
from alder_materials import bark_maps, habitat_atlas, leaf_atlas, material_set
from alder_review import collection, render_review, review_scene, station_mesh
from alder_wood import AlderMesh, bind, bind_fused, build_rig, displace, fused_wood, structural_limits, tube
from oak_geometry import Axis, MeshData, UP, apply
from oak_materials import raw_image
from oak_review import base_material, camera_at, configure_scene
from produce_oak import locator, unit_reference


def source_curves(guides, owner):
    for name, record in guides.items():
        axis = record.axis
        if axis.order > 3:
            continue
        curve = bpy.data.curves.new(name, "CURVE")
        curve.dimensions = "3D"
        spline = curve.splines.new("BEZIER")
        spline.bezier_points.add(len(axis.guides) - 1)
        for point, (x, y, z, radius) in zip(spline.bezier_points, axis.guides):
            point.co = (x, y, z)
            point.radius = radius
            point.handle_left_type = point.handle_right_type = "AUTO"
        obj = bpy.data.objects.new("Guide_" + name, curve)
        owner.objects.link(obj)
        obj["parent_axis"] = record.parent
        obj["order"] = axis.order
        obj["apparent_age_years"] = record.age
        obj["attachment_arc_fraction"] = record.attachment
        obj["tangent"] = list(axis.at(0.0)[1])
        obj["flexibility"] = min(1.0, axis.order * 0.21) if not axis.root else 0.0
        obj["radius_units"] = "m"


def copy_surface(obj, name, owner):
    duplicate = obj.copy()
    duplicate.data = obj.data.copy()
    duplicate.name = duplicate.data.name = name
    owner.objects.link(duplicate)
    return duplicate


def wood_lods(guides, shoots, families, lods, materials, shell, limits, height, tile):
    support = {name for name, record in guides.items() if record.axis.order <= 3 or record.axis.root}
    for name in shoots:
        while name and name not in support:
            support.add(name)
            name = guides[name].parent
    fused, twigs = [], []
    for level, collection_ in enumerate(lods):
        wood = copy_surface(shell, f"Alder_Surface_LOD{level}", collection_)
        decimate = wood.modifiers.new("Game topology from fused high surface", "DECIMATE")
        decimate.ratio = (0.65, 0.21, 0.063)[level]
        apply(wood, decimate)
        if level == 0:
            apply(wood, displace(wood, height, 0.0065))
        print(f"  Wood surface LOD{level}: {len(wood.data.polygons):,} faces", flush=True)
        fused.append(wood)
        hardwood, young = AlderMesh(), AlderMesh()
        for name, record in guides.items():
            axis = record.axis
            if name not in support or (level == 2 and (axis.order > 3 or axis.order == 3 and record.attachment > 0.77)):
                continue
            if axis.root and level == 2:
                continue
            cutoff = limits.get(name, 0.0)
            if axis.root and cutoff and axis.lengths[-1] - cutoff < 0.32:
                continue
            start = max(0.0, cutoff - 0.30)
            distance = axis.lengths[-1] - start
            if distance < 0.022:
                continue
            is_thin = not axis.root and axis.order >= 3
            aim = young if is_thin else hardwood
            sides = (16, 10, 7)[level] if axis.order <= 1 else (9, 6, 4)[level] if axis.order <= 3 else (5, 4, 4)[level]
            step = (0.082, 0.17, 0.31)[level] if axis.order <= 3 else (0.103, 0.177, 0.25)[level]
            tile_scale = (0.23 if is_thin else tile)
            tube(aim, axis, families[name], sides, step, tile_scale, start=start)
        for suffix, builder, material in (("Branches", hardwood, "AlderBark"), ("Twigs", young, "AlderTwigs")):
            twigs.append((builder.object(f"Alder_{suffix}_LOD{level}", [materials[material]], collection_), builder.families))
    return fused, twigs


def environment_uv(obj, leaf=False):
    mesh = obj.data
    vertices = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    normals = np.empty_like(vertices)
    indices = np.empty(len(mesh.loops), dtype=np.int32)
    mesh.vertices.foreach_get("co", vertices)
    mesh.vertices.foreach_get("normal", normals)
    mesh.loops.foreach_get("vertex_index", indices)
    x, y, z = vertices.reshape(-1, 3).T
    up = normals.reshape(-1, 3)[:, 2]
    shade = 0.64 + 0.22 * np.sin(2.8 * x + 5.9 * y) ** 2
    wet = np.clip(0.19 + 0.67 * np.exp(-np.maximum(z, 0) / (1.08 if not leaf else 6.8)) * shade + 0.12 * np.maximum(0.0, up), 0, 1)
    snow = np.clip((up - 0.21) * (1.13 if leaf else 1.22), 0, 1) * (0.70 + 0.21 * np.sin(x - y + z * 0.3))
    uv = mesh.uv_layers.new(name="EnvironmentUV", do_init=False)
    uv.uv.foreach_set("vector", np.column_stack((wet[indices], snow[indices])).astype(np.float32).ravel())


def metadata(guides, export, collider_collection, material):
    unit_reference(export, material)
    anchors = {
        "Anchor_Fork": guides["ShoreFork"].axis.at(0.48)[0],
        "Anchor_Perch": guides["BankLow"].axis.at(0.73)[0],
        "Anchor_ContactBank": guides["Root_Creek"].axis.at(0.29)[0],
        "Anchor_Lichen": (0.24, -0.22, 1.42),
        "Anchor_Debris": (0.73, -0.46, 0.01),
        "Anchor_Foliage": guides["BankLow"].axis.at(0.78)[0],
    }
    for label, point in anchors.items():
        locator(label, point, export, size=0.09)
    stem = guides["Leader"].axis
    axes = []
    for i, (low, high, radius) in enumerate(((-0.17, 1.45, 0.32), (1.38, 3.45, 0.277), (3.36, 5.54, 0.224))):
        a = min(stem.points, key=lambda v: abs(v.z - low)).copy()
        b = min(stem.points, key=lambda v: abs(v.z - high)).copy()
        axes.append((f"Stem{i + 1}", a, b, radius))
    for name, radius, length in (("Creek", 0.101, 0.40), ("Downstream", 0.082, 0.39), ("Landward", 0.075, 0.41), ("Upstream", 0.067, 0.37)):
        axis = guides["Root_" + name].axis
        axes.append((name, axis.at(0.07)[0], axis.at(length)[0], radius))
    for name, a, b, radius in axes:
        locator(f"COL_{name}_Start", a, export, size=0.04)
        locator(f"COL_{name}_End", b, export, size=0.04)
        locator(f"COL_{name}_Radius", a + Vector((radius, 0, 0)), export, size=0.028)
        collider = MeshData()
        out = (b - a).normalized()
        ovoid(collider, a - out * radius, out, (b - a).length + 2 * radius, radius, 7, 12, 10)
        obj = collider.object(f"CollisionPreview_{name}", [material], collider_collection)
        obj.display_type = "WIRE"


def bark_macro_camera(solid, owner):
    from oak_habitats import wood_surface

    surface = wood_surface(solid)
    radial = Vector((0.82, -0.57, 0.0)).normalized()
    hit, normal, _, _ = surface.ray_cast(radial * 1.6 + UP * 1.91, -radial, 2.0)
    direction = (0.78 * radial + 0.22 * normal + UP * 0.04).normalized()
    cam = camera_at("11-bark-20cm", (hit + direction * 0.20, hit, 55), owner)
    cam.data.clip_start = 0.008
    return cam


def study_scene(tree_scene, guides, shoots, modules, materials, seed):
    scene = bpy.data.scenes.new("Black Alder Botanical Studies")
    bpy.context.window.scene = scene
    review = collection("REVIEW_BOTANY")
    configure_scene(review)
    rng = random.Random(seed ^ 0x762E)
    name, leaves = max(((name, leaves) for name, leaves in shoots.items() if guides[name].axis.points[0].z < 4.6 and guides[name].axis.lengths[-1] < 0.41),
                       key=lambda pair: (len(pair[1]), -guides[pair[0]].axis.points[0].z))
    original = guides[name].axis
    p, direction, _ = original.at(0.0)
    rotation = basis(direction, UP).inverted()

    def shift(point):
        return rotation @ (point - p)

    axis = Axis.make("Studied natural shoot", 4, [(*shift(Vector(coords[:3])), coords[3]) for coords in original.guides])
    blade, twig = AlderMesh(), AlderMesh()
    tube(twig, axis, 0, 12, 0.018, 0.22)
    for current in leaves:
        leaf = Leaf(current.variant, shift(current.base), shift(current.origin), rotation @ current.rotation, current.length)
        leaf_geometry(blade, axis, 0, leaf, template(leaf.variant, 0))
        petiole_geometry(twig, axis, 0, leaf.base, leaf.origin, 0.00117, 5)
    twig.object("Studied Alder Shoot", [materials["AlderTwigs"]], review)
    blade.object("Studied Alder Leaves", [materials["AlderLeaf"]], review)
    middle = axis.at(0.5)[0]
    floor = bpy.data.materials.new("Botanical support matte")
    floor.diffuse_color = (0.125, 0.150, 0.14, 1)
    study_station = station_mesh(review, "flat", floor, span=0.94, offset=(0, 0, -0.19))
    study_station.hide_render = True
    for index, name in enumerate(("Ripe", "Green", "MaleCatkin", "FemaleCatkin")):
        item = modules[name].copy()
        review.objects.link(item)
        item.location = (1.15 + (-0.053 + 0.039 * index), 0, 0)
        if index < 2:
            item.rotation_euler.y = 0.3 if index == 0 else -0.22
    base = middle + Vector((0.0, 0.038, 0.0))
    cameras = {}
    for name, eye, target, lens in (
        ("12-shoot-face", base + Vector((0.08, -0.13, 0.47)), base, 45),
        ("13-shoot-reverse", base + Vector((-0.077, 0.095, -0.43)), base, 43),
        ("14-reproductive-parts", (1.15, -0.22, 0.017), (1.15, 0, -0.015), 51),
    ):
        cameras[name] = camera_at(name, (eye, target, lens), review)
        cameras[name].data.clip_start = 0.006
    scene.camera = cameras["12-shoot-face"]
    bpy.context.window.scene = tree_scene
    return scene, cameras


def station_reviews(tree_scene, solid, guides, materials):
    scene = bpy.data.scenes.new("Root contact stations")
    bpy.context.window.scene = scene
    owner = collection("REVIEW_ROOT_STATIONS")
    configure_scene(owner)
    report = {}
    for i, station in enumerate(("flat", "slope", "bank")):
        x = i * 8
        station_mesh(owner, station, materials["Ground"], span=3.85, offset=(x, 0, 0))
        model = solid.copy()
        model.name = f"Roots_{station.title()}"
        owner.objects.link(model)
        model.location.x = x
        model.hide_viewport = model.hide_render = False
        camera_at(f"{15 + i:02}-contact-{station}", ((x + 1.69, -2.36, 0.98), (x + 0.46, -0.61, 0.14), 45), owner)
        audit = {}
        for name, record in guides.items():
            axis = record.axis
            if not axis.root:
                continue
            ring = [(p.z - ground_height(p.x, p.y, station), r * 0.85) for p, r in zip(axis.points, axis.radii)
                    if p.x * p.x + p.y * p.y > 0.43**2]
            audit[name] = {"end_surface_depth_m": round(-sum(ring[-1]), 4),
                           "maximum_bridge_clearance_m": round(max(0.0, max(z - radius for z, radius in ring)), 4),
                           "partially_emerged_samples": sum(-r < z < r for z, r in ring)}
        report[station] = audit
    bpy.context.window.scene = tree_scene
    return report


def audit_meshes(objects):
    result = {}
    for obj in objects:
        if obj.type != "MESH":
            continue
        mesh = obj.data
        mesh.calc_loop_triangles()
        triangles = len(mesh.loop_triangles)
        invalid = sum(t.area < 1e-13 for t in mesh.loop_triangles)
        if invalid or triangles == 0 or mesh.uv_layers.get("SurfaceUV") is None:
            raise ValueError(f"Invalid runtime mesh {obj.name}: {invalid} degenerate triangles out of {triangles}")
        box = np.asarray(obj.bound_box)
        result[obj.name] = {"triangles": triangles, "vertices": len(mesh.vertices), "degenerate": invalid,
                            "slots": [m.name for m in mesh.materials], "wind_joints": len(obj.vertex_groups),
                            "uv_layers": list(mesh.uv_layers.keys()), "bounds_m": [box.min(axis=0).tolist(), box.max(axis=0).tolist()]}
        if obj.name == "Alder_Surface_LOD0":
            topology = bmesh.new()
            topology.from_mesh(mesh)
            result[obj.name]["open_or_non_manifold_edges"] = sum(not edge.is_manifold for edge in topology.edges)
            result[obj.name]["signed_volume_m3"] = topology.calc_volume(signed=True)
            topology.free()
    return result


def write_fbx(path, roots):
    if path.exists():
        raise FileExistsError(path)
    objects = {obj for root in roots for obj in root.all_objects}
    groups = {root for root in roots}
    groups.update(group for root in roots for group in root.children_recursive)
    display = [(obj, obj.hide_viewport) for obj in objects]
    visibility = [(group, group.hide_viewport) for group in groups]
    for entity, _ in (*display, *visibility):
        entity.hide_viewport = False
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action="DESELECT")
    try:
        for obj in objects:
            obj.select_set(True)
        bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"MESH", "EMPTY", "ARMATURE"},
                                 axis_forward="-Z", axis_up="Y", global_scale=1.0, colors_type="LINEAR",
                                 use_mesh_modifiers=True, use_armature_deform_only=True, add_leaf_bones=False,
                                 use_triangles=True, bake_anim=False, path_mode="STRIP", use_custom_props=True)
    finally:
        bpy.ops.object.select_all(action="DESELECT")
        for entity, hidden in (*display, *visibility):
            entity.hide_viewport = hidden


def export_selected(profile, output):
    bpy.context.window.scene = bpy.data.scenes["Black Alder Hero 01"]
    lods = [bpy.data.collections[f"GAME_LOD{n}"] for n in range(3)]
    parts = bpy.data.collections["ACCESSORIES"]
    station = bpy.data.collections["LABORATORY_BANK"]
    export = bpy.data.collections["EXPORT"]
    runtime = [*lods, export]
    audit = audit_meshes({o for group in [*runtime, parts, station] for o in group.all_objects})
    for name, groups in ((profile["id"], runtime), ("ALNUS_GLUTINOSA_PARTS", [parts]), ("BlackAlderLaboratory_Bank", [station])):
        write_fbx(output / f"{name}.fbx", groups)
    (output / "MeshAudit.json").write_text(json.dumps({"asset": profile["id"], "meshes": dict(sorted(audit.items()))}, indent=2) + "\n", encoding="utf-8")


def render_selected(args):
    names = args.views or ("05-three-quarter", "06-under-crown", "07-roots-2m", "11-bark-20cm", "12-shoot-face", "13-shoot-reverse", "14-reproductive-parts")
    scene_by_index = ("Black Alder Hero 01", "Black Alder Botanical Studies", "Root contact stations")
    for s, (low, high) in zip(scene_by_index, ((1, 11), (12, 14), (15, 17))):
        requested = [name for name in names if low <= int(name[:2]) <= high]
        if not requested:
            continue
        scene = bpy.data.scenes[s]
        bpy.context.window.scene = scene
        render_review(scene, {o.name: o for o in scene.objects if o.type == "CAMERA"}, args.output,
                      requested, args.width, args.samples, args.neutral)


def production(profile, args, save):
    project = Path(__file__).resolve().parents[3]
    out = args.output
    textures = out / "Textures"
    source_maps = out / "SourceTextures"
    for path in (textures, source_maps):
        path.mkdir()
    shared = project / "Assets/_Project/Environment/Trees/Textures"
    if args.maps_from:
        for path in (textures, source_maps):
            shutil.copytree(args.maps_from / path.name, path, dirs_exist_ok=True)
        print("Using previously generated black alder material fields", flush=True)
    else:
        print("Computing bark and alder leaf material fields", flush=True)
        bark_maps(textures, source_maps)
        leaf_atlas(textures)
        habitat_atlas(textures)
    materials = material_set(textures, shared)

    guides = build_guides(profile)
    shoots = build_shoots(guides, profile["seed"])
    print(f"Growing {len(guides):,} axes and {len(shoots):,} sampled shoots / {sum(map(len, shoots.values())):,} leaves", flush=True)
    bpy.context.scene.name = "Black Alder Hero 01"
    tree_scene = bpy.context.scene
    guides_group = collection("SOURCE_GUIDES")
    high = collection("HIGH_POLY")
    lods = [collection(f"GAME_LOD{n}") for n in range(3)]
    templates, points = collection("FOLIAGE_MODULES"), collection("FOLIAGE_INSTANCES")
    roots, parts, collisions = collection("ROOT_MODULES"), collection("ACCESSORIES"), collection("COLLISION")
    export, review, bank = collection("EXPORT"), collection("REVIEW"), collection("LABORATORY_BANK")
    source_curves(guides, guides_group)
    source_curves({name: guide for name, guide in guides.items() if guide.axis.root}, roots)
    rig, families, bone_names, bones = build_rig(guides, export)
    limits = structural_limits(guides)
    shell = fused_wood(guides, limits, families, materials["AlderBark"], high, profile["bark_tile_meters"])
    print(f"Fused collet and thick forks: {len(shell.data.polygons):,} faces", flush=True)
    height = bpy.data.textures.new("Nominal 1.05 m alder bark height", type="IMAGE")
    height.image = raw_image(source_maps / "T_BlackAlder_Bark_Height.png", True)
    sculpt = copy_surface(shell, "Alder_Sculpt_High", high)
    subdiv = sculpt.modifiers.new("Work mesh for bark plates", "SUBSURF")
    subdiv.subdivision_type = "SIMPLE"
    subdiv.levels, subdiv.render_levels = 1, 2
    displace(sculpt, height, 0.020)
    print("Retopologizing wood and building the three leaf representations", flush=True)
    fused, details = wood_lods(guides, shoots, families, lods, materials, shell, limits, height, profile["bark_tile_meters"])
    canopy = bake_canopy(guides, shoots, families, lods, materials)
    moss = rooted_surfaces(fused[0], materials["AlderSmall"], lods[0], profile["seed"])
    organs = seasonal_parts(guides, shoots, families, lods, materials, profile["seed"])
    print("Binding wind joints, authoring modules and preparing the inspection cameras", flush=True)
    for obj, indices in (*details, *canopy, *organs):
        bind(obj, rig, indices, bone_names, bones)
        environment_uv(obj, leaf="Foliage" in obj.name)
    for obj in fused:
        bind_fused(obj, rig, bone_names, bones)
        environment_uv(obj)
    environment_uv(moss)
    leaf_library(guides, shoots, materials, templates, points)
    modules, _, _ = accessories(parts, materials, profile["seed"])
    metadata(guides, export, collisions, base_material("Scale reference", (0.27, 0.35, 0.38)))
    scene, cameras = review_scene(review, natural=True)
    station_mesh(bank, "bank", materials["Ground"], span=16.25)
    bark_macro_camera(fused[0], review)
    study_scene(scene, guides, shoots, {o.name.rsplit("_", 1)[1]: o for o in modules}, materials, profile["seed"])
    station_audit = station_reviews(scene, fused[0], guides, materials)
    text = bpy.data.texts.new("Black alder editable profile.json")
    text.write(json.dumps(profile, indent=2))
    graph_path = out / "Anatomical graph.json"
    with graph_path.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write("{\n")
        for index, (name, guide) in enumerate(guides.items()):
            if index:
                stream.write(",\n")
            record = {"parent": guide.parent, "order": guide.axis.order, "age_years": guide.age,
                      "attach_arc": guide.attachment, "phase": guide.axis.phase, "points_xyz_radius_m": guide.axis.guides}
            stream.write(f"  {json.dumps(name)}: {json.dumps(record, separators=(',', ':'))}")
        stream.write("\n}\n")
    graph = bpy.data.texts.load(str(graph_path), internal=True)
    graph.use_fake_user = True
    graph_path.unlink()
    for group in (guides_group, high, *lods[1:], templates, points, roots, parts, export, collisions):
        group.hide_viewport = group.hide_render = True
    for obj in (*fused, *(o for o, _ in details), *(o for o, _ in canopy), *(o for o, _ in organs), moss):
        obj.data.uv_layers.active_index = 0
    scene.render.resolution_x, scene.render.resolution_y = 1200, 1338
    scene.camera = cameras["05-three-quarter"]
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"
                area.spaces.active.shading.color_type = "MATERIAL"
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.file.pack_all()
    print("Saving the packed Blender source", flush=True)
    save(out / f"{profile['id']}.blend")
    export_selected(profile, out)
    (out / "RootContact.json").write_text(json.dumps(station_audit, indent=2) + "\n", encoding="utf-8")
    if args.views:
        render_selected(args)
