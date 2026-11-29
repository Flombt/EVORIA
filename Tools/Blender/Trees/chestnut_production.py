"""Build and export the chestnut studio source, with no writes to Unity Assets."""

import json
import math
import random

import bpy
import numpy as np
from mathutils import Quaternion, Vector

from beech_growth import bind
from chestnut_canopy import build_canopy, leaf_geometry, phyllotaxis, source_instances
from chestnut_growth import ChestnutMesh, fused_wood, ground_mesh, grow, source_controls, sweep, trimmed, write_guides
from chestnut_habitats import colonies, modules
from chestnut_materials import bark_maps, leaf_maps, material_library
from oak_geometry import Axis, MeshData, UP, apply, copy_mesh
from oak_materials import raw_image
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, locator, save


IDENTIFIER = "TREE_CHESTNUT_HERO_01"
SCENE = "Chestnut Forest Edge"
STUDY = "Chestnut Botanical Studies"
ROOT_PREFIX = "Chestnut Root Station "


def build_rig(axes, owner):
    armature = bpy.data.armatures.new("ChestnutWindStructure")
    rig = bpy.data.objects.new(armature.name, armature)
    owner.objects.link(rig)
    rig.display_type = "WIRE"
    rig.show_in_front = True
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")

    def bone(name, head, tail, parent=None):
        edit_bone = armature.edit_bones.new(name)
        edit_bone.head, edit_bone.tail, edit_bone.parent = head, tail, parent
        return edit_bone

    stem = axes[0]
    fixed = bone("Wind_Anchored", stem.points[0], Vector((0, 0, 3.42)))
    blend, _, _ = stem.at(0.175)
    leaning = bone("Wind_Stem", blend, stem.at(0.31)[0], fixed)
    joints = {0: (leaning.name, blend, fixed.name, None, None, None)}
    for family, axis in enumerate(axes[1:], 1):
        origin, through = axis.points[0], axis.at(0.35)[0]
        main = bone("Wind_Bough_" + axis.name, origin, through, leaning)
        split, heading, _ = axis.at(0.54)
        spray = bone("Wind_Spray_" + axis.name, split, split + heading * 0.94, main)
        flutter = bone("Wind_Leaf_" + axis.name, split, split + heading * 0.31, spray)
        joints[family] = (main.name, origin, leaning.name, spray.name, split, flutter.name)
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    rig["wind_input"] = "world vector in metres per second"
    return rig, joints


def wood_lods(master, axes, relatives, groups, materials, detail):
    models = []
    limits = ((0.44, 4), (0.151, 4), (0.053, 3))
    for index, (ratio, max_order) in enumerate(limits):
        owner = groups[index]
        wood = copy_mesh(master, f"Chestnut_Trunk_LOD{index}", owner, ratio)
        if index == 0:
            relief = wood.modifiers.new("Low-amplitude bark plates", "DISPLACE")
            relief.texture = detail
            relief.texture_coords = "UV"
            relief.uv_layer = "SurfaceUV"
            relief.strength = 0.015
            relief.mid_level = 0.53
            apply(wood, relief)
        models.append(wood)
        twigs = ChestnutMesh()
        for axis in axes:
            if axis.order > max_order:
                if index != 2 or axis.order != 4 or axis.phase < 0.47:
                    continue
            sides = {0: (13, 8, 6, 4), 1: (9, 5, 4, 3), 2: (6, 4, 3, 3)}[index][max(0, axis.order - 1)]
            sweep(twigs, axis, relatives[axis.name][1], sides, detail=index == 0,
                  step=(1, 2, 5)[index], material=int(axis.order >= 3))
        models.append(twigs.object(f"Chestnut_Branchlets_LOD{index}", [materials["Bark"], materials["Twig"]], owner))
    return models


