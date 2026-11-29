"""Assemble the source scene, the FBX files and machine-readable geometry evidence."""

import json
import math
from pathlib import Path
import random

import bmesh
import bpy
from mathutils import Vector

from oak_geometry import MeshData, copy_mesh
from kapok_canopy import canopy_meshes, instance_preview, leaf_card_atlas, leaf_placements, modules
from kapok_geometry import (buttress, crown_axes, fused_wood, make_guides, rig_for, root_section,
                            sculpt_furrows, skeleton, skin, wood_levels)
from kapok_materials import leaf_material, maps, surface
from kapok_organs import basal_habitats, organ_modules, reproductive_clusters
from kapok_review import metric_reference, render_named, review_stage
from produce_kapok import collection, save_source


ID = "TREE_KAPOK_HERO_01"


def locator(name, xyz, owner, size=.22):
    obj = bpy.data.objects.new(name, None)
    owner.objects.link(obj)
    obj.location = xyz
    obj.empty_display_size = size
    return obj


def root_and_scale(profile, solid, owner, root_library, material):
    collider = copy_mesh(solid, "COL_KapokRoots", owner, .029)
    bm = bmesh.new()
    bm.from_mesh(collider.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 4.96], context="VERTS")
    bm.to_mesh(collider.data)
    bm.free()
    collider.data.update()
    collider["use"] = "Static root and lower trunk contact"

    unit = MeshData()
    unit.vertices.extend((x, y, z) for z in (0, 1) for y in (-.085, .085) for x in (-.124, .124))
    for face in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6)):
        unit.face(face, ((0, 0), (1, 0), (1, 1), (0, 1)))
    unit.object("Kapok_UnitReference_1m", [material], owner, smooth=False)
    locator("Axis_Front", (0, -1, 0), owner, .08)
    locator("Axis_Right", (1, 0, 0), owner, .08)
    locator("Anchor_Ground", (0, 0, 0), owner)
    locator("Anchor_ShelteredPocket", (-.34, -1.43, .11), owner)
    locator("Anchor_LitterPocket", (1.27, -1.46, .08), owner)
    locator("Anchor_TerracePerch", (2.18, -.27, 24.17), owner)
    locator("Anchor_NorthFork", (2.48, 6.6, 29.34), owner)
    for index, (name, spec) in enumerate(profile["roots"].items()):
        data = MeshData()
        buttress(data, spec, 48, .066, index)
        data.object("SourceRoot_" + name, [material], root_library).asset_mark()
        last = spec["section"][-1][0]
        point, _, crest, _, _ = root_section(spec, last)
        locator("Anchor_Buried_" + name, (point.x, point.y, crest), owner)


def hide(owner):
    owner.hide_viewport = owner.hide_render = True


def export_tree(directory):
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    audits = {}
    for owner_name, filename in ((ID, ID), ("ACCESSORIES", ID + "_Organs")):
        output = directory / (filename + ".fbx")
        if output.exists():
            raise FileExistsError(f"Export into a fresh staging directory: {output}")
        owner = bpy.data.collections[owner_name]
        visibility = [(group, group.hide_viewport) for group in [owner, *owner.children_recursive]]
        meshes = {}
        try:
            for group, _ in visibility:
                group.hide_viewport = False
            bpy.context.view_layer.update()
            bpy.ops.object.select_all(action="DESELECT")
            for obj in owner.all_objects:
                obj.select_set(True)
                if obj.type != "MESH":
                    continue
                mesh = obj.data
                mesh.calc_loop_triangles()
                triangles = len(mesh.loop_triangles)
                degenerate = sum(t.area < 1e-13 for t in mesh.loop_triangles)
                if not triangles or not mesh.uv_layers or degenerate:
                    raise ValueError(f"Invalid exported mesh {obj.name}: {triangles} triangles, {degenerate} degenerate")
                meshes[obj.name] = {
                    "triangles": triangles,
                    "vertices": len(mesh.vertices),
                    "uv_channels": len(mesh.uv_layers),
                    "degenerate_triangles": degenerate,
                    "wind": "Wind" in mesh.color_attributes,
                    "materials": [mat.name for mat in mesh.materials],
                }
            bpy.ops.export_scene.fbx(filepath=str(output), use_selection=True, object_types={"EMPTY", "MESH", "ARMATURE"},
                                     axis_forward="-Z", axis_up="Y", global_scale=1., mesh_smooth_type="OFF",
                                     use_mesh_modifiers=True, use_tspace=False, bake_anim=False, add_leaf_bones=False,
                                     use_armature_deform_only=True, use_custom_props=True, use_triangles=True,
                                     path_mode="STRIP", colors_type="LINEAR")
        finally:
            for group, initial in visibility:
                group.hide_viewport = initial
        audits[filename] = meshes
    (directory / "MeshAudit.json").write_text(json.dumps(audits, indent=2) + "\n", encoding="utf-8")


