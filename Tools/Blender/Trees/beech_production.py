"""Assemble the editable beech, its runtime meshes and repeatable review scenes."""

import json

import bpy
from mathutils import Vector

from beech_canopy import leaf_library, make_canopy, shoot_library
from beech_growth import BeechMesh, bind, branch_number, build_rig, fuse, grow, root_station, sweep
from beech_habitats import anchor_points, cavity_module, natural_details, seasonal_library
from beech_materials import build_maps, load_materials
from oak_geometry import Axis, UP, apply, copy_mesh, create_guides, ground_mesh
from oak_materials import raw_image
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, locator, save


def relief(obj, texture, amplitude):
    modifier = obj.modifiers.new("Fine bark topography in local meters", "DISPLACE")
    modifier.texture = texture
    modifier.texture_coords = "UV"
    modifier.uv_layer = "SurfaceUV"
    modifier.strength = amplitude
    modifier.mid_level = 0.52
    return modifier


def thin_tip(axis):
    start = next((i for i, radius in enumerate(axis.radii) if radius < 0.076), len(axis.radii))
    if start == len(axis.radii):
        return None
    offset = max(0, start - 3)
    # Keep the original distances for the same axial texture period across the overlap.
    return Axis(axis.name, axis.order, axis.guides, axis.points[offset:], axis.radii[offset:], axis.lengths[offset:],
                axis.base, axis.phase, axis.root)


def runtime_wood(merged, support, layers, groups, indices, bark, texture):
    fused_names = {axis.name for axis in support}
    tips = [tail for axis in support if not axis.root and (tail := thin_tip(axis))]
    additional = tips + [axis for layer in layers.values() for axis in layer if axis.name not in fused_names]
    result = []
    for index, ratio in enumerate((0.24, 0.105, 0.050, 0.024)):
        group = groups[index]
        wood = copy_mesh(merged, f"Beech_LOD{index}_FusedWood", group, ratio)
        if index == 0:
            apply(wood, relief(wood, texture, 0.0048))
        result.append(wood)
        pieces = [BeechMesh()]
        for axis in additional:
            if axis.order > (5, 4, 3, 3)[index] or axis.radii[0] < (0.0015, 0.0044, 0.0090, 0.023)[index]:
                continue
            if axis.order == 5 and (axis.radii[0] < 0.0026 and axis.points[0].z > 8.6):
                continue
            if len(pieces[-1].vertices) > 76000:
                pieces.append(BeechMesh())
            sides = 16 if axis.order < 2 else (11, 7, 5, 4)[axis.order - 2]
            sweep(pieces[-1], axis, max(4, sides - index), branch_number(axis, indices),
                  step=max(2, index + 1) if axis.order > 2 else index + 1)
        for n, piece in enumerate(pieces):
            result.append(piece.object(f"Beech_LOD{index}_Twig_{n:02d}", [bark], group))
    return result


def root_library(profile, stem, variants, material):
    collar = Axis.make("Collet", 0, stem.guides[:4])
    for station in ("main", *profile["root_stations"]):
        data = BeechMesh()
        sweep(data, collar, 42, -1, step=2)
        for axis in root_station(profile, station):
            sweep(data, axis, 24, -1)
        obj = data.object("Beech_Collet_" + station.capitalize(), [material], variants)
        modifier = obj.modifiers.new("Editable union of roots and collet", "REMESH")
        modifier.mode, modifier.voxel_size, modifier.use_smooth_shade = "VOXEL", 0.033, True
        modifier.show_viewport = False
        modifier.show_render = False
        obj.asset_mark()
        obj.asset_data.description = f"Fagus sylvatica root station, {station}"
        obj["profile_station"] = station


def collider(stem, roots, owner, material):
    data = BeechMesh()
    column = Axis.make("Stem collision", 0, stem.guides[:7])
    sweep(data, column, 18, -1, step=4)
    for axis in roots:
        sweep(data, axis, 10, -1, step=5)
    data.object("COL_Beech_Wood", [material], owner, False)


