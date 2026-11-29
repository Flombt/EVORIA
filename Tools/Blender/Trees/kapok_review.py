"""Controlled review cameras for the full tree, roots and real-scale specimens."""

import math
from pathlib import Path

import bpy
from mathutils import Vector

from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views


VIEWS = {
    "01-front": ((0, -105, 20.8), (0, 0, 20.8), 49),
    "02-profile": ((105, 0, 20.8), (0, 0, 20.8), 49),
    "03-rear": ((0, 105, 20.8), (0, 0, 20.8), 49),
    "04-three-quarter": ((36, -53, 6.4), (0, 0, 20.0), 40),
    "05-human-scale": ((4.9, -10.5, 1.70), (0, -0.1, 4.38), 19),
    "06-overhead": ((-0.04, -0.15, 106), (0, 0, 0), 34),
    "07-collet-2m": ((-0.20, -4.75, 1.62), (-0.18, -2.78, 1.17), 26),
    "08-bark-50cm": ((1.01, -0.95, 2.86), (0.54, -0.57, 2.87), 36),
    "09-bow-30m": ((9.05, -28.72, 1.70), (0, 0, 24), 26),
    "10-leaf-upper": ((58.69, -0.62, 1.69), (58.99, 0.09, 1.29), 42),
    "11-leaf-under": ((59.13, -0.38, 0.92), (58.96, 0.01, 1.27), 32),
    "12-kapok-20cm": ((62.07, -0.249, 1.34), (62.0, -0.014, 1.30), 30),
    "13-flower": ((61.30, -0.195, 1.455), (61.316, 0.02, 1.293), 58),
    "14-forks": ((16.4, -13.3, 27.43), (2.1, 0.5, 28.45), 33),
    "15-pendant-capsule": ((61.72, -0.26, 1.50), (61.72, 0, 1.27), 33),
    "16-under-canopy": ((-3.3, -8.9, 1.70), (-.33, 0, 29.0), 20),
}


def ground(collection, blockout=False):
    name = "KapokReviewGround"
    # The plane is only for material and contact review. It never enters the FBX.
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(-125, -125, 0), (125, -125, 0), (125, 125, 0), (-125, 125, 0)], [], [(0, 1, 2, 3)])
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    material = base_material("Review loam", (.175, .163, .124) if blockout else (.128, .109, .074), .92)
    mesh.materials.append(material)
    if not blockout:
        stage_textures = Path(__file__).resolve().parents[3] / "Assets/_Project/Environment/Trees/Textures"
        maps = [stage_textures / f"T_Lab_Ground_{item}" for item in ("BaseColor.jpg", "Normal.png", "Mask.png")]
        if all(path.is_file() and path.stat().st_size > 256 for path in maps):
            from kapok_materials import texture

            uv = mesh.uv_layers.new(name="GroundUV")
            uv.uv.foreach_set("vector", [value / 2.3 for index in mesh.polygons[0].vertices
                                         for value in mesh.vertices[index].co.xy])
            nodes, links = material.node_tree.nodes, material.node_tree.links
            bsdf = nodes.get("Principled BSDF")
            links.new(texture(material, maps[0]).outputs["Color"], bsdf.inputs["Base Color"])
            normal = nodes.new("ShaderNodeNormalMap")
            normal.inputs["Strength"].default_value = .73
            links.new(texture(material, maps[1], True).outputs["Color"], normal.inputs["Color"])
            links.new(normal.outputs["Normal"], bsdf.inputs["Normal"])
            roughness = nodes.new("ShaderNodeMath")
            roughness.operation = "SUBTRACT"
            roughness.inputs[0].default_value = 1.
            links.new(texture(material, maps[2], True).outputs["Alpha"], roughness.inputs[1])
            links.new(roughness.outputs[0], bsdf.inputs["Roughness"])
            return obj
        nodes, links = material.node_tree.nodes, material.node_tree.links
        noise = nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 5.5
        noise.inputs["Detail"].default_value = 5.0
        links.new(nodes.new("ShaderNodeTexCoord").outputs["Object"], noise.inputs["Vector"])
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = .18
        ramp.color_ramp.elements[0].color = (.037, .024, .014, 1)
        ramp.color_ramp.elements[1].position = .83
        ramp.color_ramp.elements[1].color = (.202, .160, .101, 1)
        links.new(noise.outputs["Fac"], ramp.inputs[0])
        links.new(ramp.outputs["Color"], nodes.get("Principled BSDF").inputs["Base Color"])
        bumps = nodes.new("ShaderNodeBump")
        bumps.inputs["Strength"].default_value = .38
        bumps.inputs["Distance"].default_value = .073
        links.new(noise.outputs["Fac"], bumps.inputs["Height"])
        links.new(bumps.outputs["Normal"], nodes.get("Principled BSDF").inputs["Normal"])
    return obj


