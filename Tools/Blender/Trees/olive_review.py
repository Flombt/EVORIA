"""Repeatable scale, bark, foliage and terrain views for the veteran olive."""

import math

import bpy

from oak_geometry import MeshData
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection


VIEWS = {
    "01-front": ((0, -16, 4.0), (0, 0, 3.92), 13.2),
    "02-profile": ((16, 0, 4.0), (0, 0, 3.92), 13.2),
    "03-rear": ((0, 16, 4.0), (0, 0, 3.92), 13.2),
    "04-top": ((0, 0, 19), (0, 0, 0), 13.3),
    "05-daylight": ((-6.9, -12.3, 2.95), (0.12, 0, 3.45), 38),
    "06-under-canopy": ((1.35, -3.1, 1.70), (0.22, 0.24, 4.56), 21),
    "07-collet": ((-2.88, -3.08, 0.95), (-0.48, -0.24, 0.54), 37),
    "08-hollow": ((-0.63, -2.05, 1.25), (-0.25, -0.35, 1.00), 49),
    "09-trunk": ((1.46, -4.25, 1.66), (0.06, 0.0, 1.31), 41),
    "10-far": ((8.3, -28.7, 3.65), (0, 0, 3.9), 73),
}


def terrain_height(x, y, station):
    if station == "Flat":
        return 0.0
    if station == "Slope":
        return 0.075 * x + 0.038 * y + 0.031 * math.sin(1.5 * x - 0.9 * y)
    shoulder = 0.028 * math.sin(x * 1.12 + y * 0.82) + 0.025 * math.sin(y * 1.47 - x * 0.64)
    pocket = 0.087 * math.exp(-((x + 1.35) / 0.91) ** 2 - ((y + 0.62) / 0.66) ** 2)
    return shoulder - pocket


def ground(owner, neutral, station="Limestone"):
    material = base_material("Dry Mediterranean Soil", (0.21, 0.158, 0.107), 0.93)
    if not neutral:
        nodes = material.node_tree.nodes
        links = material.node_tree.links
        coordinates = nodes.new("ShaderNodeTexCoord")
        broad = nodes.new("ShaderNodeTexNoise")
        broad.inputs["Scale"].default_value = 1.7
        broad.inputs["Detail"].default_value = 4
        links.new(coordinates.outputs["Object"], broad.inputs["Vector"])
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.22
        ramp.color_ramp.elements[0].color = (0.096, 0.066, 0.040, 1)
        ramp.color_ramp.elements[1].position = 0.78
        ramp.color_ramp.elements[1].color = (0.385, 0.285, 0.174, 1)
        links.new(broad.outputs["Fac"], ramp.inputs["Fac"])
        bsdf = nodes.get("Principled BSDF")
        links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
        grit = nodes.new("ShaderNodeTexNoise")
        grit.inputs["Scale"].default_value = 105
        grit.inputs["Detail"].default_value = 2.6
        links.new(coordinates.outputs["Object"], grit.inputs["Vector"])
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.59
        bump.inputs["Distance"].default_value = 0.016
        links.new(grit.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    mesh = MeshData()
    count = 145
    positions = [86 * (0.04 * u + 0.96 * u ** 3) for u in (i / (count - 1) * 2 - 1 for i in range(count))]
    for y in positions:
        for x in positions:
            mesh.vertices.append((x, y, terrain_height(x, y, station)))
    for iy in range(count - 1):
        for ix in range(count - 1):
            start = iy * count + ix
            face = (start, start + 1, start + count + 1, start + count)
            mesh.face(face, [(mesh.vertices[i][0], mesh.vertices[i][1]) for i in face])
    return mesh.object(f"TrialGround_{station}", [material], owner)


def setup_review(neutral=False):
    review = collection("REVIEW")
    scene = configure_scene(review, studio=neutral)
    scene.name = "Ancient Olive | Tree Laboratory"
    grounds = {}
    for station in ("Limestone", "Flat", "Slope"):
        owner = collection(station + " contact study", review)
        grounds[station] = ground(owner, neutral, station)
        owner.hide_render = owner.hide_viewport = station != "Limestone"
    cameras = {name: camera_at(name, pose, review) for name, pose in VIEWS.items()}
    top = cameras["04-top"]
    top.rotation_euler = (0, 0, 0)
    top.data.type, top.data.ortho_scale = "ORTHO", 13.3
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-2.2, -1.18, 0.85))
    marker = bpy.context.object
    marker.name = "HumanScale_1m70"
    marker.scale = (0.19, 0.19, 1.70)
    marker.users_collection[0].objects.unlink(marker)
    review.objects.link(marker)
    marker.data.materials.append(base_material("Measurement Neutral", (0.22, 0.27, 0.30)))
    marker.hide_render = marker.hide_viewport = not neutral
    scene.camera = cameras["05-daylight"]
    scene.render.resolution_x, scene.render.resolution_y = 1450, 1160
    return scene, review, cameras


def capture(scene, cameras, args):
    if args.neutral:
        neutral_lighting(scene)
    if args.station != "Limestone":
        bpy.data.collections["Limestone contact study"].hide_render = True
        bpy.data.collections[f"{args.station} contact study"].hide_render = False
    names = args.views or [name for name in cameras if name != "04-top"]
    render_views(scene, [cameras[name] for name in names], args.renders, args.width, args.height, args.samples)
