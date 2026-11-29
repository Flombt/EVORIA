"""Editable source assembly, scoped FBX export, and mesh QA for Banyan."""

import json
import shutil

import bpy
import numpy as np
from mathutils import Vector

from banyan_architecture import ground, lateral_axes, make_guides, scaffold
from banyan_foliage import canopy
from banyan_habitats import habitat, marker, trunk_bvh
from banyan_materials import PREFIX, make_textures, materials
from banyan_modules import source_shoot
from banyan_review import create_review, render
from banyan_rig import Rig, check_weight_sums
from banyan_wood import build_wood, collision_meshes


def collection(name, parent=None, hidden=False):
    result = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(result)
    result.hide_render = hidden
    result.hide_viewport = hidden
    return result


def geometry_stats(obj):
    mesh = obj.data
    mesh.calc_loop_triangles()
    areas = np.fromiter((t.area for t in mesh.loop_triangles), dtype=np.float32)
    if not len(areas):
        raise ValueError("No triangles in " + obj.name)
    bad = int(np.count_nonzero((areas <= 1.e-13) | ~np.isfinite(areas)))
    if bad or not mesh.uv_layers.active:
        raise ValueError(f"{obj.name}: {bad} degenerate triangles or no UV")
    return dict(vertices=len(mesh.vertices), triangles=len(areas), material_slots=len(mesh.materials),
                degenerate=bad, uv0=mesh.uv_layers.active.name,
                colors=mesh.color_attributes.get("Wind") is not None, invalid_weights=check_weight_sums(obj))


def fbx(path, collections):
    prior = bpy.context.view_layer.objects.active
    bpy.ops.object.select_all(action="DESELECT")
    states = [(c, c.hide_viewport) for c in collections]
    hidden = []
    selected = []
    try:
        for c, _ in states:
            c.hide_viewport = False
        bpy.context.view_layer.update()
        for c, _ in states:
            for o in c.objects:
                if o.type not in {"MESH", "EMPTY", "ARMATURE"}:
                    continue
                hidden.append((o, o.hide_get()))
                o.hide_set(False)
                o.select_set(True)
                selected.append(o)
        bpy.context.view_layer.objects.active = selected[0]
        options = dict(filepath=str(path), use_selection=True, object_types={"MESH", "EMPTY", "ARMATURE"},
                       axis_forward="-Z", axis_up="Y", apply_unit_scale=True,
                       apply_scale_options="FBX_SCALE_UNITS", use_mesh_modifiers=True, use_triangles=True,
                       mesh_smooth_type="OFF", use_tspace=False, use_armature_deform_only=True,
                       add_leaf_bones=False, bake_anim=False, path_mode="STRIP")
        if "colors_type" in bpy.ops.export_scene.fbx.get_rna_type().properties:
            options["colors_type"] = "LINEAR"
        if "prioritize_active_color" in bpy.ops.export_scene.fbx.get_rna_type().properties:
            options["prioritize_active_color"] = True
        bpy.ops.export_scene.fbx(**options)
    finally:
        for o, state in hidden:
            o.select_set(False)
            o.hide_set(state)
        for c, state in states:
            c.hide_viewport = state
        bpy.context.view_layer.objects.active = prior


def export(stage, profile):
    model_dir = stage / "Models"
    model_dir.mkdir()
    lods = [bpy.data.collections[f"LOD{i}"] for i in range(3)]
    parts = [*lods, bpy.data.collections["COLLISION"], bpy.data.collections["EXPORT"]]
    fbx(model_dir / (profile["id"] + ".fbx"), parts)
    fbx(model_dir / "Banyan_Accessories.fbx", [bpy.data.collections["ACCESSORIES"]])
    groups = {}
    for group in [*lods, bpy.data.collections["COLLISION"], bpy.data.collections["ACCESSORIES"]]:
        objects = {obj.name: geometry_stats(obj) for obj in group.objects if obj.type == "MESH"}
        fields = ("vertices", "triangles", "invalid_weights")
        groups[group.name] = {"totals": {f: sum(a[f] for a in objects.values()) for f in fields}, "meshes": objects}
    if any(g["totals"]["invalid_weights"] > 0 for g in groups.values()):
        raise ValueError("Blender source contains non-normalized skin weights")
    audit = {"id": profile["id"], "profile_version": profile["generator"], "blender": bpy.app.version_string, "units": "m",
             "lod_screen_heights": profile["lod_screen_heights"], "site": bpy.context.scene["Site"], "groups": groups}
    (stage / "MeshAudit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")


def inspect_footings(nodes, site):
    pillars, fine_roots, feet = {}, [], []
    for node in nodes.values():
        axis = node.axis
        bottom = axis.points[-1]
        contact = bottom.z - ground(bottom.x, bottom.y, site)
        if node.kind == "pillar" and not axis.name.endswith("Coalescing"):
            parent = nodes[node.parent].axis.at(node.station)[0]
            pillars[axis.name] = {"branch": node.parent, "distance_top_to_parent_axis_m": (axis.points[0] - parent).length,
                                  "burial_m": -contact}
        if node.kind == "ground":
            feet.append(contact)
        if node.kind == "aerial":
            fine_roots.append(min(p.z - r - ground(p.x, p.y, site) for p, r in zip(axis.points, axis.radii)))
    if min(fine_roots) <= .30 or max(feet) > -.16 or any(i["burial_m"] < .34 for i in pillars.values()):
        raise ValueError("Some exposed roots fail the site contact or clearance check")
    return dict(site=site, pillar_contacts=pillars, grounded_surface_roots=len(feet), burial_surface_min_m=-max(feet),
                ungrounded_aerial_roots=len(fine_roots), aerial_clearance_min_m=min(fine_roots))