def add_study(world, existing_sun, leaves, shoots, botany):
    study = bpy.data.scenes.new("Fagus Botanical Studies")
    study.world = world
    study.unit_settings.system = "METRIC"
    study.render.engine = "CYCLES"
    study.cycles.use_denoising = True
    study.cycles.adaptive_threshold = 0.022
    study.view_settings.view_transform = "AgX"
    study.render.image_settings.file_format = "PNG"
    study.collection.children.link(leaves)
    shelf = bpy.data.collections.new("Studio sweep and cameras")
    study.collection.children.link(shelf)
    shelf.objects.link(existing_sun)
    stage = BeechMesh()
    stage.vertices.extend((Vector((-4, -4, 0)), Vector((4, -4, 0)), Vector((4, 4, 0)), Vector((-4, 4, 0))))
    stage.face((0, 1, 2, 3), ((0, 0), (1, 0), (1, 1), (0, 1)))
    stage.object("Botanical specimen backdrop", [base_material("Botanical backdrop", (0.085, 0.079, 0.068))], shelf)
    camera = [
        camera_at("09-leaves", ((0.013, -0.020, 0.92), (0.004, 0.043, 0.02), 53), shelf),
    ]
    study.camera = camera[0]
    shoot_scene = bpy.data.scenes.new("Fagus Shoot Studies")
    shoot_scene.world = world
    shoot_scene.render.engine = "CYCLES"
    shoot_scene.cycles.use_denoising = True
    shoot_scene.view_settings.view_transform = "AgX"
    shoot_scene.collection.children.link(shoots)
    shoot_scene.collection.children.link(shelf)
    shoot_scene.camera = camera_at("11-shoots", ((0.03, -0.085, 2.35), (0.0, 0.065, 0.035), 37), shelf)
    specimens = bpy.data.scenes.new("Fagus Reproductive Structures")
    specimens.world = world
    specimens.render.engine = "CYCLES"
    specimens.cycles.use_denoising = True
    specimens.view_settings.view_transform = "AgX"
    specimens.collection.children.link(botany)
    specimens.collection.children.link(shelf)
    specimens.camera = camera_at("10-botany", ((0.012, -0.039, 0.22), (0.0, 0.180, 0.020), 40), shelf)


