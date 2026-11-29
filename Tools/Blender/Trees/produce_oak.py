"""Run inside Blender with --python-exit-code 1 --python produce_oak.py -- --help."""

import argparse
import json
from pathlib import Path
import random
import sys

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oak_geometry import Axis, MeshData, UP, apply, copy_mesh, create_guides, ground_mesh, grow_secondary, scaffolds, solid_wood, tube
from oak_review import VIEWS, base_material, camera_at, configure_scene, neutral_lighting, render_views


HERE = Path(__file__).resolve().parent


def collection(name, parent=None):
    result = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(result)
    return result


def blockout(profile, output, renders):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    main = collection("Oak Blockout")
    lights = collection("Review")
    guides = collection("Scaffolds")
    tree = scaffolds(profile)
    create_guides(tree, guides)
    guides.hide_viewport = True
    guides.hide_render = True
    layers = grow_secondary(profile, tree, random.Random(profile["seed"]))
    data = MeshData()
    for axis in tree + layers[2] + layers[3]:
        tube(data, axis, 32 if axis.order < 2 else 8, step=3)
    wood = base_material("Blockout clay", (0.31, 0.233, 0.17))
    data.object(profile["id"] + "_Blockout", [wood], main)
    ground_mesh(lights, base_material("Neutral test ground", (0.14, 0.16, 0.15)))
    scene = configure_scene(lights)
    cameras = [camera_at(name, VIEWS[name], lights) for name in list(VIEWS)[:5]]
    scene.camera = cameras[3]
    save(output)
    if renders:
        render_views(scene, cameras, renders, 760, 700, 10)


def save(path):
    path = path.resolve()
    if path.exists():
        raise FileExistsError(f"Choose a new output for {path} so artist edits are preserved")
    path.parent.mkdir(exist_ok=True, parents=True)
    bpy.context.preferences.filepaths.save_version = 0
    if bpy.context.scene.camera is not None:
        for screen in bpy.data.screens:
            for area in screen.areas:
                if area.type == "VIEW_3D":
                    view = area.spaces.active
                    view.region_3d.view_perspective = "CAMERA"
                    view.shading.color_type = "MATERIAL"
                    view.overlay.show_overlays = False
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)


def locator(name, position, owner, size=0.22):
    item = bpy.data.objects.new(name, None)
    owner.objects.link(item)
    item.location = position
    item.empty_display_size = size
    return item


def ornaments_and_collision(primary, profile, materials, owner):
    collider = MeshData()
    for axis in primary:
        if axis.order == 0:
            axis = Axis.make("ColliderStem", 0, axis.guides[:5], axis.base)
        elif not axis.root:
            continue
        tube(collider, axis, 10 if axis.order == 0 else 8, step=5)
    collider.object("COL_Oak_Wood", [materials["Bark"]], owner, smooth=False)
    locator("Anchor_Ground", (0, 0, 0), owner)
    cavity = locator("Anchor_Cavity", (0.02, -1.24, 1.20), owner, 0.12)
    cavity.rotation_euler.z = -1.57079632679
    cavity["opening_depth_m"] = profile["cavity"]["radii"][1]
    locator("Anchor_Nest_NorthFork", (-1.51, 2.49, 8.64), owner)
    locator("Anchor_Nest_Chapel", (-5.86, -2.86, 6.12), owner)
    locator("Anchor_Root_Creek", (4.15, -3.99, -0.36), owner)
    locator("Anchor_Root_CreekShoulder", (1.57, -1.98, 0.14), owner, 0.10)
    locator("Anchor_Root_Trail", (-4.94, -0.71, -0.37), owner)


def unit_reference(owner, material):
    data = MeshData()
    data.vertices = [(x, y, z) for z in (0.0, 1.0) for y in (-0.085, 0.085) for x in (-0.124, 0.124)]
    for face in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6)):
        data.face(face, [(0, 0), (1, 0), (1, 1), (0, 1)])
    data.object("UnitReference_1m", [material], owner, smooth=False)
    locator("Axis_Front", (0, -1, 0), owner, 0.10)
    locator("Axis_Right", (1, 0, 0), owner, 0.10)


def add_sculpt(solid, height_path, owner):
    from oak_materials import raw_image

    sculpt = copy_mesh(solid, "Oak_Wood_Sculpt", owner, 1)
    subdivision = sculpt.modifiers.new("Bark sub-mesh", "SUBSURF")
    subdivision.subdivision_type = "SIMPLE"
    subdivision.levels = 1
    subdivision.render_levels = 1
    tex = bpy.data.textures.new("Bark scan microrelief", type="IMAGE")
    tex.image = raw_image(height_path, True)
    bark_relief(sculpt, tex, 0.049)
    sculpt["surface_source"] = "Poly Haven · Bark Brown 02 (CC0), 1 m"
    return tex


