"""Assemble the editable willow, validated FBX payloads and review scene."""

import json
import math

import bpy
import numpy as np
from mathutils import Vector

from oak_geometry import MeshData, copy_mesh
from oak_materials import raw_image
from oak_review import base_material, camera_at
from produce_oak import locator, save, unit_reference
from willow_canopy import make_canopy, morphology_library
from willow_growth import author_guides, bank_height, laterals, scaffolds, solid_wood, wood_tube
from willow_habitats import debris_objects, decorate_roots, seasonal_modules
from willow_materials import materials
from willow_review import make_bank, render, review_scene
from willow_wind import bind, make_rig


def group(name, parent=None):
    result = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(result)
    return result


def add_sculpt(source, texture_path, target):
    sculpt = copy_mesh(source, "WillowBarkSculpt_High", target, 1.0)
    refine = sculpt.modifiers.new("Subdivide for bark plate edges and fibres", "SUBSURF")
    refine.subdivision_type = "SIMPLE"
    refine.levels = refine.render_levels = 1
    texture = bpy.data.textures.new("Salix alba axial bark height", "IMAGE")
    texture.image = raw_image(texture_path, True)
    displacement = sculpt.modifiers.new("Relief on the axial UVs", "DISPLACE")
    displacement.texture = texture
    displacement.texture_coords = "UV"
    displacement.uv_layer = "SurfaceUV"
    displacement.mid_level = 0.54
    displacement.strength = 0.022


def make_lod_wood(solid, levels, groups, material):
    for lod, owner in enumerate(groups):
        wood = copy_mesh(solid, f"WillowWood_LOD{lod}", owner, (0.42, 0.12, 0.044)[lod])
        wood.data.name = wood.name
        thin = MeshData()
        for branch in [*levels[2], *levels[3]]:
            if lod == 2 and branch.order == 3 and branch.radii[0] < 0.0055:
                continue
            sides = (11 if branch.order == 2 else 6) if lod == 0 else (8 if lod == 1 else 5)
            step = (0.15, 0.26, 0.48)[lod]
            wood_tube(thin, branch, sides, step, material=0 if branch.radii[0] > 0.025 else 1, ridges=0.6)
        thin.object(f"WillowBranches_LOD{lod}", [material["WillowBark"], material["WillowTwig"]], owner)


def placement(primary, roots, markers):
    lookup = {item.name: item for item in [*primary, *roots]}
    for name, point in (
        ("RootCollar", (0, 0, 0)),
        ("Fork", (0.55, 0.19, 4.24)),
        ("PerchRiver", (3.85, -0.33, 7.85)),
        ("PerchLand", (-2.03, -0.90, 8.57)),
        ("WetRoot", (2.81, 0.56, -0.75)),
        ("ColonizableBark", (-0.27, 0.39, 0.86)),
        ("LeafInteraction", (4.55, -2.48, 3.9)),
        ("DebrisPocket", (2.69, -1.71, -0.80)),
        ("Fracture", (0.14, -0.43, 1.99)),
    ):
        locator("Anchor_" + name, point, markers)
    for root in roots:
        locator("RootTip_" + root.name, tuple(root.points[-1]), markers, 0.07)
    capsules = []
    for name, ranges in (
        ("Trunk", ((0.026, 0.092, 0.54), (0.085, 0.16, 0.46), (0.155, 0.234, 0.39), (0.23, 0.31, 0.31))),
        ("WaterRoot", ((0.045, 0.26, 0.229), (0.25, 0.48, 0.147), (0.47, 0.68, 0.094))),
        ("WaterFork", ((0.08, 0.56, 0.087),)),
        ("BankFlare", ((0.08, 0.36, 0.17), (0.34, 0.60, 0.109))),
        ("NearFoot", ((0.05, 0.38, 0.16),)),
        ("LandFoot", ((0.07, 0.40, 0.15),)),
        ("BackFoot", ((0.07, 0.44, 0.143),)),
        ("BankEdge", ((0.08, 0.45, 0.12),)),
    ):
        item = lookup[name]
        for begin, end, radius in ranges:
            index = len(capsules)
            a, b = tuple(item.at(begin)[0]), tuple(item.at(end)[0])
            locator(f"COL_{index:02d}_{round(radius * 1000):03d}_A", a, markers, 0.06)
            locator(f"COL_{index:02d}_{round(radius * 1000):03d}_B", b, markers, 0.06)
            capsules.append({"axis": name, "radius_m": radius, "start": a, "end": b})
    return capsules