def production(profile, args, project, views):
    if args.output.exists() or args.assets.exists():
        raise FileExistsError("The editable source and staging outputs must start at new paths.")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    stage = args.assets.resolve()
    textures, source = stage / "Textures", stage / "SourceTextures"
    build_maps(textures, source, args.reference)
    materials = load_materials(textures, project / "Assets/_Project/Environment/Trees/Textures")
    tree = collection(profile["id"])
    lods = [collection(f"Beech LOD {number}", tree) for number in range(4)]
    habitat, metadata = collection("Detachable habitats", tree), collection("Colliders and locators", tree)
    branch_stage, ground_stage = collection("Seasonal branch structures", tree), collection("Seasonal ground structures", tree)
    rig_group = collection("Common wind rig", tree)
    guides, sculpt_group = collection("Editable axis guides"), collection("High definition wood")
    root_variants, ancient = collection("Root stations"), collection("Future cavity trunk module")
    shoots = bpy.data.collections.new("Reusable beech shoots")
    leaves = bpy.data.collections.new("Reusable beech leaves")
    botany = bpy.data.collections.new("Reusable reproductive structures")
    review = collection("Cameras and lighting")

    print("Growing beech axes and fusing the bole with the visible roots", flush=True)
    scaffold, roots, axes = grow(profile, args.station)
    indices = {axis.name: i for i, axis in enumerate(scaffold)}
    create_guides(scaffold + roots + axes[2] + axes[3], guides)
    structure = scaffold + roots + [axis for axis in axes[2] if axis.radii[0] > 0.082]
    solid = fuse(structure, indices, sculpt_group, materials["Bark"], voxel=0.038)
    print(f"Fused beech wood: {len(solid.data.polygons):,} faces", flush=True)
    sculpt = copy_mesh(solid, "Beech_Bark_Sculpt_High", sculpt_group, 1)
    subdiv = sculpt.modifiers.new("Dense surface for bark microrelief", "SUBSURF")
    subdiv.subdivision_type = "SIMPLE"
    subdiv.levels, subdiv.render_levels = 1, 2
    height = bpy.data.textures.new("Fagus bark relief at nominal 1.28 m field", type="IMAGE")
    height.image = raw_image(source / "T_Beech_Bark_Height.png", True)
    relief(sculpt, height, 0.012)
    layers = raw_image(source / "T_Beech_Bark_Layers.png", True)
    layers.use_fake_user = True

    print("Building lower wood, broad hats of shoots and shared bind poses", flush=True)
    runtime = runtime_wood(solid, structure, axes, lods, indices, materials["Bark"], height)
    canopy = make_canopy(axes, indices, lods, materials, profile["seed"])
    rig, pivots = build_rig(scaffold, rig_group)
    for obj in runtime + [o for level in canopy.values() for o in level]:
        bind(obj, rig, pivots)
    rig["wind_units"] = "m/s"
    rig["Environment UV"] = "U=moisture retention, V=upward snow exposure"

    leaf_library(leaves, materials)
    shoot_library(shoots, materials)
    first_shoot = min(axes[5], key=lambda axis: (axis.points[0] - scaffold[1].at(0.86)[0]).length_squared)
    seasonal_library(botany, branch_stage, ground_stage, first_shoot, materials, profile["seed"])
    surface = natural_details(solid, materials, habitat, profile["seed"])
    anchor_points(metadata, surface, scaffold, roots)
    collider(scaffold[0], roots, metadata, materials["Bark"])
    root_library(profile, scaffold[0], root_variants, materials["Bark"])
    cavity_module(scaffold[0], ancient, materials)

    scene = configure_scene(review, studio=False)
    scene.name = "Tree Beech Hero 01"
    ground_mesh(review, materials["Ground"])
    profile_text = bpy.data.texts.new("Beech anatomy profile.json")
    profile_text.write(json.dumps(profile, ensure_ascii=False, indent=2))
    profile_text.use_fake_user = True
    tree["scientific_name"] = profile["species"]
    tree["seed"] = profile["seed"]
    tree["root_station"] = args.station
    cameras = {n: camera_at(n, view, review) for n, view in views.items()}
    macro = bpy.data.objects["Anchor_Bark_Macro"]
    normal = macro.rotation_euler.to_quaternion() @ UP
    eye = macro.location + normal * 0.20
    cameras["08-bark-macro"].location = eye
    cameras["08-bark-macro"].rotation_euler = (-normal).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cameras["04-three-quarter"]
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1580
    add_study(scene.world, scene.objects["Raking daylight"], leaves, shoots, botany)
    for group in [*lods[1:], metadata, guides, sculpt_group, root_variants, ancient, branch_stage, ground_stage]:
        group.hide_viewport = group.hide_render = True
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = None
    bpy.ops.file.pack_all()
    save(args.output)
    export_tree(profile["id"], stage)
    export_botanical_parts(stage)
    if args.renders:
        render_selected(args)


def export_tree(identifier, directory):
    directory = directory.resolve()
    directory.mkdir(exist_ok=True, parents=True)
    tree = bpy.data.collections[identifier]
    path = directory / f"{identifier}.fbx"
    if path.exists():
        raise FileExistsError(f"Choose a new export folder: {path}")
    hidden = [(group, group.hide_viewport) for group in tree.children_recursive]
    audit = {}
    try:
        for group, _ in hidden:
            group.hide_viewport = False
        bpy.context.view_layer.update()
        bpy.ops.object.select_all(action="DESELECT")
        for obj in tree.all_objects:
            obj.select_set(True)
            if obj.type != "MESH":
                continue
            mesh = obj.data
            mesh.calc_loop_triangles()
            if not mesh.loop_triangles or not mesh.uv_layers:
                raise ValueError(f"Missing triangles or surface UVs: {obj.name}")
            audit[obj.name] = {"triangles": len(mesh.loop_triangles), "vertices": len(mesh.vertices),
                               "degenerates": sum(t.area < 1e-12 for t in mesh.loop_triangles),
                               "wind_groups": len(obj.vertex_groups), "uv_layers": list(mesh.uv_layers.keys())}
        bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"MESH", "ARMATURE", "EMPTY"},
                                 axis_forward="-Z", axis_up="Y", global_scale=1, mesh_smooth_type="OFF",
                                 use_mesh_modifiers=True, use_tspace=False, bake_anim=False, add_leaf_bones=False,
                                 use_armature_deform_only=True, use_custom_props=True, use_triangles=True,
                                 path_mode="STRIP", colors_type="LINEAR")
    finally:
        for group, state in hidden:
            group.hide_viewport = state
    (directory / "MeshAudit.json").write_text(json.dumps({"asset": identifier, "meshes": audit}, indent=2) + "\n", encoding="utf-8")


