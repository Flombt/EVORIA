"""Reproducible views at ground level, in the canopy and in the study studio."""

import math

import bpy
from mathutils import Vector

from oak_geometry import MeshData
from oak_review import base_material, camera_at, configure_scene, render_views
from produce_oak import collection


VIEWS = {
    "01-front": ((0, -42, 10.1), (0, 0, 8.82), 22),
    "02-profile": ((41, 0, 9.7), (0, 0, 8.82), 22),
    "03-rear": ((0, 42, 10.2), (0, 0, 8.82), 22),
    "04-crown": ((0, -0.31, 38), (0, 0, 7.9), 23),
    "05-hero": ((24.7, -29.4, 4.4), (0.0, 0, 8.75), 55),
    "06-eye": ((6.4, -9.1, 1.70), (0.28, 0.0, 6.15), 20),
    "07-collar": ((-3.6, -4.15, 1.22), (-1.65, -1.10, 0.52), 34),
    "08-bark": ((0.19, -2.89, 1.78), (0.20, -2.18, 1.78), 46),
    "09-forks": ((5.7, -8.90, 4.05), (0.12, -0.21, 8.20), 32),
    "17-30m": ((-16.5, -25.05, 1.70), (0.0, 0.0, 8.1), 43),
}


def station_height(x, y, station):
    if station == "Flat":
        return 0.0
    strength = math.exp(-(x * x + y * y) / 92)
    if station == "Slope":
        return strength * (0.085 * x - 0.045 * y + 0.10 * math.sin(x * 1.7) * math.sin(y * 1.1))
    return (0.059 * math.sin(x * 1.47) * math.cos(y * 0.81)
            + 0.067 * math.sin(0.63 * x + 0.74 * y)
            - 0.16 * math.exp(-((x + 3.16) / 1.2) ** 2 - ((y + 1.09) / 0.85) ** 2))


def ground(owner, material, station, radius=190):
    data = MeshData()
    # A fine local grid captures the root relief, with coarser spacing off camera.
    detail = [i / 5 for i in range(-60, 61)]
    edges = [12.0 + (radius - 12.0) * (i / 18) ** 2 for i in range(1, 19)]
    values = [-i for i in reversed(edges)] + detail + edges
    n = len(values)
    for y in values:
        for x in values:
            data.vertices.append((x, y, station_height(x, y, station)))
    for y in range(n - 1):
        for x in range(n - 1):
            a = y * n + x
            data.face((a, a + 1, a + n + 1, a + n), ((0, 0), (1, 0), (1, 1), (0, 1)))
    return data.object("Ground_" + station, [material], owner)


def ground_material(clay):
    material = base_material("Studio soil" if clay else "Dry red sandy loam", (0.19, 0.15, 0.13), 0.92)
    if clay:
        return material
    node = material.node_tree.nodes.new
    link = material.node_tree.links.new
    coordinates = node("ShaderNodeTexCoord")
    pigment = node("ShaderNodeTexNoise")
    pigment.inputs["Scale"].default_value = 2.4
    pigment.inputs["Detail"].default_value = 3.4
    link(coordinates.outputs["Object"], pigment.inputs["Vector"])
    colors = node("ShaderNodeValToRGB")
    ramp = colors.color_ramp
    ramp.elements[0].position, ramp.elements[0].color = 0.15, (0.115, 0.068, 0.041, 1)
    ramp.elements[1].position, ramp.elements[1].color = 0.93, (0.32, 0.205, 0.115, 1)
    ramp.elements.new(0.54).color = (0.236, 0.141, 0.082, 1)
    link(pigment.outputs["Fac"], colors.inputs[0])
    shader = material.node_tree.nodes.get("Principled BSDF")
    link(colors.outputs["Color"], shader.inputs["Base Color"])
    grit = node("ShaderNodeTexNoise")
    grit.inputs["Scale"].default_value = 147
    grit.inputs["Detail"].default_value = 2.3
    link(coordinates.outputs["Object"], grit.inputs["Vector"])
    bump = node("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.37
    bump.inputs["Distance"].default_value = 0.016
    link(grit.outputs["Fac"], bump.inputs["Height"])
    link(bump.outputs["Normal"], shader.inputs["Normal"])
    return material


def scale_reference(owner):
    material = base_material("Scale reference", (0.31, 0.22, 0.145), 0.68)
    data = MeshData()
    data.vertices = [(x, y, z) for z in (0.012, 1.712) for x, y in
                     [(-4.50, -1.87), (-4.35, -1.87), (-4.35, -1.72), (-4.50, -1.72)]]
    for face in [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]:
        data.face(face, [(0, 0), (1, 0), (1, 1), (0, 1)])
    return data.object("Scale_1m70", [material], owner, smooth=False)


def setup_review(clay=False):
    owner = collection("REVIEW")
    scene = configure_scene(owner, studio=clay)
    scene.name = "Baobab Clay" if clay else "Baobab Field Review"
    soil = ground_material(clay)
    for station in ("Flat", "Slope", "Laterite"):
        floor = ground(owner, soil, station)
        floor.hide_render = floor.hide_viewport = station != ("Flat" if clay else "Laterite")
    ruler = scale_reference(owner)
    ruler.hide_render = ruler.hide_viewport = not clay
    cameras = {name: camera_at(name, spec, owner) for name, spec in VIEWS.items()}
    for camera in cameras.values():
        camera.data.clip_end = 350
    cameras["04-crown"].data.type = "ORTHO"
    cameras["04-crown"].data.ortho_scale = VIEWS["04-crown"][2]
    scene.camera = cameras["05-hero"]
    scene.render.resolution_x, scene.render.resolution_y = 1280, 1050
    return scene, cameras


def apply_light(scene, style):
    background = scene.world.node_tree.nodes.get("Background")
    sun = next(obj for obj in scene.objects if obj.type == "LIGHT" and obj.data.type == "SUN")
    if style in {"neutral", "backlight"}:
        for link in list(background.inputs["Color"].links):
            scene.world.node_tree.links.remove(link)
        background.inputs["Color"].default_value = (0.38, 0.43, 0.49, 1)
        background.inputs["Strength"].default_value = 0.47
        sun.data.energy = 1.65 if style == "neutral" else 2.9
        sun.data.color = (1, 0.98, 0.93)
        sun.data.angle = math.radians(11 if style == "neutral" else 3)
    if style == "backlight":
        sun.rotation_euler = Vector((-0.45, -0.80, -0.50)).to_track_quat("-Z", "Y").to_euler()


def render_review(scene, args):
    if not args.views:
        return
    for other_scene in bpy.data.scenes:
        names = [name for name in args.views if name in other_scene.objects]
        if names:
            apply_light(other_scene, args.light)
            if other_scene == scene:
                if args.dry:
                    for obj in scene.objects:
                        if obj.name.startswith(("Baobab_Foliage_", "Baobab_Petioles_", "Baobab_Flowering")):
                            obj.hide_render = True
                for station in ("Flat", "Slope", "Laterite"):
                    floor = scene.objects.get("Ground_" + station)
                    if floor and args.station:
                        floor.hide_render = station != args.station
            render_views(other_scene, [other_scene.objects[name] for name in names], args.renders,
                         args.width, args.height, args.samples)
