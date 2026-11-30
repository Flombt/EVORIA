"""Add an editable, isolated studio scene to a Blender model."""

import argparse
from math import isfinite
from pathlib import Path
import sys

import bpy
from mathutils import Vector


GEOMETRY = {"MESH", "CURVE", "SURFACE", "FONT", "META", "CURVES", "POINTCLOUD", "VOLUME"}


def subject_bounds(depsgraph):
    """Measure the evaluated subject, including instanced geometry."""
    for instance in depsgraph.object_instances:
        obj = instance.object
        if obj.type in GEOMETRY and instance.show_self and not obj.hide_render:
            for corner in obj.bound_box:
                yield instance.matrix_world @ Vector(corner)


def aim(obj, point):
    obj.rotation_euler = (point - obj.location).to_track_quat("-Z", "Y").to_euler()


def add_area(studio, name, center, span, offset, power, size):
    light = bpy.data.lights.new(name, type="AREA")
    light.shape = "DISK"
    light.energy = power * span ** 2
    light.size = size * span
    obj = bpy.data.objects.new(name, light)
    studio.objects.link(obj)
    obj.location = center + Vector(offset) * span
    aim(obj, center)


def add_ground(studio, center, span, floor_z):
    half = 20 * span
    corners = [
        (center.x + x * half, center.y + y * half, floor_z)
        for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))
    ]
    mesh = bpy.data.meshes.new("White studio ground")
    mesh.from_pydata(corners, [], [(0, 1, 2, 3)])
    mesh.update()
    ground = bpy.data.objects.new("White studio ground", mesh)
    studio.objects.link(ground)

    material = bpy.data.materials.new("Matte white")
    material.diffuse_color = (0.88, 0.88, 0.88, 1.0)
    material.use_nodes = True
    surface = material.node_tree.nodes.get("Principled BSDF")
    surface.inputs["Base Color"].default_value = material.diffuse_color
    surface.inputs["Roughness"].default_value = 0.9
    mesh.materials.append(material)


def frame_subject(scene, studio, points, center, span, size):
    # The reference fern is viewed high enough to see the base and the crown.
    toward_camera = Vector((1.8, -2.9, 1.83)).normalized()
    rotation = toward_camera.to_track_quat("Z", "Y")
    horizontal = rotation @ Vector((1, 0, 0))
    vertical = rotation @ Vector((0, 1, 0))
    xs = [(point - center).dot(horizontal) for point in points]
    ys = [(point - center).dot(vertical) for point in points]
    width, height = max(xs) - min(xs), max(ys) - min(ys)
    landscape = width >= height
    short_side = round(size * 3 / 4)
    scene.render.resolution_x = size if landscape else short_side
    scene.render.resolution_y = short_side if landscape else size
    aspect = scene.render.resolution_x / scene.render.resolution_y

    lens = bpy.data.cameras.new("Studio three-quarter")
    lens.type = "ORTHO"
    lens.sensor_fit = "HORIZONTAL"
    lens.ortho_scale = max(width, height * aspect) * 1.22
    lens.clip_start = max(0.000001, span * 0.002)
    lens.clip_end = span * 50
    camera = bpy.data.objects.new(lens.name, lens)
    studio.objects.link(camera)
    target = center + horizontal * ((min(xs) + max(xs)) / 2)
    target += vertical * ((min(ys) + max(ys)) / 2)
    camera.location = target + toward_camera * (2.8 * span)
    camera.rotation_mode = "QUATERNION"
    camera.rotation_quaternion = rotation
    scene.camera = camera


def create_studio(subject, *, size=1920, samples=64, floor_z=None):
    """Link the selected subject into its own presentation scene."""
    window = bpy.context.window
    if not window:
        raise RuntimeError("Open the source file with an active Blender window or in background mode.")
    if subject.hide_render or any(obj.type in {"LIGHT", "CAMERA"} for obj in subject.all_objects):
        raise ValueError("Select the renderable plant collection, with its geometry and rig.")

    source = window.scene
    scene = bpy.data.scenes.new("White Studio")
    scene.unit_settings.system = source.unit_settings.system
    scene.unit_settings.scale_length = source.unit_settings.scale_length
    scene.frame_start, scene.frame_end = source.frame_start, source.frame_end
    scene.collection.children.link(subject)
    window.scene = scene
    scene.frame_set(source.frame_current, subframe=source.frame_subframe)
    points = list(subject_bounds(bpy.context.evaluated_depsgraph_get()))
    if not points or not all(isfinite(value) for point in points for value in point):
        raise ValueError("The subject collection has no finite visible geometry.")
    low = Vector(tuple(min(point[i] for point in points) for i in range(3)))
    high = Vector(tuple(max(point[i] for point in points) for i in range(3)))
    span = max(high - low)
    if span <= 0:
        raise ValueError("The subject geometry has no measurable extent.")
    if floor_z is None:
        floor_z = low.z - span * 0.00005
    if not isfinite(floor_z) or floor_z >= high.z:
        raise ValueError("The studio ground must be below the top of the subject.")

    center = (low + high) / 2
    studio = bpy.data.collections.new("Studio Ground, Camera and Lights")
    scene.collection.children.link(studio)
    add_ground(studio, center, span, floor_z)
    add_area(studio, "Studio Key", center, span, (-1.0, -1.6, 2.2), 180, 1.9)
    add_area(studio, "Studio Fill", center, span, (1.5, -0.15, 1.1), 55, 1.4)
    add_area(studio, "Studio Rim", center, span, (0.3, 1.4, 1.7), 125, 1.25)
    frame_subject(scene, studio, points, center, span, size)

    world = bpy.data.worlds.new("White Studio Environment")
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    background.inputs["Strength"].default_value = 0.37
    scene.world = world
    scene.view_settings.view_transform = "AgX"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    editors = [area for area in window.screen.areas if area.type == "VIEW_3D"]
    if not editors:
        largest = max(window.screen.areas, key=lambda area: area.width * area.height)
        largest.type = "VIEW_3D"
        editors = [largest]
    for area in editors:
        view = area.spaces.active
        view.use_local_camera = False
        view.region_3d.view_perspective = "CAMERA"
        view.region_3d.view_camera_zoom = 0
        view.region_3d.view_camera_offset = (0, 0)
        view.overlay.show_overlays = False
        view.shading.type = "MATERIAL"
        view.shading.use_scene_lights = True
        view.shading.use_scene_world = True
    return scene


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collection", required=True, help="Name of the plant collection")
    parser.add_argument("--output", required=True, type=Path, help="Destination .blend file")
    parser.add_argument("--floor-z", type=float, help="Ground elevation in the source coordinates")
    parser.add_argument("--size", type=int, default=1920, help="Pixels on the longest side")
    parser.add_argument("--samples", type=int, default=64)
    parser.add_argument("--render", action="store_true", help="Render a PNG next to the saved source")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    destination = args.output.resolve()
    if destination.suffix.lower() != ".blend" or destination == Path(bpy.data.filepath).resolve():
        parser.error("--output must be a .blend file distinct from the open source")
    if args.size <= 0 or args.samples <= 0:
        parser.error("--size and --samples must be positive")
    subject = bpy.data.collections.get(args.collection)
    if subject is None:
        parser.error(f"collection not found: {args.collection}")
    scene = create_studio(subject, size=args.size, samples=args.samples, floor_z=args.floor_z)
    scene.render.filepath = "//" + destination.with_suffix(".png").name
    destination.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(destination), compress=True)
    if args.render:
        bpy.ops.render.render(write_still=True, scene=scene.name)


if __name__ == "__main__":
    main()
