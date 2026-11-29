"""Build and export the source scene without overwriting reviewed files."""

import json
import shutil

import bpy

from cork_oak_canopy import canopy, fruit_axes, leaf_source
from cork_oak_geometry import grow, guides, scaffold, sweep, wood_core, wood_lods
from cork_oak_materials import cork_bark, leaf_atlas, load_materials, organ_atlas
from cork_oak_organs import build_organs, collisions, colonize, ground_details
from cork_oak_wind import attach, bind, rig_structure
from produce_oak import collection, locator, save, unit_reference


ID = "TREE_CORK_OAK_HERO_01"


def production(profile, args):
    from produce_cork_oak import ground, stage, terrain_height

    if profile["id"] != ID or profile["generator"] != 1:
        raise ValueError("This generator requires the revision 1 cork oak profile.")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    directory = args.assets.resolve()
    textures, source = directory / "Textures", directory / "SourceTextures"
    textures.mkdir(parents=True)
    source.mkdir()
    print("Generate cork relief and organ textures", flush=True)
    relief = cork_bark(textures, source, profile["seed"])
    leaf_atlas(textures)
    organ_atlas(textures, profile["seed"])
    materials = load_materials(textures)

    scene, review = stage(False)
    paths = collection("SOURCE_GUIDES")
    guides_secondary = collection("Secondary axes", paths)
    high = collection("HIGH_POLY")
    study = collection("FOLIAGE_MODULES")
    tree = collection(ID)
    lods = [collection(f"LOD{i}", tree) for i in range(3)]
    anchors = collection("ANCHORS", tree)
    collision = collection("COLLISION", tree)
    library = collection("ACCESSORIES")
    checks = collection("EXPORT_REFERENCE")
    main, roots = scaffold(profile)
    families = {axis.name: index for index, axis in enumerate(main, 1)}
    levels, parents = grow(profile, main)
    fruit = fruit_axes(main[-1])
    guides([*main, *roots], parents, paths)
    guides([*levels[2], *levels[3]], parents, guides_secondary)
    data = bpy.data.texts.new("Cork oak profile.json")
    data.write(json.dumps(profile, indent=2))

    print("Fuse cork bark and surface roots", flush=True)
    stem, tips = wood_core(main, roots, relief, [materials["bark"]], high, families)
    print(f"Cork wood master: {len(stem.data.vertices):,} vertices", flush=True)
    wood_lods(stem, [*tips, *fruit[1:]], levels, [materials["bark"], materials["twig"]], lods, families)
    print("Build evergreen canopy and shoot LODs", flush=True)
    assembly = canopy(levels, fruit, materials, lods, profile["seed"], families)
    leaf_source(study, review, assembly, materials, fruit[0])
    build_organs(fruit, materials["organs"], lods, library, profile["seed"])
    colonize(stem, main, lods[0], materials["organs"], profile["seed"])
    collisions(main, roots, collision, materials["bark"])
    print("Bind branch groups, weights and surface exposure", flush=True)
    rig, weights = rig_structure(main, tree, families)
    for lod in lods:
        for obj in lod.objects:
            if obj.name not in {"CorkOak_Lichen_LOD0"}:
                bind(obj, rig, weights)
    for name, position in {
        "Anchor_Perch": (1.96, -0.40, 5.48), "Anchor_Fork": (-1.86, -0.31, 4.97),
        "Anchor_Fruit": (0.45, -0.48, 2.54), "Anchor_ShadedBark": (-0.41, 0.14, 0.40),
        "Anchor_RootPocket": (-0.68, -1.26, 0.04), "Anchor_Drip": (2.54, -0.36, 5.38),
    }.items():
        anchor = locator(name, position, anchors, 0.10)
        bone = {"Anchor_Perch": "Wind_Bough_East", "Anchor_Fork": "Wind_Bough_West",
                "Anchor_Fruit": "Wind_Bough_FruitSprig", "Anchor_Drip": "Wind_Bough_East"}
        if name in bone:
            attach(anchor, rig, bone[name])
    unit_reference(checks, materials["bark"])
    ground(review, materials["soil"], "rocky")
    ground_details(profile, main[0], library, review, materials, lambda x, y: terrain_height(x, y, "rocky"))

    for owner in (paths, high, collision, library, checks, *lods[1:]):
        owner.hide_render = True
        owner.hide_viewport = True
    bpy.ops.file.pack_all()
    save(args.output)
    export_tree(directory / "Models")
    shutil.copy2(args.profile, directory / "GenerationProfile.json")
    return scene


def export_tree(directory):
    from produce_cork_oak import audit_objects

    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    groups = ((ID, [bpy.data.collections[ID], bpy.data.collections["EXPORT_REFERENCE"]]),
              ("CorkOak_Botany", [bpy.data.collections["ACCESSORIES"]]))
    output = {}
    for name, collections in groups:
        path = directory / f"{name}.fbx"
        if path.exists():
            raise FileExistsError(f"Choose a new export directory: {path}")
        hidden = [(c, c.hide_viewport) for root in collections for c in [root, *root.children_recursive]]
        objects = [obj for root in collections for obj in root.all_objects]
        hidden_objects = [(obj, obj.hide_get()) for obj in objects]
        try:
            for group, _ in hidden:
                group.hide_viewport = False
            bpy.context.view_layer.update()
            bpy.ops.object.select_all(action="DESELECT")
            for obj, _ in hidden_objects:
                obj.hide_set(False)
                obj.select_set(True)
            bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"EMPTY", "MESH", "ARMATURE"},
                                     axis_forward="-Z", axis_up="Y", global_scale=1.0, mesh_smooth_type="OFF",
                                     use_mesh_modifiers=True, use_tspace=False, bake_anim=False, use_custom_props=True,
                                     use_triangles=True, path_mode="STRIP", colors_type="LINEAR", add_leaf_bones=False,
                                     use_armature_deform_only=True)
            output[name] = audit_objects(obj for obj in objects if obj.type == "MESH")
        finally:
            for obj, state in hidden_objects:
                obj.hide_set(state)
            for group, state in hidden:
                group.hide_viewport = state
    leaves = bpy.data.objects["CorkOak_Leaves_LOD0"]
    output["individual_leaves"] = leaves["limb_count"]
    (directory / "MeshAudit.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
