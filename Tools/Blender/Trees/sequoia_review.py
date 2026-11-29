"""Blender lighting and fixed review poses for the giant sequoia."""

import math

import bpy
from mathutils import Vector

from oak_geometry import MeshData
from oak_review import base_material, configure_scene, select_cycles_device

from sequoia_geometry import ground_height


# Coordinates are in Blender metres. Focal values are millimetres or ortho width.
VIEWS = {
    "01-front": ((0, -112, 34.5), (0, 0, 31.5), 72, "ORTHO", (720, 900)),
    "02-rear": ((0, 116, 34.5), (0, 0, 31.5), 72, "ORTHO", (720, 900)),
    "03-profile": ((116, 0, 34.5), (0, 0, 31.5), 72, "ORTHO", (720, 900)),
    "04-top": ((-0.22, 0.2, 105), (0, 0, 33), 36, "ORTHO", (820, 820)),
    "05-eye": ((-12.8, -27.3, 1.70), (0, 0, 20.9), 21, "PERSP", (800, 1000)),
    "06-scale": ((-5.0, -10.0, 1.70), (0.4, -1.0, 2.4), 31, "PERSP", (960, 720)),
    "07-panorama": ((33, -145, 18), (0, 0, 32.4), 67, "PERSP", (900, 1100)),
    "08-collet": ((-6.0, -6.1, 1.7), (-2.85, -2.21, 0.6), 32, "PERSP", (1100, 760)),
    "09-bark-50cm": ((-0.44, -2.91, 2.14), (-0.37, -2.39, 2.10), 42, "PERSP", (1000, 740)),
    "10-bark-20cm": ((-0.35, -2.72, 2.52), (-0.36, -2.48, 2.54), 45, "PERSP", (1000, 740)),
    "11-crown": ((6.3, -26.5, 24), (-0.75, 1.55, 44.0), 52, "PERSP", (1100, 800)),
    "12-foliage-upper": ((10.10, 17.62, 2.71), (10.0, 18.0, 2.37), 52, "PERSP", (1100, 760)),
    "13-foliage-under": ((10.12, 17.68, 2.12), (10.0, 18.0, 2.36), 51, "PERSP", (1100, 760)),
    "14-cones-and-seeds": ((-0.09, 18.14, 2.62), (0.014, 18.34, 2.32), 46, "PERSP", (1100, 760)),
    "15-flat": ((-29.1, 20.7, 12.7), (-23.8, 26.0, 11.6), 36, "PERSP", (1050, 740)),
    "16-slope": ((-6.1, 20.7, 12.7), (-0.8, 26.0, 11.6), 36, "PERSP", (1050, 740)),
    "17-granite": ((16.9, 20.7, 12.7), (22.2, 26.0, 11.6), 36, "PERSP", (1050, 740)),
}

DEFAULT_STATION_VIEWS = {"Flat": "15-flat", "Slope": "16-slope", "GraniticLitter": "17-granite"}


def camera_objects(owner):
    cameras = {}
    for name, (eye, look, value, mode, _) in VIEWS.items():
        data = bpy.data.cameras.new(name)
        data.type = mode
        if mode == "ORTHO":
            data.ortho_scale = value
        else:
            data.lens = value
        data.clip_start = 0.018
        data.clip_end = 650
        obj = bpy.data.objects.new(name, data)
        owner.objects.link(obj)
        obj.location = eye
        obj.rotation_euler = (Vector(look) - obj.location).to_track_quat("-Z", "Y").to_euler()
        cameras[name] = obj
    return cameras


def ground(owner, material, station="Flat", name="ReviewGround", center=(0, 0), reach=210):
    n = 89 if reach < 10 else 121
    data = MeshData()
    for i in range(n):
        for j in range(n):
            x = center[0] + (i / (n - 1) - 0.5) * 2 * reach
            y = center[1] + (j / (n - 1) - 0.5) * 2 * reach
            z = ground_height(x - center[0], y - center[1], station) if reach < 10 else 0
            data.vertices.append((x, y, z))
    for i in range(n - 1):
        for j in range(n - 1):
            a = i * n + j
            indices = (a, a + n, a + n + 1, a + 1)
            data.face(indices, [(data.vertices[k][0], data.vertices[k][1]) for k in indices])
    return data.object(name, [material], owner)