def produce(profile, args):
    if args.output.exists() or args.assets.exists():
        raise FileExistsError("Choose fresh staging destinations for the editable source and export")
    assets = args.assets.resolve()
    textures, source_textures = assets / "Textures", assets / "TextureSource"
    seed = profile["seed"]
    scene = review_stage(collection("REVIEW"))
    metric_reference(bpy.data.collections["REVIEW"])
    skeleton_axes = skeleton(profile)
    source_guides = collection("SOURCE_GUIDES")
    record_guide = make_guides(source_guides, skeleton_axes, profile["roots"])
    lod_root = collection(ID)
    lods = [collection("GAME_LOD" + str(index), lod_root) for index in range(3)]
    high = collection("HIGH_POLY")
    root_library = collection("ROOT_MODULES")
    editable_leaves = collection("FOLIAGE_MODULES")
    preview = collection("FOLIAGE_NODES")
    organs = collection("ACCESSORIES")
    specimen_stage = collection("Organ Review Stage", bpy.data.collections["REVIEW"])
    collision = collection("COLLISION", lod_root)
    season = collection("SEASONAL_MESHES", lod_root)
    habitat = collection("HABITATS", lod_root)

    print("Generate original bark, leaflet and organ maps", flush=True)
    leaf_color = maps(textures, source_textures, seed)
    materials = {"Bark": surface(textures, "Bark", "Bark", .75, .84),
                 "Organ": surface(textures, "Organ", "Organ", .71, .75),
                 "Habitat": surface(textures, "Habitat", "Habitat", .82, .58),
                 "Leaf": leaf_material(textures)}
    template_set = modules(editable_leaves, materials["Leaf"])
    card_uvs, card_coverage = leaf_card_atlas(template_set, leaf_color, textures)
    materials["Card"] = leaf_material(textures, True)
    organ_modules(organs, specimen_stage, materials["Organ"], template_set, materials["Leaf"], seed)

    print(f"Weld 7 buttresses, 2 bifurcations and {len(skeleton_axes) - 1} primary branches", flush=True)
    solid = fused_wood(profile, skeleton_axes, materials["Bark"], high, .033)
    print(f"Welded wood: {len(solid.data.vertices)} vertices. Sculpt the HD collar.", flush=True)
    high_wood = copy_mesh(solid, "Kapok_Wood_Sculpt_HD", high, 1.)
    sculpt_furrows(high_wood)
    print("Reduce three foliage-independent wood levels and fit the basal collider", flush=True)
    wood = wood_levels(solid, lods, (.219, .077, .027))
    root_and_scale(profile, solid, collision, root_library, materials["Bark"])
    basal_habitats(wood[0], habitat, materials["Habitat"], seed + 29)
    rig = rig_for(skeleton_axes, lod_root)
    for item in wood:
        skin(item, rig, skeleton_axes)

    all_places, counters = [], {}
    for sector, (bough, branches, shoots) in enumerate(crown_axes(profile, skeleton_axes, random.Random(seed + 177))):
        print(f"Build canopy sector {bough.name} ({len(shoots)} shoots)", flush=True)
        for branch in [*branches, *shoots]:
            record_guide("Guide_" + branch.name, branch.guides, branch.name.rsplit("_", 1)[0], branch.order,
                         branch.phase, "current" if branch.order >= 4 else "secondary", .18 * branch.order)
        placements = leaf_placements(shoots, profile, random.Random(seed + 107 * sector))
        all_places.extend(placements)
        counters[bough.name] = {"branches": len(branches), "shoots": len(shoots),
                                "palmate_3d_LOD0": sum(p.rank < .395 for p in placements),
                                "palmate_cards_LOD0": sum(p.rank >= .395 for p in placements),
                                "palmate_3d_LOD1": sum(p.rank < .14 for p in placements),
                                "palmate_cards_LOD1": sum(.14 <= p.rank < .86 for p in placements),
                                "palmate_cards_LOD2": sum(p.rank < .71 for p in placements)}
        for twigs, leaves in canopy_meshes(bough, branches, shoots, placements, template_set, card_uvs, lods, materials):
            skin(twigs, rig, skeleton_axes, sector)
            for leaf in leaves:
                skin(leaf, rig, skeleton_axes, sector, foliage=True)
        for fruit in reproductive_clusters(bough, shoots, materials, season, random.Random(seed + 8323 + sector)):
            skin(fruit, rig, skeleton_axes, sector)

    instance_preview(all_places, template_set, preview, editable_leaves)
    bpy.data.objects.remove(solid, do_unlink=True)
    for optional in [*lods[1:], source_guides, high, root_library, editable_leaves, preview, organs, season, collision, specimen_stage]:
        hide(optional)
    # The stage is visible to Cycles only when a named macro view calls it.
    specimen_stage.hide_viewport = False
    scene.camera = scene.objects["04-three-quarter"]
    scene["species"] = profile["species"]
    scene["generation_seed"] = seed
    scene["generator_version"] = profile["generator"]
    scene["wood_U_tile_nominal_m"] = 1.15
    scene["wood_V_tile_m"] = 1.30
    scene["wind_channels"] = "R height anchoring; G flexibility order; B sector phase; A leaflet rim flutter"
    scene["phenology"] = "Reference foliated. Reveal the corresponding seasonal mesh collection to inspect a bare stage."
    bpy.context.view_layer.update()
    audit = {
        "species": profile["species"],
        "seed": seed,
        "generator": profile["generator"],
        "blender": bpy.app.version_string,
        "site": "seasonal tropical lowland",
        "wood_uv_nominal_texels_per_m_xy": [round(2048 / 1.15), round(2048 / 1.30)],
        "leaflet_stations_m": [[float(value) for value in template.bounds] for template in template_set],
        "leaf_card_alpha_coverage_per_tile": card_coverage,
        "high_wood_faces": len(high_wood.data.polygons),
        "crown": counters,
        "bounds_m_xyz": [
            [min((corner[i] for obj in lods[0].objects for corner in obj.bound_box)) for i in range(3)],
            [max((corner[i] for obj in lods[0].objects for corner in obj.bound_box)) for i in range(3)]
        ],
        "root_guides": profile["roots"],
    }
    (assets / "GenerationAudit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    save_source(args.output)
    export_tree(assets)
    render_named(scene, args.views, args.renders, args.width, args.height, args.samples, args.light)