def review_stage(owner, blockout=False):
    scene = configure_scene(owner, studio=blockout)
    scene.cycles.transparent_max_bounces = 8
    scene.cycles.diffuse_bounces = 4
    scene.view_settings.look = "AgX - Medium High Contrast" if not blockout else "AgX - Medium Low Contrast"
    key = scene.objects["Raking daylight"]
    key.rotation_euler = Vector((-.46, .83, -.78)).to_track_quat("-Z", "Y").to_euler()
    key.data.energy = 2.25 if not blockout else 1.8
    key.data.color = (1.0, .928, .835) if not blockout else (1, 1, 1)
    ground(owner, blockout)
    for name, spec in VIEWS.items():
        camera = camera_at(name, spec, owner)
        camera.data.clip_end = 360
        if name == "06-overhead":
            camera.data.type = "ORTHO"
            camera.data.ortho_scale = spec[2]
        if name in {"10-leaf-upper", "11-leaf-under", "12-kapok-20cm", "13-flower", "15-pendant-capsule"}:
            camera.data.clip_start = .015
    return scene


def metric_reference(collection):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-2.55, -3.85, .85))
    obj = bpy.context.object
    obj.name = "Scale_1_70m"
    obj.dimensions = (.065, .065, 1.7)
    for owner in list(obj.users_collection):
        owner.objects.unlink(obj)
    collection.objects.link(obj)
    obj.data.materials.append(base_material("Scale reference", (.66, .69, .65), .56))
    return obj


def render_named(scene, names, output, width, height, samples, light):
    if not names:
        return
    if light == "neutral":
        neutral_lighting(scene)
    elif light == "raking":
        lamp = scene.objects["Raking daylight"]
        lamp.rotation_euler = Vector((-.85, .38, -.26)).to_track_quat("-Z", "Y").to_euler()
        lamp.data.angle = math.radians(3)
    # Portrait composition for the giant, landscape for the root and organ studies.
    portrait = {"01-front", "02-profile", "03-rear", "04-three-quarter", "09-bow-30m", "16-under-canopy"}
    isolate = {"10-leaf-upper", "11-leaf-under", "12-kapok-20cm", "13-flower", "15-pendant-capsule"}
    scale = scene.objects.get("Scale_1_70m")
    specimens = bpy.data.collections.get("Organ Review Stage")
    tree = bpy.data.collections.get("TREE_KAPOK_HERO_01")
    initially_hidden = tree.hide_render if tree else False
    try:
        for name in names:
            if scale:
                scale.hide_render = name in isolate or name in {"08-bark-50cm", "14-forks"}
            if specimens:
                specimens.hide_render = name not in isolate
            if tree:
                tree.hide_render = initially_hidden or name in isolate
            render_views(scene, [scene.objects[name]], output, height if name in portrait else width,
                         width if name in portrait else height, samples)
    finally:
        if tree:
            tree.hide_render = initially_hidden
        if specimens:
            specimens.hide_render = True