def build_reproduction(library, shoots, relatives, owner, seed):
    rng = random.Random(seed + 748)
    candidates = [axis for axis in shoots if 7.2 < axis.points[0].z < 13.4 and 0.07 < axis.phase < 0.84]
    chosen = rng.sample(candidates, min(16, len(candidates)))
    for season, names in (("Flowering", ("Catkin", "MixedCatkin")), ("Developing", ("BurrGreen",)), ("Ripe", ("BurrRipe",))):
        data = ChestnutMesh()
        sources = {name: library[name].data for name in names}
        materials = list(dict.fromkeys(mat for source in sources.values() for mat in source.materials))
        for index, axis in enumerate(chosen):
            source = sources[names[index % len(names)]]
            pos, direction, _ = axis.at(0.55 + 0.35 * (index % 3) / 2)
            orientation = (Vector((direction.x * 0.7, direction.y * 0.7, 1 if season == "Flowering" else -1))
                           .normalized().to_track_quat("Z", "Y"))
            start = len(data.vertices)
            family = relatives[axis.name][1]
            for vertex in source.vertices:
                data.point(pos + orientation @ vertex.co, family, 4, axis.phase)
            uvs = source.uv_layers.active.uv
            for poly in source.polygons:
                data.face(tuple(start + v for v in poly.vertices), [tuple(uvs[i].vector) for i in poly.loop_indices],
                          materials.index(source.materials[poly.material_index]))
        if data.faces:
            yield data.object("Chestnut_Season_" + season, materials, owner)


def references(owner, scaffold, roots, surface, material):
    trunk = scaffold[0]
    for name, axes in (("Trunk", [Axis.make("CollisionStem", 0, trunk.guides[:6])]), ("Roots", roots)):
        data = ChestnutMesh()
        for axis in axes:
            sweep(data, axis, -1, 11 if name == "Trunk" else 7, detail=False, step=4)
        data.object("COL_Chestnut_" + name, [material], owner, smooth=False)
    cube = MeshData()
    cube.vertices.extend((x, y, z) for z in (0, 1) for y in (-0.5, 0.5) for x in (-0.5, 0.5))
    for face in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6)):
        cube.face(face, ((0, 0), (1, 0), (1, 1), (0, 1)))
    cube.object("UnitReference_1m", [material], owner, smooth=False)
    locator("Axis_Front", (0, -1, 0), owner)
    locator("Axis_Right", (1, 0, 0), owner)
    locator("Anchor_Ground", (0, 0, 0), owner)
    locator("Anchor_Fork", scaffold[2].at(0.44)[0], owner)
    locator("Anchor_Perch", scaffold[4].at(0.67)[0], owner)
    locator("Anchor_DampBark", (-0.54, -0.43, 0.39), owner)
    locator("Anchor_Debris", (-1.34, -1.01, 0.015), owner)
    from mathutils.bvhtree import BVHTree
    surface.data.calc_loop_triangles()
    tree = BVHTree.FromPolygons([v.co for v in surface.data.vertices], [t.vertices for t in surface.data.loop_triangles], all_triangles=True)
    for direction, x, z in (("Bark", -0.27, 1.29), ("Trunk", -0.18, 2.35)):
        hit, normal, _, _ = tree.ray_cast(Vector((x, -4, z)), Vector((0, 1, 0)), 4)
        if hit is not None:
            anchor = locator("Anchor_" + direction, hit, owner, 0.05)
            anchor.rotation_euler = normal.to_track_quat("Z", "Y").to_euler()


def sculpt_wood(master, group, height_file):
    sculpt = copy_mesh(master, "Chestnut_Bark_Sculpt_High", group, 1.0)
    subdiv = sculpt.modifiers.new("Dense wood surface", "SUBSURF")
    subdiv.subdivision_type = "SIMPLE"
    subdiv.levels, subdiv.render_levels = 1, 2
    texture = bpy.data.textures.new("Chestnut bark height at 0.90 x 1.86 m", type="IMAGE")
    texture.image = raw_image(height_file, True)
    relief = sculpt.modifiers.new("Fissure and fibre relief", "DISPLACE")
    relief.texture = texture
    relief.texture_coords = "UV"
    relief.uv_layer = "SurfaceUV"
    relief.strength = 0.039
    relief.mid_level = 0.53
    return texture


