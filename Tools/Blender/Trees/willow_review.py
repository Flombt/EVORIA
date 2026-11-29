"""Metric review poses and isolated bank, slope and flat-ground sections."""

import math
import random

import bpy
from mathutils import Vector

from oak_geometry import MeshData
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from willow_growth import bank_height


VIEWS = {
    "01-front": ((0.55, -43, 10.1), (0.55, 0, 10.1), 23.6),
    "02-river": ((49, 0, 10.1), (0.55, 0, 10.1), 23.6),
    "03-rear": ((0.55, 42, 10.1), (0.55, 0, 10.1), 23.6),
    "04-top": ((0.54, 0, 48), (0.54, 0, 0), 19.8),
    "05-hero": ((20.9, -30.4, 6.5), (0.65, -0.2, 10.0), 49),
    "06-eye": ((6.5, -10.3, 1.70), (1.05, 0.35, 8.1), 21),
    "07-roots": ((4.85, 3.32, 1.13), (0.98, 0.32, -0.24), 41),
    "08-fracture": ((0.60, -1.17, 2.19), (0.145, -0.36, 2.02), 38),
    "09-bark": ((-0.40, -0.60, 1.18), (-0.27, -0.44, 1.22), 54),
    "10-fork": ((3.1, -7.3, 3.2), (1.0, 0.10, 5.1), 43),
    "11-limb": ((6.2, -4.1, 3.25), (4.85, -2.65, 4.57), 43),
    "12-30m": ((16.4, -25.3, 5.2), (0.7, 0.12, 10.3), 39),
}


def make_bank(mode, collection, material, span=60.0, count=160, station=False):
    data = MeshData()
    coordinates = [
        math.copysign((abs(2 * i / count - 1) ** 2.35) * span, 2 * i / count - 1)
        for i in range(count + 1)
    ]
    for y in coordinates:
        for x in coordinates:
            level = bank_height(x, y, mode)
            if station:
                edge = min(1.0, max(0.0, (max(abs(x), abs(y)) - 8.0) / (span - 8.0)))
                level += (-2.13 - level) * edge ** 2 * (3 - 2 * edge)
            data.vertices.append((x, y, level))
    for row in range(count):
        for col in range(count):
            v = row * (count + 1) + col
            corners = (v, v + 1, v + count + 2, v + count + 1)
            data.face(corners, [(data.vertices[index][0] / 1.8, data.vertices[index][1] / 1.8)
                                for index in corners])
    return data.object("WillowTerrain_" + mode, [material], collection)


def ground_material():
    material = base_material("Alluvial Silt", (0.120, 0.098, 0.070), 0.88)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    position = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 12.6
    noise.inputs["Detail"].default_value = 6.0
    links.new(position.outputs["Object"], noise.inputs["Vector"])
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.21
    ramp.color_ramp.elements[0].color = (0.034, 0.025, 0.014, 1)
    ramp.color_ramp.elements[1].position = 0.84
    ramp.color_ramp.elements[1].color = (0.20, 0.171, 0.121, 1)
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.65
    bump.inputs["Distance"].default_value = 0.025
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    shader = nodes.get("Principled BSDF")
    links.new(ramp.outputs["Color"], shader.inputs["Base Color"])
    links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    return material


def water_surface(collection, height):
    material = base_material("Willow Reference Water", (0.88, 0.94, 0.91), 0.058)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1.0
    shader.inputs["IOR"].default_value = 1.333
    position = nodes.new("ShaderNodeTexCoord")
    mapping = nodes.new("ShaderNodeVectorMath")
    mapping.operation = "MULTIPLY"
    mapping.inputs[1].default_value = (4.3, 0.95, 1.0)
    links.new(position.outputs["Object"], mapping.inputs[0])
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2.7
    noise.inputs["Detail"].default_value = 3.2
    links.new(mapping.outputs["Vector"], noise.inputs["Vector"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.038
    bump.inputs["Strength"].default_value = 0.27
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    data = MeshData()
    data.vertices = [(x, y, height) for x, y in ((0, -63), (72, -63), (72, 63), (0, 63))]
    data.face((0, 1, 2, 3), ((0, 0), (1, 0), (1, 1), (0, 1)))
    return data.object("WillowWaterline", [material], collection)


def reference_height(collection, material):
    data = MeshData()
    for index in range(17):
        x, y, z, r = -1.72, -0.9, 0.1 * index, 0.029
        data.vertices.extend((x + dx, y + dy, z + dz) for dx, dy, dz in
                             ((-r, -r, 0), (r, -r, 0), (r, -r, 0.1), (-r, -r, 0.1)))
        offset = 4 * index
        data.face(tuple(range(offset, offset + 4)), ((0, 0), (1, 0), (1, 1), (0, 1)), index % 2)
    return data.object("SightHeight_1m70", material, collection, smooth=False)


def review_scene(collection, water_level, blockout=False):
    scene = configure_scene(collection, studio=blockout)
    if not blockout:
        lamp = scene.objects["Raking daylight"]
        lamp.rotation_euler = (-Vector((0.38, -0.70, 0.66))).to_track_quat("-Z", "Y").to_euler()
        lamp.data.angle = math.radians(5.5)
        scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.186
    scene.view_settings.look = "AgX - Medium High Contrast" if not blockout else "AgX - Medium Low Contrast"
    scene.cycles.transparent_max_bounces = 36
    scene.cycles.transmission_bounces = 7
    scene.cycles.max_bounces = 9
    cameras = {name: camera_at(name, setup, collection) for name, setup in VIEWS.items()}
    cameras["04-top"].data.type = "ORTHO"
    cameras["04-top"].data.ortho_scale = VIEWS["04-top"][2]
    if blockout:
        grade = base_material("Blockout floor", (0.25, 0.27, 0.28), 0.92)
        make_bank("flat", collection, grade, span=50, count=30)
        light = base_material("Scale light", (0.7, 0.66, 0.54))
        dark = base_material("Scale dark", (0.11, 0.11, 0.11))
        reference_height(collection, [light, dark])
    else:
        ground = ground_material()
        make_bank("bank", collection, ground)
        for mode in ("flat", "slope"):
            variant = make_bank(mode, collection, ground)
            variant.hide_render = variant.hide_viewport = True
        water_surface(collection, water_level)
    scene.camera = cameras["05-hero"]
    return scene, cameras


def render(scene, cameras, args):
    lamp = scene.objects["Raking daylight"]
    water = scene.objects.get("WillowWaterline")
    if water is not None:
        water.hide_render = args.terrain != "bank" or args.light == "neutral"
        if args.water_height is not None:
            water.location.z = args.water_height - water.data.vertices[0].co.z
        for mode in ("bank", "flat", "slope"):
            scene.objects["WillowTerrain_" + mode].hide_render = mode != args.terrain
    if args.light == "neutral":
        neutral_lighting(scene)
        scene.view_settings.look = "AgX - Medium Low Contrast"
    if args.light == "backlight":
        lamp.rotation_euler = (-Vector((0.46, 0.86, 0.40))).to_track_quat("-Z", "Y").to_euler()
        lamp.data.energy = 3.05
    if args.light == "moon":
        neutral_lighting(scene)
        background = scene.world.node_tree.nodes.get("Background")
        background.inputs["Color"].default_value = (0.085, 0.14, 0.24, 1.0)
        background.inputs["Strength"].default_value = 0.34
        lamp.data.color = (0.57, 0.72, 1.0)
        lamp.data.energy = 0.34
    render_views(scene, [cameras[name] for name in args.views], args.renders,
                 args.width, args.height, args.samples)
