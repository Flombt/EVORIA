"""Repeatable optics and terrain for the larch reviews."""

import math

import bpy
from mathutils import Vector

from oak_geometry import MeshData
from oak_materials import material_pbr
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, select_cycles_device


VIEWS = {
    "01-front": ((0, -57, 18.5), (0, 0, 14.0), 32),
    "02-profile": ((55, 0, 18.5), (0, 0, 14.0), 32),
    "03-rear": ((0, 57, 18.5), (0, 0, 14.0), 32),
    "04-hero": ((-28, -42, 6.5), (0.26, 0, 14.3), 51),
    "05-canopy": ((-2.5, -5.3, 1.70), (1.9, 0.0, 10.5), 24),
    "06-collar": ((-1.75, -2.35, 1.05), (-0.39, -0.30, 0.28), 44),
    "07-bark": ((0.15, -0.59, 1.25), (0.10, -0.31, 1.29), 44),
    "11-winter": ((-28, -42, 6.5), (0.26, 0, 14.3), 51),
    "12-top": ((0, 0, 50), (0, 0, 0), 15.5),
    "13-ten-metres": ((-4, -9.16, 1.70), (0, 0, 4.9), 33),
    "14-thirty-metres": ((-14, -26.5, 4.8), (0, 0, 13.8), 30),
}


def collection(name, parent=None):
    result = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(result)
    return result


def terrain_height(x, y, condition="slope"):
    if condition == "flat":
        return 0.0
    hollow = -0.125 * math.exp(-((x + 0.95) / 0.88) ** 2 - ((y + 0.55) / 0.72) ** 2)
    slope = (0.092 * x + 0.062 * y) * math.exp(-0.022 * (x * x + y * y))
    hills = 0.048 * math.sin(1.52 * x + 0.74 * y) * math.sin(1.05 * y + 0.7)
    amplitude = 0.12 if condition == "stones" else 0.027
    stone = amplitude * math.exp(-((x - 0.70) / 0.38) ** 2 - ((y + 0.8) / 0.46) ** 2)
    origin = -0.125 * math.exp(-(0.95 / 0.88) ** 2 - (0.55 / 0.72) ** 2)
    return slope + hollow + hills + stone - origin


def ground(collection, condition, scan=None, pad_edge=False):
    material = base_material("Laboratory gravel and duff", (0.115, 0.091, 0.059), 0.89)
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 4
    noise.inputs["Detail"].default_value = 5.0
    coordinates = nodes.new("ShaderNodeTexCoord")
    links.new(coordinates.outputs["Object"], noise.inputs["Vector"])
    ramp = nodes.new("ShaderNodeValToRGB")
    colors = ramp.color_ramp.elements
    colors[0].position, colors[0].color = 0.22, (0.042, 0.030, 0.019, 1)
    colors[1].position, colors[1].color = 0.79, (0.20, 0.161, 0.105, 1)
    colors.new(0.52).color = (0.091, 0.069, 0.037, 1)
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    small = nodes.new("ShaderNodeTexNoise")
    small.inputs["Scale"].default_value = 72
    small.inputs["Detail"].default_value = 2
    links.new(coordinates.outputs["Object"], small.inputs["Vector"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.021
    bump.inputs["Strength"].default_value = 0.52
    links.new(small.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    if scan is not None and (scan / "T_Lab_Ground_Normal.png").exists():
        material = material_pbr("Ground", "Lab_Ground", scan, normal_scale=0.64)
    mesh = MeshData()
    cells = 84
    extent = 28 if pad_edge else 118
    grid = [extent * math.copysign(abs((i - cells / 2) / (cells / 2)) ** 2.15, i - cells / 2)
            for i in range(cells + 1)]
    for y in grid:
        for x in grid:
            t = max(0.0, min(1.0, (math.hypot(x, y) - 13.0) / 14.0)) if pad_edge else 0.0
            mesh.vertices.append((x, y, terrain_height(x, y, condition) - 0.88 * t * t * (3 - 2 * t)))
    for j in range(cells):
        for i in range(cells):
            a = j * (cells + 1) + i
            indices = (a, a + 1, a + cells + 2, a + cells + 1)
            mesh.face(indices, tuple((mesh.vertices[index][0] / 2.3, mesh.vertices[index][1] / 2.3)
                                    for index in indices))
    result = mesh.object("Terrain · " + condition, [material], collection)
    return result


def marker(collection):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(1.4, -0.9, 0.85))
    item = bpy.context.object
    item.name = "Eye height marker 1.70 m"
    item.scale = (0.26, 0.18, 1.70)
    item.data.materials.append(base_material("Metric marker", (0.58, 0.32, 0.10), 0.75))
    for owner in list(item.users_collection):
        owner.objects.unlink(item)
    collection.objects.link(item)
    return item


def setup(collection, studio, shoot=None):
    scene = configure_scene(collection, studio=studio)
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 1300
    scene.view_settings.look = "AgX - Medium High Contrast"
    views = dict(VIEWS)
    if shoot is not None:
        p, tangent, _ = shoot.axis.at(0.46)
        side = tangent.cross(Vector((0, 0, 1))).normalized()
        views.update({
            "08-needles": (p + side * 0.22 + Vector((0, 0, 0.17)), p, 38),
            "09-underside": (p - side * 0.42 - Vector((0, 0, 0.30)), p, 43),
        })
        c, t, _ = shoot.axis.at(0.38)
        views["10-cones"] = (c + side * 0.18 + Vector((0, 0, 0.12)), c + Vector((0, 0, 0.02)), 52)
    for name, spec in views.items():
        cam = camera_at(name, spec, collection)
        if name == "12-top":
            cam.data.type = "ORTHO"
            cam.data.ortho_scale = spec[2]
        cam.data.clip_start = 0.009
    scene.camera = scene.objects["04-hero"]
    return scene


def render(scene, names, path, samples, resolution, neutral=False, cpu=False):
    if neutral:
        neutral_lighting(scene)
    if cpu:
        scene.cycles.device = "CPU"
    else:
        select_cycles_device(scene)
    path.mkdir(parents=True, exist_ok=True)
    scene.render.resolution_x = resolution
    scene.cycles.samples = samples
    foliage = bpy.data.collections.get("Needles LOD0")
    try:
        for name in names:
            if foliage is not None:
                foliage.hide_render = name == "11-winter"
            scene.render.resolution_y = round(resolution * (1.15 if name in
                {"01-front", "02-profile", "03-rear", "04-hero", "11-winter", "14-thirty-metres"} else 0.80))
            scene.camera = scene.objects[name]
            scene.render.filepath = str(path / f"{name}.png")
            try:
                bpy.ops.render.render(write_still=True)
            except RuntimeError:
                if scene.cycles.device != "GPU":
                    raise
                print("Cycles GPU failed; retrying the view on CPU", flush=True)
                scene.cycles.device = "CPU"
                bpy.ops.render.render(write_still=True)
    finally:
        if foliage is not None:
            foliage.hide_render = False
