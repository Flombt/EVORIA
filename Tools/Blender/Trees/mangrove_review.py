"""Repeatable studio and channel-bank views of the red mangrove."""

import math

import bpy
from mathutils import Vector

from mangrove_growth import ground_height
from oak_review import base_material, camera_at, configure_scene


VIEWS = {
    "01-front": ((0, -20, 7.10), (0, 0, 5.94), 13.75),
    "02-profile": ((20, 0, 7.10), (0, 0, 5.94), 13.75),
    "03-back": ((0, 20, 7.10), (0, 0, 5.94), 13.75),
    "04-top": ((0, 0, 25), (0, 0.02, 0), 13.1),
    "05-hero": ((9.2, -11.9, 3.52), (0, 0.10, 5.92), 39),
    "06-eye": ((-4.8, -7.1, 1.70), (-0.23, 0.1, 5.15), 23),
    "07-roots": ((5.0, -6.2, 1.49), (-0.08, 0, 1.56), 35),
    "08-under-crown": ((0.68, -2.9, 1.70), (-0.67, -0.07, 8.85), 28),
    "09-far": ((14, -26.6, 4.8), (0, 0, 5.9), 51),
    "10-bark": ((0.26, -0.58, 2.39), (-0.02, -0.07, 2.49), 50),
    "11-arch-join": ((-0.99, -1.53, 2.62), (-0.37, -0.30, 3.19), 67),
}

BLOCKOUT_VIEWS = ("01-front", "02-profile", "03-back", "04-top", "06-eye", "07-roots")


def collection(name, parent):
    result = bpy.data.collections.new(name)
    parent.children.link(result)
    return result


def station_mesh(collection_owner, station, material):
    coordinates = [-120.0, -32.0] + [i * 0.20 for i in range(-48, 49)] + [32.0, 120.0]
    n = len(coordinates)
    vertices = []
    for y in coordinates:
        for x in coordinates:
            vertices.append((x, y, ground_height(x, y, station)))
    faces = [(k, k+1, k+1+n, k+n) for j in range(n-1) for i in range(n-1) for k in (j*n+i,)]
    mesh = bpy.data.meshes.new("Substrate_" + station)
    mesh.from_pydata(vertices, [], faces, shade_flat=False)
    uv = mesh.uv_layers.new(name="SurfaceUV")
    for loop in mesh.loops:
        x, y, _ = vertices[loop.vertex_index]
        uv.data[loop.index].uv = (x * 0.48, y * 0.48)
    mesh.materials.append(material)
    obj = bpy.data.objects.new(mesh.name, mesh)
    collection_owner.objects.link(obj)
    return obj


def move_object(obj, owner):
    for source in list(obj.users_collection):
        source.objects.unlink(obj)
    owner.objects.link(obj)


def scale_reference(owner):
    plain = base_material("Review_Reference", (0.42, 0.37, 0.29))
    measure = base_material("Review_Measure", (0.72, 0.68, 0.56))
    x, y = 4.12, -0.67
    for i in range(17):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, 0.05 + i * 0.10))
        block = bpy.context.object
        block.name = f"Reference_1m70_mark_{i+1:02d}"
        block.scale = (0.069, 0.069, 0.1)
        block.data.materials.append(plain if i % 2 else measure)
        move_object(block, owner)


def setup_review(owner, neutral=True):
    scene = configure_scene(owner, studio=neutral)
    scene.cycles.use_denoising = True
    scene.cycles.transparent_max_bounces = 8
    cameras = {name: camera_at(name, spec, owner) for name, spec in VIEWS.items()}
    for camera in cameras.values():
        camera.data.clip_start = 0.008
    cameras["04-top"].data.type = "ORTHO"
    cameras["04-top"].data.ortho_scale = VIEWS["04-top"][2]
    scene.camera = cameras["05-hero"]
    return scene, cameras


def water_surface(owner, station_level):
    water = base_material("Review_ChannelWater", (0.30, 0.37, 0.30), 0.133)
    nodes = water.node_tree.nodes
    links = water.node_tree.links
    shader = nodes.get("Principled BSDF")
    shader.inputs["IOR"].default_value = 1.333
    shader.inputs["Transmission Weight"].default_value = 1.0
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 5.2
    noise.inputs["Detail"].default_value = 2.2
    mapping = nodes.new("ShaderNodeVectorMath")
    mapping.operation = "MULTIPLY"
    mapping.inputs[1].default_value = (0.65, 2.2, 1)
    coords = nodes.new("ShaderNodeTexCoord")
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.22
    bump.inputs["Distance"].default_value = 0.015
    links.new(coords.outputs["Object"], mapping.inputs[0])
    links.new(mapping.outputs["Vector"], noise.inputs["Vector"])
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    bpy.ops.mesh.primitive_plane_add(size=72, location=(0, 0, station_level))
    plane = bpy.context.object
    plane.name = "Review_WaterPlane"
    plane.data.materials.append(water)
    move_object(plane, owner)
    return plane


def local_camera(owner, name, target, offset, lens):
    return camera_at(name, (Vector(target) + Vector(offset), target, lens), owner)


def sun_from(scene, direction, color, energy, degrees):
    sun = scene.objects["Raking daylight"]
    sun.rotation_euler = (-Vector(direction)).to_track_quat("-Z", "Y").to_euler()
    sun.data.color = color
    sun.data.energy = energy
    sun.data.angle = math.radians(degrees)


def silt_material():
    material = base_material("Review_EstuarySilt", (0.11, 0.084, 0.057), 0.56)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes["Principled BSDF"]
    coordinates = nodes.new("ShaderNodeTexCoord")
    fields = nodes.new("ShaderNodeTexNoise")
    fields.inputs["Scale"].default_value = 2.8
    fields.inputs["Detail"].default_value = 4.0
    pigment = nodes.new("ShaderNodeValToRGB")
    pigment.color_ramp.elements[0].position = 0.16
    pigment.color_ramp.elements[0].color = (0.058, 0.046, 0.035, 1)
    pigment.color_ramp.elements[1].position = 0.84
    pigment.color_ramp.elements[1].color = (0.168, 0.133, 0.091, 1)
    silt = nodes.new("ShaderNodeTexNoise")
    silt.inputs["Scale"].default_value = 105.0
    silt.inputs["Detail"].default_value = 3.0
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.56
    bump.inputs["Distance"].default_value = 0.013
    links.new(coordinates.outputs["Object"], fields.inputs["Vector"])
    links.new(coordinates.outputs["Object"], silt.inputs["Vector"])
    links.new(fields.outputs["Fac"], pigment.inputs[0])
    links.new(pigment.outputs[0], shader.inputs["Base Color"])
    links.new(silt.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs[0], shader.inputs["Normal"])
    return material