def bark_relief(obj, tex, strength):
    bark_group = obj.vertex_groups.new(name="Bark, excluding exposed wood")
    bark_group.add(sorted({i for poly in obj.data.polygons if poly.material_index == 0 for i in poly.vertices}), 1.0, "REPLACE")
    displacement = obj.modifiers.new("Photographic fissures and plates", "DISPLACE")
    displacement.texture = tex
    displacement.texture_coords = "UV"
    displacement.uv_layer = "SurfaceUV"
    displacement.strength = strength
    displacement.mid_level = 0.48
    displacement.vertex_group = bark_group.name
    return displacement


def leaf_study(materials, seed):
    from oak_canopy import Blade, leaf_instances
    from oak_materials import LEAF_VARIANTS

    original = bpy.context.scene
    scene = bpy.data.scenes.new("Oak terminal shoot study")
    bpy.context.window.scene = scene
    setup = collection("Terminal shoot")
    stem = Axis.make("StudyStem", 5, [(0, -0.22, 0, 0.004), (0.013, -0.12, 0.005, 0.003),
                                      (-0.01, 0.01, 0.029, 0.0021), (0.023, 0.14, 0.038, 0.001),
                                      (0.013, 0.205, 0.045, 0.0007)])
    support, blades = MeshData(), MeshData()
    tube(support, stem, 9)
    support.object("TerminalAxis", [materials["Bark"]], setup)
    leaf_instances(blades, stem, [Blade(i) for i in range(len(LEAF_VARIANTS))], random.Random(seed))
    blades.object("Oak blades on the terminal axis", [materials["LeafBlade"]], setup)
    configure_scene(setup)
    camera = camera_at("12-leaf-study", ((-0.28, -0.27, 0.63), (0.005, 0.015, 0.031), 52), setup)
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 0.54
    scene.camera = camera
    bpy.context.window.scene = original
    return scene


def render_named(names, directory, width, height, samples):
    main_scene = next((scene for scene in bpy.data.scenes if "04-three-quarter" in scene.objects), bpy.context.scene)
    for name in names:
        scene = bpy.data.scenes.get("Oak terminal shoot study") if name == "12-leaf-study" else main_scene
        render_views(scene, [scene.objects[name]], directory, width, height, samples)


def production(args, profile):
    from oak_canopy import make_canopy
    from oak_habitats import make_habitats, make_litter
    from oak_materials import leaf_atlas, load_materials, organism_atlas, prepare_scans

    if args.output.exists():
        raise FileExistsError(f"Choose a new output for {args.output}")
    if args.assets.exists():
        raise FileExistsError(f"Choose a new staging directory for {args.assets}")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    stage = args.assets.resolve()
    textures = stage / "Textures"
    source = stage / "SourceTextures"
    prepare_scans(args.scans, textures, source)
    leaf_atlas(textures)
    organism_atlas(textures)
    materials = load_materials(textures)

    print("Grow and fuse the woody scaffolds", flush=True)
    tree = collection(profile["id"])
    lods = [collection(f"LOD{lod}", tree) for lod in range(4)]
    habitats = collection("Habitats", tree)
    metadata = collection("Colliders and anchors", tree)
    guides = collection("Scaffolds")
    sculpt = collection("High definition wood")
    library = collection("Leaf and shoot studies")
    lab = collection("Laboratory set")
    reference = collection("Scale reference", lab)
    review = collection("Cameras and lighting")

    primary = scaffolds(profile)
    create_guides(primary, guides)
    levels = grow_secondary(profile, primary, random.Random(profile["seed"]))
    exterior = [materials["Bark"], materials["Heartwood"]]
    support = primary + [axis for axis in levels[2] if axis.radii[0] > 0.078]
    fused_names = {axis.name for axis in support}
    solid = solid_wood(support, exterior, sculpt, profile["cavity"], voxel=0.039)
    print(f"Voxel wood: {len(solid.data.polygons)} faces", flush=True)
    bark_height = add_sculpt(solid, source / "T_Oak_Bark_Height.png", sculpt)
    leaf_stems, sample, leaves = make_canopy(levels, lods, library, materials, profile)
    used = {axis.name for axis in leaf_stems}
    small_wood = [axis for level in levels.values() for axis in level if axis.name not in fused_names and (axis.order < 5 or axis.name in used)]
    for index, ratio in enumerate((0.326, 0.175, 0.063, 0.023)):
        runtime_wood = copy_mesh(solid, f"Oak_FusedWood_LOD{index}", lods[index], ratio)
        if index == 0:
            apply(runtime_wood, bark_relief(runtime_wood, bark_height, 0.011))
        woody_parts = [MeshData()]
        for axis in small_wood:
            minimum = (0.000, 0.003, 0.006, 0.015)[index]
            if axis.radii[0] < minimum or axis.order > (5, 4, 3, 3)[index]:
                continue
            sides = 10 if axis.order <= 2 else 7 if axis.order == 3 else 4
            step = 4 if axis.order == 5 else 2 if axis.order == 4 else (1, 2, 2, 3)[index]
            if len(woody_parts[-1].vertices) >= 118_000:
                woody_parts.append(MeshData())
            tube(woody_parts[-1], axis, max(4, sides - index), step=step)
        for part, data in enumerate(woody_parts, 1):
            data.object(f"Oak_Branchlets_{part:02d}_LOD{index}", [materials["Bark"]], lods[index])
    make_habitats(bpy.data.objects["Oak_FusedWood_LOD0"], materials, habitats, profile["seed"])
    ornaments_and_collision(primary, profile, materials, metadata)
    ground_mesh(lab, materials["Ground"])
    make_litter(materials["Litter"], lab, profile["seed"])
    unit_reference(reference, materials["Heartwood"])

    profile_text = bpy.data.texts.new("Oak anatomy profile.json")
    profile_text.write(json.dumps(profile, ensure_ascii=False, indent=2))
    scene = configure_scene(review, studio=False)
    cameras = {name: camera_at(name, view, review) for name, view in VIEWS.items()}
    if sample is not None:
        a, b = sample
        look = (a + b) * 0.5
        eye = look + Vector((0.32, -0.83, 0.23))
        cameras["10-leaves"] = camera_at("10-leaves", (eye, look, 37), review)
    cameras["11-bark"] = camera_at("11-bark", ((-1.79, -1.57, 1.84), (-0.89, -0.68, 1.61), 64), review)
    scene.camera = cameras["04-three-quarter"]
    scene.render.resolution_x = 1300
    scene.render.resolution_y = 1180
    leaf_study(materials, profile["seed"] + 41)
    for group in [*lods[1:], guides, sculpt, library, metadata, reference]:
        group.hide_viewport = True
        group.hide_render = True

    for obj in bpy.context.selected_objects:
        obj.select_set(False)
    bpy.context.view_layer.objects.active = None
    bpy.ops.file.pack_all()
    save(args.output)
    export_tree(stage, profile["id"], leaves)
    if args.renders:
        render_named(args.views, args.renders, args.width, args.height, args.samples)


