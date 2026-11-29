"""Repeatable Blender cameras and lighting for the tree workshop."""

import math

import bpy
from mathutils import Vector


VIEWS = {
    "01-front": ((0, -39, 14.4), (0, 0, 10.65), 31),
    "02-profile": ((40, 0, 14.5), (0, 0, 10.65), 30),
    "03-rear": ((0, 40, 14.4), (0, 0, 10.65), 31),
    "04-three-quarter": ((30, -34, 8.7), (0, 0, 10.7), 49),
    "05-under-canopy": ((2.7, -5.7, 1.65), (-1.8, 1.5, 9.3), 18),
    "06-trunk": ((2.4, -6.8, 1.8), (-0.18, -0.35, 2.38), 36),
    "07-roots": ((-4.55, -4.2, 1.63), (-1.08, -1.0, 0.34), 39),
    "08-hollow": ((0.90, -3.18, 1.58), (-0.08, -0.90, 1.25), 49),
    "09-branches": ((2.7, -13.1, 3.4), (1.03, -0.55, 6.8), 38),
}


def base_material(name, color, roughness=0.7):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1)
    material.use_nodes = True
    bsdf = material.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    return material


def camera_at(name, spec, collection):
    eye, target, optics = spec
    data = bpy.data.cameras.new(name)
    camera = bpy.data.objects.new(name, data)
    collection.objects.link(camera)
    camera.location = eye
    camera.rotation_euler = (Vector(target) - camera.location).to_track_quat("-Z", "Y").to_euler()
    if name[:2] in {"01", "02", "03"}:
        data.type = "ORTHO"
        data.ortho_scale = optics
    else:
        data.lens = optics
    data.clip_start = 0.028
    data.clip_end = 250
    return camera


def configure_scene(collection, studio=True):
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 22
    scene.cycles.use_denoising = True
    scene.cycles.adaptive_threshold = 0.035
    scene.cycles.max_bounces = 7
    scene.cycles.transparent_max_bounces = 16
    scene.view_settings.view_transform = "AgX"
    scene.world = bpy.data.worlds.new("Neutral sky" if studio else "Late afternoon sky")
    scene.world.use_nodes = True
    nodes = scene.world.node_tree.nodes
    world = nodes.get("Background")
    world.inputs["Color"].default_value = (0.34, 0.40, 0.46, 1)
    world.inputs["Strength"].default_value = 0.52 if studio else 0.43
    if not studio:
        # Use a real sky distribution with the disc off. The sun lamp supplies direct lighting.
        sky = nodes.new("ShaderNodeTexSky")
        sky.sky_type = "MULTIPLE_SCATTERING"
        sky.sun_disc = False
        sky.sun_elevation = math.radians(32)
        sky.sun_rotation = math.radians(217)
        sky.altitude = 185
        scene.world.node_tree.links.new(sky.outputs["Color"], world.inputs["Color"])
        world.inputs["Strength"].default_value = 0.155

    light_data = bpy.data.lights.new("Raking daylight", "SUN")
    light_data.energy = 1.8 if studio else 2.6
    light_data.angle = math.radians(12.0 if studio else 4.0)
    if not studio:
        light_data.color = (1, 0.854, 0.696)
    light = bpy.data.objects.new(light_data.name, light_data)
    collection.objects.link(light)
    sunward = Vector((-0.55, -0.73, 0.70 if studio else 0.55))
    light.rotation_euler = (-sunward).to_track_quat("-Z", "Y").to_euler()
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    return scene


def select_cycles_device(scene):
    scene.cycles.device = "CPU"
    try:
        preferences = bpy.context.preferences.addons["cycles"].preferences
        preferences.compute_device_type = "OPTIX"
        preferences.refresh_devices()
        cards = [device for device in preferences.devices if device.type == "OPTIX"]
        if cards:
            for device in preferences.devices:
                device.use = device in cards
            scene.cycles.device = "GPU"
            print(f"Cycles devices: {[device.name for device in cards]}", flush=True)
    except (RuntimeError, TypeError) as error:
        print(f"OptiX unavailable: {error}", flush=True)


def neutral_lighting(scene):
    background = scene.world.node_tree.nodes.get("Background")
    for link in list(background.inputs["Color"].links):
        scene.world.node_tree.links.remove(link)
    background.inputs["Color"].default_value = (0.32, 0.36, 0.39, 1)
    background.inputs["Strength"].default_value = 0.47
    lamp = scene.objects.get("Raking daylight")
    if lamp is not None:
        lamp.data.color = (1, 1, 1)
        lamp.data.energy = 1.65
        lamp.data.angle = math.radians(11)


def render_views(scene, cameras, directory, width, height, samples):
    directory = directory.resolve()
    directory.mkdir(exist_ok=True, parents=True)
    select_cycles_device(scene)
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.cycles.samples = samples
    for camera in cameras:
        scene.camera = camera
        scene.render.filepath = str(directory / f"{camera.name}.png")
        print(f"Render {camera.name} to {scene.render.filepath}", flush=True)
        bpy.ops.render.render(write_still=True, scene=scene.name)