def botanical_study(root_scene, library, material, profile):
    scene = bpy.data.scenes.new(STUDY)
    bpy.context.window.scene = scene
    review = collection("Botanical studio")
    setup = configure_scene(review)
    branch = Axis.make("StudyChestnutShoot", 4, [(0,-0.28,0.05,0.005),(0.006,-0.10,0.094,0.0045),
                                                   (0.018,0.083,0.100,0.0032),(-0.014,0.255,0.128,0.0012)], phase=0.37)
    wood = ChestnutMesh()
    sweep(wood, branch, -1, 10, detail=False)
    wood.object("Chestnut current-year shoot", [material["Twig"]], review)
    tip = ChestnutMesh()
    for leaf in phyllotaxis([branch], {branch.name: (None, -1)}, profile):
        leaf_geometry(tip, leaf, profile["canopy"]["leaf_width_ratios"], 0)
    tip.object("Chestnut lanceolate leaves and petioles", [material["Leaf"]], review)
    for name, loc, rotation in (("BurrOpen",(-0.135,0.88,0.002),(0.0,-0.24,0.28)),
                                ("BurrGreen",(-0.033,0.913,0.0),(0.20,0.23,-0.52)),
                                ("Nut",(-0.075,0.803,0.016),(math.radians(71),0.30,1.1)),
                                ("Catkin",(0.092,0.806,0.014),(math.radians(-79),0.25,0.11)),
                                ("MixedCatkin",(0.127,0.787,0.016),(math.radians(-70),-0.14,-0.12))):
        obj = library[name].copy()
        review.objects.link(obj)
        obj.location, obj.rotation_euler = loc, rotation
    ground_mesh(review, base_material("Botanical neutral grey", (0.21, 0.205, 0.182)), "Flat", 4, 2)
    views = {
        "10-leaf-face": ((0.19,-0.245,0.63),(-0.031,-0.028,0.073),48),
        "11-leaf-reverse": ((0.36,-0.04,0.019),(-0.013,0.022,0.096),53),
        "12-fruit-and-catkin": ((0.122,0.696,0.36),(0.004,0.876,0.016),42),
        "13-shoot-backlight": ((-0.33,0.25,0.17),(0.004,0.018,0.095),45),
    }
    cameras = {name:camera_at(name, view, review) for name, view in views.items()}
    for camera in cameras.values():
        camera.data.clip_start = 0.0045
    setup.camera = cameras["10-leaf-face"]
    bpy.context.window.scene = root_scene


def station_reviews(scene, profile, mats):
    for station in ("Slope", "Stony"):
        test = bpy.data.scenes.new(ROOT_PREFIX + station)
        bpy.context.window.scene = test
        review, roots_owner = collection("REVIEW"), collection("ROOT_MODULES")
        setup = configure_scene(review)
        scaffold, roots, _, relatives = grow(profile, station, max_order=1)
        trunk = Axis.make("Trunk", 0, scaffold[0].guides[:5])
        master, _ = fused_wood([trunk], roots, {2:[], 3:[], 4:[]}, relatives, roots_owner, mats["Bark"])
        colonies(master, mats, roots_owner, station, profile["seed"])
        ground_mesh(review, mats["Ground"], station, 18, 100)
        setup.camera = camera_at("Roots_" + station, ((-3.6,-3.8,1.77),(-0.91,-0.81,0.33),38), review)
    bpy.context.window.scene = scene