def save_source(path):
    source_shoot(bpy.data.collections["FOLIAGE_MODULES"])
    for material in bpy.data.materials:
        if not material.name.startswith("M_Banyan_"):
            continue
        if any(role in material.name for role in ("Leaf", "Sprig", "Moss", "Fern")):
            material.diffuse_color = (.16, .31, .065, 1.)
        elif material.name.endswith(("Aerial", "Fig")):
            material.diffuse_color = (.27, .11, .05, 1.)
        else:
            material.diffuse_color = (.31, .28, .23, 1.)
    bpy.context.preferences.filepaths.save_version = 0
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                space = area.spaces.active
                space.region_3d.view_location = Vector((0, 0, 9))
                space.region_3d.view_distance = 38
                space.region_3d.view_rotation = Vector((-.55, .74, -.12)).to_track_quat("-Z", "Y")
                space.shading.color_type = 'MATERIAL'
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)


def build(profile, args, overrides):
    target, sources = args.stage / "Textures", args.stage / "SourceTextures"
    if args.maps:
        shutil.copytree(args.maps / "Textures", target)
        shutil.copytree(args.maps / "SourceTextures", sources)
    else:
        make_textures(target, sources, profile)
    mats = materials(target)
    nodes = scaffold(profile, args.site, overrides)
    levels = lateral_axes(profile, nodes, overrides)
    rig_model = Rig(profile, nodes, levels)
    guides = collection("SOURCE_GUIDES")
    make_guides(nodes, guides)
    guides.hide_viewport = guides.hide_render = True
    high = collection("HIGH_POLY")
    game = collection("GAME_LOD")
    lods = [collection(f"LOD{i}", game) for i in range(3)]
    foliage = collection("FOLIAGE_MODULES", hidden=True)
    root_modules = collection("ROOT_MODULES")
    # Surface-root graphs remain editable independently of the fusion.
    for obj in guides.objects:
        if obj["organ"] in ("ground", "pillar", "aerial"):
            root_modules.objects.link(obj)
    root_modules.hide_render = root_modules.hide_viewport = True
    access = collection("ACCESSORIES", hidden=True)
    collision = collection("COLLISION")
    exports = collection("EXPORT")
    review = collection("REVIEW")
    rig = rig_model.instantiate(exports)
    name = f"{PREFIX}Bark_Height.png"
    height = bpy.data.images.load(str(sources / name))
    height.colorspace_settings.name = "Non-Color"
    build_wood(nodes, levels, rig_model, rig, lods, mats, high, height)
    for zone in (high, *lods[1:]):
        zone.hide_render = zone.hide_viewport = True
    study, counts = canopy(profile, levels, rig_model, rig, lods, mats, foliage, access)
    bark = bpy.data.objects["Banyan_FusedWood_LOD0"]
    habitat(nodes, mats, bark, exports, lods[0])
    collision_meshes(nodes, collision, mats["bark"])
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(42, 37, .5))
    reference = bpy.context.object
    reference.name = "UnitReference_1m"
    reference.data.uv_layers.active.name = "SurfaceUV"
    reference.users_collection[0].objects.unlink(reference)
    collision.objects.link(reference)
    collision.hide_render = collision.hide_viewport = True
    result = inspect_footings(nodes, args.site)
    result.update(counts)
    result["wind_joint_count"] = len(rig_model.bones) - 1
    (args.stage / "AnatomyAudit.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    scene = create_review(review, args.site, study)
    bvh = trunk_bvh(bark)
    p, normal, _, _ = bvh.ray_cast(Vector((.43, -3, 1.72)), Vector((0, 1, 0)), 3)
    close = scene.objects["09-bark-20cm"]
    close.location = p + normal * .20 + Vector((.035, 0, .027))
    close.rotation_euler = (p - close.location).to_track_quat("-Z", "Y").to_euler()
    marker("Axis_Right", Vector((1, 0, 0)), exports)
    marker("Axis_Front", Vector((0, -1, 0)), exports)
    for key, name in (("Bark", "09-bark-20cm"), ("Figs", "12-figs-50cm"), ("Reverse", "13-leaf-underside"), ("Veins", "14-veins-20cm")):
        shot = scene.objects[name]
        marker(f"Review_{key}_Eye", shot.location, exports, .044)
        marker(f"Review_{key}_Look", shot.location + shot.rotation_euler.to_quaternion() @ Vector((0, 0, -1)), exports, .044)
    scene["Tree"] = profile["id"]
    scene["Site"] = args.site
    scene["Seed"] = profile["seed"]
    scene["Foliage"] = str(counts)
    for image in bpy.data.images:
        if image.name.startswith(PREFIX):
            image.pack()
            image.filepath = "//" + image.name
    save_source(args.stage / (profile["id"] + ".blend"))
    export(args.stage, profile)
    if args.renders:
        render(args.renders, args.views, args.width, args.height, args.samples, args.light)