def human(owner):
    material = base_material("Review_1_70_m", (0.11, 0.14, 0.16))
    # Reference mannequin. The crown measurements use the geometric FBX standard separately.
    parts = (
        ((0.00, 0, 1.595), (0.09, 0.079, 0.105)),
        ((0.00, 0, 1.458), (0.045, 0.047, 0.075)),
        ((0.00, 0, 1.198), (0.173, 0.098, 0.29)),
        ((0.00, 0, 0.922), (0.134, 0.100, 0.132)),
        ((-0.08, 0, 0.66), (0.069, 0.066, 0.293)),
        ((0.08, 0, 0.66), (0.069, 0.066, 0.293)),
        ((-0.09, 0, 0.29), (0.052, 0.055, 0.260)),
        ((0.09, 0, 0.29), (0.052, 0.055, 0.260)),
        ((-0.09, -0.044, 0.044), (0.056, 0.106, 0.044)),
        ((0.09, -0.044, 0.044), (0.056, 0.106, 0.044)),
        ((-0.184, 0, 1.104), (0.060, 0.058, 0.218)),
        ((0.184, 0, 1.104), (0.060, 0.058, 0.218)),
        ((-0.196, 0, 0.858), (0.041, 0.049, 0.175)),
        ((0.196, 0, 0.858), (0.041, 0.049, 0.175)),
    )
    for index, ((x, y, z), size) in enumerate(parts):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, location=(x + 2.86, y - 3.56, z))
        part = bpy.context.object
        for collection in list(part.users_collection):
            collection.objects.unlink(part)
        owner.objects.link(part)
        part.name = f"Reference_1_70_m_{index:02d}"
        part.scale = size
        part.data.materials.append(material)
        part.data.polygons.foreach_set("use_smooth", [True] * len(part.data.polygons))


def setup(review, neutral=True):
    scene = configure_scene(review, studio=neutral)
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.cycles.max_bounces = 8
    scene.cycles.transparent_max_bounces = 28
    scene.cycles.diffuse_bounces = 4
    scene.render.image_settings.color_mode = "RGB"
    return scene, camera_objects(review)


def light(scene, outdoor):
    nodes = scene.world.node_tree.nodes
    background = nodes.get("Background")
    output = next(node for node in nodes if node.type == "OUTPUT_WORLD")
    links = scene.world.node_tree.links
    for existing in list(background.inputs["Color"].links):
        links.remove(existing)
    sun = scene.objects["Raking daylight"]
    if outdoor:
        sky = scene.world.node_tree.nodes.get("Sierra daylight distribution")
        if sky is None:
            sky = scene.world.node_tree.nodes.new("ShaderNodeTexSky")
            sky.name = "Sierra daylight distribution"
            sky.sky_type = "MULTIPLE_SCATTERING"
            sky.sun_disc = False
            sky.sun_elevation = math.radians(32)
            sky.sun_rotation = math.radians(250)
            sky.altitude = 1.9
            sky.air_density = 0.87
        links.new(sky.outputs["Color"], background.inputs["Color"])
        background.inputs["Strength"].default_value = 0.155
        merge = nodes.get("Camera background switch")
        if merge is None:
            camera_ray = nodes.new("ShaderNodeLightPath")
            canvas = nodes.new("ShaderNodeBackground")
            canvas.inputs["Color"].default_value = (0.32, 0.42, 0.54, 1)
            canvas.inputs["Strength"].default_value = 0.62
            merge = nodes.new("ShaderNodeMixShader")
            merge.name = "Camera background switch"
            links.new(camera_ray.outputs["Is Camera Ray"], merge.inputs[0])
            links.new(background.outputs[0], merge.inputs[1])
            links.new(canvas.outputs[0], merge.inputs[2])
        links.new(merge.outputs[0], output.inputs["Surface"])
        sunward = Vector((-0.77, -0.55, 0.45))
        sun.data.energy = 2.25
        sun.data.angle = math.radians(2.1)
        sun.data.color = (1.0, 0.89, 0.73)
    else:
        links.new(background.outputs[0], output.inputs["Surface"])
        background.inputs["Color"].default_value = (0.35, 0.41, 0.48, 1)
        background.inputs["Strength"].default_value = 0.56
        sunward = Vector((-0.55, -0.70, 0.58))
        sun.data.energy = 1.50
        sun.data.angle = math.radians(13)
        sun.data.color = (1, 1, 1)
    sun.rotation_euler = (-sunward).to_track_quat("-Z", "Y").to_euler()


def render(scene, cameras, output, names, samples, scale=100, suffix="", cpu=False):
    output.mkdir(parents=True, exist_ok=True)
    if cpu:
        scene.cycles.device = "CPU"
    else:
        select_cycles_device(scene)
    scene.cycles.samples = samples
    scene.render.resolution_percentage = scale
    study_lamp = scene.objects.get("MacroFill")
    for name in names:
        scene.camera = cameras[name]
        scene.render.resolution_x, scene.render.resolution_y = VIEWS[name][-1]
        if study_lamp is not None:
            study_lamp.hide_render = not name.startswith(("12-", "13-", "14-"))
        filepath = output / (name + suffix + ".png")
        scene.render.filepath = str(filepath)
        print(f"Render {name} -> {filepath}", flush=True)
        try:
            bpy.ops.render.render(write_still=True, scene=scene.name)
        except RuntimeError:
            if scene.cycles.device != "GPU":
                raise
            print("Review GPU unavailable. Retrying this view with Cycles CPU.", flush=True)
            scene.cycles.device = "CPU"
            bpy.ops.render.render(write_still=True, scene=scene.name)