def produce(profile, args, project, cameras_for):
    stage = args.assets.resolve()
    textures, source = stage / "Textures", stage / "SourceTextures"
    textures.mkdir(parents=True)
    source.mkdir()
    bark_maps(textures, source, profile["seed"], project / "ArtSource/Textures/Trees/T_Oak_Bark_Height.png")
    leaf_maps(textures, source, profile["seed"])
    mats = material_library(textures, project / "Assets/_Project/Environment/Trees/Textures")
    drop = mats["Leaf"].copy()
    drop.name = "ChestnutLeafLitter"
    for node in drop.node_tree.nodes:
        if node.type == "TEX_IMAGE" and node.image and "_BaseColor" in node.image.name:
            node.image = raw_image(textures / "T_Chestnut_Leaf_Autumn.png", False)
    mats["LeafLitter"] = drop

    tree = collection(profile["id"])
    game = collection("GAME_LOD", tree)
    lods = [collection(f"Chestnut LOD {index}", game) for index in range(3)]
    habitats, seasonal, extras, wind = [collection(name, tree) for name in ("Microhabitats", "Seasonal organs", "COLLISION", "Wind rig")]
    guides, high, foliage, review = [collection(name) for name in ("SOURCE_GUIDES", "HIGH_POLY", "FOLIAGE_MODULES", "REVIEW")]
    fine_guides = collection("Secondary axes", guides)
    accessories = bpy.data.collections.new("ACCESSORIES")
    accessories.use_fake_user = True
    # Link reusable parts in the source Outliner but leave them out of the scene and FBX by default.
    bpy.context.scene.collection.children.link(accessories)
    lit_modules = collection("Seasonal source variants")

    scaffold, roots, levels, relatives = grow(profile, args.station, source_controls(args.guide_blend))
    write_guides([*scaffold, *roots], relatives, guides)
    write_guides([*levels[2], *levels[3]], relatives, fine_guides)
    print(f"Fusing {len(scaffold)} primary axes and {len(roots)} roots", flush=True)
    master, branches = fused_wood(scaffold, roots, levels, relatives, high, mats["Bark"])
    texture = sculpt_wood(master, high, source / "T_Chestnut_Bark_Height.png")
    wood = wood_lods(master, branches, relatives, lods, mats, texture)
    leaves = phyllotaxis(levels[4], relatives, profile)
    print(f"Building game foliage and {len(leaves):,} live source placements on {len(levels[4]):,} shoots", flush=True)
    source_instances(leaves, profile["canopy"]["leaf_width_ratios"], foliage, mats["Leaf"])
    blades = build_canopy(leaves, profile["canopy"]["leaf_width_ratios"], lods, mats["Leaf"])
    module_library = modules(accessories, mats, profile)
    low_library = modules(lit_modules, mats, profile, lite=True)
    reproduction = list(build_reproduction(low_library, levels[4], relatives, seasonal, profile["seed"]))
    rig, joints = build_rig(scaffold, wind)
    for obj in [*wood, *blades, *reproduction]:
        bind(obj, rig, joints)
    colonies(master, mats, habitats, args.station, profile["seed"])
    references(extras, scaffold, roots, master, mats["Bark"])

    scene = configure_scene(review, studio=False)
    scene.name = SCENE
    scene.render.resolution_x = scene.render.resolution_y = 1200
    ground_mesh(review, mats["Ground"], args.station, 190, 128)
    all_tree_cameras = {camera.name: camera for camera in cameras_for(review)}
    macro = bpy.data.objects.get("Anchor_Bark")
    if macro:
        normal = macro.rotation_euler.to_quaternion() @ UP
        cam = all_tree_cameras["09-bark-20cm"]
        cam.location = macro.location + normal * 0.20
        cam.rotation_euler = (-normal).to_track_quat("-Z", "Y").to_euler()
    scene.camera = all_tree_cameras["04-three-quarter"]
    botanical_study(scene, module_library, mats, profile)
    station_reviews(scene, profile, mats)
    for group in [*lods[1:], seasonal, extras, guides, high, foliage, accessories, lit_modules]:
        group.hide_viewport = group.hide_render = True
    rig.hide_set(True)

    profile_text = bpy.data.texts.new("Chestnut species profile.json")
    profile_text.write(json.dumps(profile, indent=2))
    profile_text.use_fake_user = True
    tree["scientific_name"] = profile["species"]
    tree["seed"] = profile["seed"]
    tree["root_station"] = args.station
    tree["shoots"] = len(levels[4])
    tree["leaves"] = len(leaves)
    tree["dbh_nominal_m"] = profile["target"]["dbh"]
    bpy.ops.file.pack_all()
    save(args.output)
    export(profile["id"], stage)
    if args.renders:
        render(args)


def fbx(path, selected):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in selected:
        obj.select_set(True)
    bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"MESH", "ARMATURE", "EMPTY"},
                             axis_forward="-Z", axis_up="Y", global_scale=1, mesh_smooth_type="OFF", use_mesh_modifiers=True,
                             use_tspace=False, bake_anim=False, add_leaf_bones=False, use_armature_deform_only=True,
                             use_custom_props=True, use_triangles=True, path_mode="STRIP", colors_type="LINEAR")


def mesh_metrics(mesh):
    mesh.calc_loop_triangles()
    vertices = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", vertices)
    vertices = vertices.reshape(-1, 3)
    return {"triangles": len(mesh.loop_triangles), "vertices": len(mesh.vertices),
            "degenerates": sum(triangle.area < 1e-13 for triangle in mesh.loop_triangles),
            "bounds_min": vertices.min(axis=0).round(5).tolist(), "bounds_max": vertices.max(axis=0).round(5).tolist(),
            "uv_layers": list(mesh.uv_layers.keys())}