def study_views(cameras, review, modules, accessories):
    focus = Vector((-67.0, -35.0, 1.29))
    for source in ("SalixAlba_ShootSupport", "SalixAlba_ShootBlades"):
        asset = modules.objects[source]
        copy = asset.copy()
        copy.name = source + "_Review"
        review.objects.link(copy)
        copy.location = focus
    for index, name in enumerate(("immature", "anthesis")):
        source = accessories.objects[f"SalixAlba_Catkin_{name}"]
        copy = source.copy()
        review.objects.link(copy)
        copy.location = focus + Vector((0.22 + index * 0.095, 0.22, 0.0))
    for name, relative_eye, aim, lens in (
        ("13-leaf-20cm", (0.04, 0.36, 0.20), (0.01, 0.38, -0.014), 47),
        ("14-abaxial-20cm", (0.035, 0.38, -0.21), (0.02, 0.38, -0.016), 47),
        ("15-shoot-50cm", (-0.07, 0.30, 0.51), (0.0, 0.29, 0.0), 31),
        ("16-male-catkins", (0.27, 0.23, 0.20), (0.27, 0.25, 0.0), 44),
    ):
        camera = camera_at(name, (focus + Vector(relative_eye), focus + Vector(aim), lens), review)
        camera.data.clip_end = 1.22
        cameras[name] = camera


def make_review_sections(root, profile):
    grade = base_material("WillowLaboratoryGround", (0.17, 0.14, 0.094), 0.9)
    for terrain in ("bank", "slope", "flat"):
        make_bank(terrain, root, grade, span=20.6, count=132 if terrain == "bank" else 82, station=True)
    surface = MeshData()
    surface.vertices = [(x, y, profile["water_height"])
                        for x, y in ((0.5, -13), (13.5, -13), (13.5, 13), (0.5, 13))]
    surface.face((0, 1, 2, 3), ((0, 0), (1, 0), (1, 1), (0, 1)))
    surface.object("WillowLaboratoryWater", [grade], root)


def hide(groups):
    for owner in groups:
        owner.hide_viewport = owner.hide_render = True


def produce(profile, args, overrides):
    stage = args.assets.resolve()
    main = group(profile["identifier"])
    game = group("GAME_LOD", main)
    lods = [group(f"LOD{index}", game) for index in range(3)]
    markers = group("COLLISION", main)
    root_module = group("ROOT_MODULES", main)
    season = group("SEASONAL_ORGANS", main)
    high = group("HIGH_POLY")
    guides = group("SOURCE_GUIDES")
    foliage = group("FOLIAGE_MODULES")
    accessories = group("ACCESSORIES")
    lab = group("EXCHANGE_SECTIONS")
    review = group("REVIEW")

    print("Building bark, fibre and atlas maps", flush=True)
    mats = materials(stage / "Textures", profile)
    primary, roots = scaffolds(profile, overrides)
    levels = laterals(profile, primary)
    author_guides(primary, roots, levels, guides)
    print(f"Fusing the main wood. Orders 2–4: {[len(level) for level in levels.values()]}", flush=True)
    solid = solid_wood(primary, roots, [mats["WillowBark"], mats["WillowFibre"]], high, profile["fracture"])
    print(f"Continuous wood: {len(solid.data.polygons):,} faces", flush=True)
    add_sculpt(solid, stage / "Textures" / "T_Willow_Bark_Height.png", high)
    make_lod_wood(solid, levels, lods, mats)
    print("Placing individual blades and matched shoot cards", flush=True)
    counts = make_canopy(levels[4], lods, mats, profile)
    morphology_library(foliage, mats, profile)
    decorate_roots(solid, roots, root_module, mats, profile)
    seasonal_modules(levels[4], season, accessories, mats)
    print("Assembling native wind joints and environment UVs", flush=True)
    rig, joints = make_rig(primary, group("WIND", main))
    for mesh in [*game.all_objects, *season.objects]:
        bind(mesh, rig, primary, joints)
    debris_objects(accessories, mats, profile)
    make_review_sections(lab, profile)
    capsules = placement(primary, roots, markers)
    unit_reference(markers, mats["WillowFibre"])

    metadata = dict(profile)
    metadata["canopy"] = counts
    metadata["capsules"] = capsules
    metadata["root_trials"] = [
        {"name": item.name, "end_m": list(item.points[-1]),
         "end_clearance_m": {mode: round(item.points[-1].z - bank_height(*item.points[-1].xy, mode), 5)
                             for mode in ("flat", "slope", "bank")}}
        for item in roots
    ]
    graph = [
        {"name": item.name, "parent": item.parent, "order": item.order,
         "age": "root" if item.root else ("mature" if item.order < 2 else "current" if item.order == 4 else "intermediate"),
         "start_tangent": list(item.at(0.0)[1]), "tip_tangent": list(item.at(1.0)[1]),
         "phase": item.phase, "flex_weight": (0 if item.root else (0.02, 0.24, 0.51, 0.73, 0.94)[item.order]),
         "knots_x_y_z_radius_m": [list(p) for p in item.guides]}
        for item in [*primary, *roots, *levels[2], *levels[3], *levels[4]]
    ]
    bpy.data.texts.new("Willow anatomic graph.json").write(json.dumps(graph, indent=2))
    bpy.data.texts.new("Willow production profile.json").write(json.dumps(metadata, indent=2))

    scene, cameras = review_scene(review, profile["water_height"])
    study_views(cameras, review, foliage, accessories)
    hide([*lods[1:], markers, season, high, guides, foliage, accessories, lab])
    for obj in bpy.context.selected_objects:
        obj.select_set(False)
    bpy.context.view_layer.objects.active = None
    scene.render.resolution_x, scene.render.resolution_y = args.width, args.height
    scene.render.resolution_percentage = 100
    bpy.ops.file.pack_all()
    save(args.output)
    export(profile, stage)
    if args.renders:
        render(scene, cameras, args)


