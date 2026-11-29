"""Reproducible camera poses and substrate studies for Banyan."""

import math

import bpy
import numpy as np
from mathutils import Vector

from banyan_architecture import ground
from oak_review import configure_scene, neutral_lighting, render_views


OVERVIEW = {
    "01-front": ((0, -58, 9.8), (0, 0, 9.8), 42, True),
    "02-rear": ((0, 62, 9.8), (0, 0, 9.8), 42, True),
    "03-profile": ((58, 0, 9.8), (0, 0, 9.8), 40, True),
    "04-top": ((0, -.01, 73), (0, 0, 0), 54, True),
    "05-canopy-eye": ((-8.2, -13.1, 1.7), (-1.1, -1.5, 6.85), 22, False),
    "06-gallery": ((10.3, -9.1, 1.7), (-1.4, 1.9, 5.8), 26, False),
    "07-hero": ((26.9, -37.0, 12.6), (.2, -.6, 9.12), 40, False),
    "08-roots-2m": ((1.40, -2.97, 1.02), (.77, -.95, .46), 26, False),
    "09-bark-20cm": ((.04, -1.235, 1.73), (.04, -.92, 1.69), 53, False),
    "10-branches-10m": ((-13.3, -7.8, 6.6), (-6.8, -.4, 7.0), 31, False),
    "11-spread-30m": ((20, -22.65, 4.6), (0, -.3, 9.7), 29, False),
}


def review_material(name, color, roughness=0.86):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1)
    material.use_nodes = True
    node = material.node_tree.nodes.get("Principled BSDF")
    node.inputs["Base Color"].default_value = (*color, 1)
    node.inputs["Roughness"].default_value = roughness
    return material


def ground_mesh(collection, site, material, size=112, segments=112):
    coords = np.linspace(-size / 2, size / 2, segments + 1)
    points = [(x, y, ground(x, y, site)) for y in coords for x in coords]
    n = segments + 1
    faces = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j)
             for i in range(segments) for j in range(segments)]
    mesh = bpy.data.meshes.new("Review soil")
    mesh.from_pydata(points, [], faces, shade_flat=False)
    mesh.materials.append(material)
    obj = bpy.data.objects.new("Review_" + site, mesh)
    collection.objects.link(obj)
    return obj


def review_ground(collection, site):
    material = review_material("Lateritic earth" if site == "laterite" else "Sandy loam",
                               (.19, .11, .067) if site == "laterite" else (.20, .171, .12))
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    scale = nodes.new("ShaderNodeTexNoise")
    scale.inputs["Scale"].default_value = 1.8
    scale.inputs["Detail"].default_value = 5
    coords = nodes.new("ShaderNodeTexCoord")
    links.new(coords.outputs["Object"], scale.inputs["Vector"])
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = .22
    ramp.color_ramp.elements[0].color = (.078, .054, .029, 1)
    ramp.color_ramp.elements[1].position = .83
    ramp.color_ramp.elements[1].color = tuple(material.diffuse_color)
    links.new(scale.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    fine = nodes.new("ShaderNodeTexNoise")
    fine.inputs["Scale"].default_value = 75
    fine.inputs["Detail"].default_value = 2.5
    links.new(coords.outputs["Object"], fine.inputs["Vector"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = .38
    bump.inputs["Distance"].default_value = .045
    links.new(fine.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return ground_mesh(collection, site, material, size=580, segments=2) if site == "level" else ground_mesh(collection, site, material, segments=200)


def camera(collection, name, pose):
    origin, target, zoom, ortho = pose
    data = bpy.data.cameras.new(name)
    data.lens = zoom
    data.clip_start = .018
    data.clip_end = 300 if not ortho else 210
    if ortho:
        data.type = "ORTHO"
        data.ortho_scale = zoom
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.location = origin
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()
    return obj


def create_review(collection, site, study=None, blockout=False):
    scene = configure_scene(collection, studio=blockout)
    (ground_mesh(collection, site, review_material("Clay ground", (.31, .29, .25))) if blockout
     else review_ground(collection, site))
    poses = dict(OVERVIEW)
    if study:
        center, direction, near, side = study
        poses["12-figs-50cm"] = (center + side * .30 + Vector((0, 0, .40)), center, 53, False)
        poses["13-leaf-underside"] = (center + side * .33 - Vector((0, 0, .30)), center, 52, False)
        poses["14-veins-20cm"] = (near + side * .06 + Vector((0, 0, .218)), near, 57, False)
    for name, spec in poses.items():
        camera(collection, name, spec)
    scene.camera = scene.objects["07-hero"]
    if blockout:
        scene.render.engine = "BLENDER_WORKBENCH"
        scene.display.shading.light = "STUDIO"
        scene.display.shading.color_type = "MATERIAL"
        scene.display.shading.show_cavity = True
        scene.display.shading.cavity_type = "BOTH"
    return scene


def render(directory, views, width, height, samples, light):
    scene = bpy.context.scene
    if light == "neutral":
        neutral_lighting(scene)
    if light == "raking":
        lamp = scene.objects["Raking daylight"]
        lamp.rotation_euler = Vector((-.91, .50, -.24)).to_track_quat("-Z", "Y").to_euler()
        lamp.data.color = (1, .77, .55)
        lamp.data.angle = math.radians(5)
    if light == "overcast":
        neutral_lighting(scene)
        scene.objects["Raking daylight"].data.energy = .38
        scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = .83
    cameras = [scene.objects[name] for name in views]
    render_views(scene, cameras, directory, width, height, samples)