def export_botanical_parts(directory):
    path = directory.resolve() / "FAGUS_SYLVATICA_BOTANICAL_PARTS.fbx"
    if path.exists():
        raise FileExistsError(f"Choose a new export folder: {path}")
    names = ("Reusable beech leaves", "Reusable beech shoots", "Reusable reproductive structures")
    root = bpy.context.scene
    groups = [bpy.data.collections[name] for name in names]
    try:
        for group in groups:
            root.collection.children.link(group)
        bpy.context.view_layer.update()
        bpy.ops.object.select_all(action="DESELECT")
        for group in groups:
            for obj in group.objects:
                obj.select_set(True)
        bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"MESH"},
                                 axis_forward="-Z", axis_up="Y", use_triangles=True, bake_anim=False,
                                 path_mode="STRIP", colors_type="LINEAR")
    finally:
        for group in groups:
            root.collection.children.unlink(group)


def audit_source(path):
    sculpt = bpy.data.objects["Beech_Bark_Sculpt_High"]
    cavity = bpy.data.objects["Beech_Cavity_TrunkInsert"]
    ready = (sculpt.users_collection[0], cavity.users_collection[0])
    visibility = [group.hide_viewport for group in ready]
    try:
        for group in ready:
            group.hide_viewport = False
        bpy.context.view_layer.update()
        depsgraph = bpy.context.evaluated_depsgraph_get()
        high_mesh = sculpt.evaluated_get(depsgraph).data
        high_mesh.calc_loop_triangles()
        decorated = cavity.evaluated_get(depsgraph)
        origin = Vector((0.042, -2.4, 0.92))
        front = Vector((0, 1, 0))
        hit, inside, _, face = decorated.ray_cast(origin, front, distance=4)
        if not hit or decorated.data.polygons[face].material_index != 1:
            raise ValueError("The prototype hollow's ray did not reach the inner wood.")
        inside_depth = inside.y + 0.68
        stations = bpy.data.collections["Root stations"].objects
        packed = [image.name for image in bpy.data.images if image.source == "FILE" and image.packed_file]
        unpacked = [image.name for image in bpy.data.images if image.source == "FILE" and not image.packed_file]
        result = {
            "blender": bpy.app.version_string,
            "scenes": [scene.name for scene in bpy.data.scenes],
            "packed_images": len(packed),
            "missing_packed_images": unpacked,
            "hero_sculpt_triangles_viewport": len(high_mesh.loop_triangles),
            "sculpt_modifiers": [modifier.type for modifier in sculpt.modifiers],
            "root_station_modules": [obj["profile_station"] for obj in stations],
            "cavity_depth_from_nominal_front_m": round(inside_depth, 3),
            "botanical_marked_assets": sum(obj.asset_data is not None for obj in bpy.data.objects
                                           if obj.name.startswith(("BeechLeaf_", "BeechShoot_", "BeechBotany_"))),
            "wind_bones": len(bpy.data.armatures["BeechWindStructure"].bones),
        }
        if unpacked or inside_depth < 0.20 or len(stations) != 5 or result["botanical_marked_assets"] != 22:
            raise ValueError(f"Incomplete editable source: {result}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    finally:
        for group, hidden in zip(ready, visibility):
            group.hide_viewport = hidden


def render_selected(args):
    sections = (
        ("Tree Beech Hero 01", tuple(n for n in args.views if int(n[:2]) <= 8)),
        ("Fagus Botanical Studies", tuple(n for n in args.views if int(n[:2]) == 9)),
        ("Fagus Shoot Studies", tuple(n for n in args.views if int(n[:2]) == 11)),
        ("Fagus Reproductive Structures", tuple(n for n in args.views if int(n[:2]) == 10)),
    )
    for scene_name, names in sections:
        if not names:
            continue
        scene = bpy.data.scenes[scene_name]
        if args.neutral:
            neutral_lighting(scene)
        render_views(scene, [scene.objects[n] for n in names], args.renders, args.width, args.height, args.samples)