def export_tree(folder, identifier, leaves=None):
    folder = folder.resolve()
    folder.mkdir(parents=True, exist_ok=True)
    tree = bpy.data.collections[identifier]
    lab = bpy.data.collections["Laboratory set"]
    result = {}
    for filename, collection_source in [(identifier, tree), ("TreeLaboratory_Set", lab)]:
        path = folder / (filename + ".fbx")
        if path.exists():
            raise FileExistsError(f"Export into an empty staging directory: {path}")
        hidden = [(group, group.hide_viewport) for group in collection_source.children_recursive]
        try:
            for group, _ in hidden:
                group.hide_viewport = False
            bpy.context.view_layer.update()
            bpy.ops.object.select_all(action="DESELECT")
            for obj in collection_source.all_objects:
                obj.select_set(True)
                if obj.type != "MESH":
                    continue
                obj.data.calc_loop_triangles()
                triangle_count = len(obj.data.loop_triangles)
                if not triangle_count or not obj.data.uv_layers:
                    raise ValueError(f"Incomplete mesh: {obj.name}")
                result[obj.name] = {"triangles": triangle_count, "vertices": len(obj.data.vertices),
                                    "degenerates": sum(t.area < 1.0e-11 for t in obj.data.loop_triangles)}
            bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"EMPTY", "MESH"},
                                     axis_forward="-Z", axis_up="Y", global_scale=1.0, mesh_smooth_type="OFF",
                                     use_mesh_modifiers=True, use_tspace=False, bake_anim=False, use_custom_props=True,
                                     use_triangles=True, path_mode="STRIP", colors_type="LINEAR")
        finally:
            for group, state in hidden:
                group.hide_viewport = state
    (folder / "MeshAudit.json").write_text(json.dumps({"blade_count": leaves, "meshes": result}, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "oak_hero.json")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path, help="New staging directory for runtime FBX and textures")
    parser.add_argument("--scans", type=Path, help="Directory populated by fetch_scans.py")
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--blockout", action="store_true")
    parser.add_argument("--export-only", action="store_true", help="Export meshes from the open .blend")
    parser.add_argument("--render-only", action="store_true", help="Render saved cameras from the open .blend")
    parser.add_argument("--neutral", action="store_true", help="Use diffuse neutral lighting for a render-only pass")
    parser.add_argument("--views", nargs="+", default=["04-three-quarter", "07-roots", "08-hollow", "10-leaves"])
    parser.add_argument("--width", type=int, default=1220)
    parser.add_argument("--height", type=int, default=1110)
    parser.add_argument("--samples", type=int, default=28)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile["species"] != "Quercus robur":
        raise ValueError("This anatomy profile supports Quercus robur")
    if args.export_only:
        if args.assets is None:
            parser.error("--export-only requires --assets")
        export_tree(args.assets, profile["id"])
    elif args.render_only:
        if args.renders is None:
            parser.error("--render-only requires --renders")
        if args.neutral:
            neutral_lighting(bpy.context.scene)
        render_named(args.views, args.renders, args.width, args.height, args.samples)
    elif args.blockout:
        if args.output is None:
            parser.error("--blockout requires --output")
        blockout(profile, args.output, args.renders)
    else:
        if None in (args.output, args.scans, args.assets):
            parser.error("Production requires --output, --scans and --assets")
        production(args, profile)


if __name__ == "__main__":
    main()