def audit_mesh(obj):
    mesh = obj.data
    mesh.calc_loop_triangles()
    vertices = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    triangles = np.empty(len(mesh.loop_triangles) * 3, dtype=np.int32)
    mesh.vertices.foreach_get("co", vertices)
    mesh.loop_triangles.foreach_get("vertices", triangles)
    vertices = vertices.reshape(-1, 3)
    coordinates = vertices[triangles.reshape(-1, 3)]
    cross = np.cross(coordinates[:, 1] - coordinates[:, 0], coordinates[:, 2] - coordinates[:, 0])
    area = np.linalg.norm(cross, axis=1) * 0.5
    invalid = int(np.count_nonzero(area <= 1.0e-11))
    if invalid or not np.isfinite(vertices).all():
        raise ValueError(f"{obj.name} has {invalid} degenerate triangles or nonfinite coordinates")
    if not mesh.uv_layers.get("SurfaceUV"):
        raise ValueError(f"{obj.name} is missing SurfaceUV")
    return {
        "vertices": len(vertices), "triangles": len(area), "min_triangle_area_m2": float(area.min()),
        "bounds_m": [vertices.min(axis=0).tolist(), vertices.max(axis=0).tolist()],
        "materials": [value.name for value in mesh.materials],
        "wind": "Wind" in mesh.color_attributes.keys(),
    }


def export(profile, directory):
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    identifier = profile["identifier"]
    audit = {}
    for filename, source in ((identifier, identifier), ("WillowAccessorySet", "ACCESSORIES"),
                             ("WillowLaboratorySections", "EXCHANGE_SECTIONS")):
        parent = bpy.data.collections[source]
        objects = sorted(parent.all_objects, key=lambda obj: obj.name)
        path = directory / (filename + ".fbx")
        if path.exists():
            raise FileExistsError(path)
        audit[filename] = {item.name: audit_mesh(item) for item in objects if item.type == "MESH"}
        visibility = [(owner, owner.hide_viewport) for owner in [parent, *parent.children_recursive]]
        try:
            for owner, _ in visibility:
                owner.hide_viewport = False
            for obj in bpy.context.selected_objects:
                obj.select_set(False)
            for obj in objects:
                obj.select_set(True)
            bpy.ops.export_scene.fbx(
                filepath=str(path), use_selection=True, object_types={"MESH", "EMPTY", "ARMATURE"},
                apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS",
                axis_forward="-Z", axis_up="Y", global_scale=1.0, mesh_smooth_type="OFF",
                use_mesh_modifiers=True, use_tspace=False, bake_anim=False, use_custom_props=True,
                add_leaf_bones=False, use_armature_deform_only=True,
                use_triangles=True, path_mode="STRIP", colors_type="LINEAR",
            )
        finally:
            for obj in objects:
                obj.select_set(False)
            for owner, state in visibility:
                owner.hide_viewport = state
    metadata = json.loads(bpy.data.texts["Willow production profile.json"].as_string())
    for key in ("trunk", "limbs", "roots", "leaves"):
        metadata.pop(key)
    metadata["meshes"] = audit
    (directory / "WillowMeshAudit.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