def export(identifier, directory):
    directory = directory.resolve()
    export_path = directory / (identifier + ".fbx")
    accessories = directory / "Accessories"
    if export_path.exists() or accessories.exists():
        raise FileExistsError("Choose a fresh chestnut export destination to preserve edited outputs")
    directory.mkdir(parents=True, exist_ok=True)
    accessories.mkdir()
    bpy.context.window.scene = bpy.data.scenes[SCENE]
    tree = bpy.data.collections[identifier]
    library = bpy.data.collections["ACCESSORIES"]
    hidden = [(group, group.hide_viewport) for group in [*tree.children_recursive, library]]
    rig = bpy.data.objects["ChestnutWindStructure"]
    rig_hidden = rig.hide_get()
    audit = {"tree": identifier, "units": "m", "station": tree["root_station"], "leaves": tree["leaves"],
             "terminal_shoots": tree["shoots"], "fbx_meshes": {}, "accessories": {}}
    try:
        for group, _ in hidden:
            group.hide_viewport = False
        rig.hide_set(False)
        bpy.context.view_layer.update()
        for obj in tree.all_objects:
            if obj.type == "MESH":
                audit["fbx_meshes"][obj.name] = mesh_metrics(obj.data)
        fbx(export_path, tree.all_objects)
        for obj in library.objects:
            audit["accessories"][obj.name] = mesh_metrics(obj.data)
            fbx(accessories / f"{obj.name}.fbx", [obj])
    finally:
        bpy.ops.object.select_all(action="DESELECT")
        rig.hide_set(rig_hidden)
        for group, was_hidden in hidden:
            group.hide_viewport = was_hidden
    (directory / "MeshAudit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf8")
    bad = {k: v["degenerates"] for k, v in {**audit["fbx_meshes"], **audit["accessories"]}.items() if v["degenerates"]}
    if bad:
        raise ValueError(f"Degenerate triangles in chestnut export: {bad}")


def refresh_part(profile, args):
    """Regenerate one detachable study and its linked copies while keeping the hero meshes."""
    bpy.context.window.scene = bpy.data.scenes[SCENE]
    library = bpy.data.collections["ACCESSORIES"]
    destination = library.objects["Chestnut" + args.refresh_part]
    temporary = bpy.data.collections.new("Part refresh")
    palette = {material.name.removeprefix("Chestnut"): material for material in bpy.data.materials if material.name.startswith("Chestnut")}
    generated = modules(temporary, palette, profile)
    old_mesh = destination.data
    new_mesh = generated[args.refresh_part].data
    stats = mesh_metrics(new_mesh)
    if stats["degenerates"]:
        raise ValueError("Degenerate triangles in the revised accessory")
    old_mesh.user_remap(new_mesh)
    old_name = old_mesh.name
    bpy.data.meshes.remove(old_mesh)
    new_mesh.name = old_name
    for obj in generated.values():
        mesh = obj.data
        bpy.data.objects.remove(obj, do_unlink=True)
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)
    bpy.data.collections.remove(temporary)
    save(args.output)
    args.assets.mkdir(parents=True)
    library.hide_viewport = False
    bpy.context.view_layer.update()
    fbx(args.assets / (destination.name + ".fbx"), [destination])
    library.hide_viewport = True
    (args.assets / "PartAudit.json").write_text(json.dumps({destination.name: stats}, indent=2) + "\n", encoding="utf8")
    if args.renders:
        render(args)


def render(args):
    groups = {SCENE: [n for n in args.views if n[:2] <= "09"], STUDY: [n for n in args.views if "10" <= n[:2] <= "13"],
              ROOT_PREFIX + "Slope": ["Roots_Slope"] if "14-slope" in args.views else [],
              ROOT_PREFIX + "Stony": ["Roots_Stony"] if "15-stony" in args.views else []}
    for scene_name, views in groups.items():
        if not views:
            continue
        scene = bpy.data.scenes[scene_name]
        bpy.context.window.scene = scene
        if args.neutral:
            neutral_lighting(scene)
        render_views(scene, [scene.objects[name] for name in views], args.renders, args.width, args.height, args.samples)
    bpy.context.window.scene = bpy.data.scenes[SCENE]
