"""Metric stations, repeatable inspection poses and a scale figure for the blockout."""

import math

import bpy
from mathutils import Vector

from alder_growth import ground_height
from oak_geometry import MeshData
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views


VIEWS = {
    "01-front": ((0, -39, 11.45), (0, 0, 9.75), 23.5),
    "02-profile": ((39, 0, 11.45), (0, 0, 9.75), 23.5),
    "03-rear": ((0, 39, 11.45), (0, 0, 9.75), 23.5),
    "04-overhead": ((0, 0, 40), (0, 0, 0), 16.0),
    "05-three-quarter": ((13.4, -24.7, 7.1), (0.12, 0.25, 9.4), 43),
    "06-under-crown": ((2.05, -5.9, 1.70), (-0.8, -0.4, 10.9), 22),
    "07-roots-2m": ((1.59, -1.40, 1.24), (0.37, -0.39, 0.17), 30),
    "08-bark-50cm": ((0.77, -0.24, 1.30), (0.33, -0.11, 1.30), 58),
    "09-leader-10m": ((-3.32, -9.35, 1.7), (0.20, -0.19, 7.45), 35),
    "10-canopy-30m": ((-15.8, -25.3, 11.66), (-0.01, 0.0, 10.5), 49),
}


def collection(name, parent=None):
    owner = bpy.data.collections.new(name)
    (parent if parent else bpy.context.scene.collection).children.link(owner)
    return owner


def station_mesh(owner, station, material, span=13.5, offset=(0, 0, 0)):
    mesh = MeshData()
    resolution = min(205, math.ceil(span * 10))
    for j in range(resolution + 1):
        y = span * (j / resolution - 0.5) * 2
        for i in range(resolution + 1):
            x = span * (i / resolution - 0.5) * 2
            mesh.vertices.append((x + offset[0], y + offset[1], ground_height(x, y, station) + offset[2]))
    stride = resolution + 1
    for j in range(resolution):
        for i in range(resolution):
            a = j * stride + i
            xy = (mesh.vertices[k][:2] for k in (a, a + 1, a + 1 + stride, a + stride))
            mesh.face((a, a + 1, a + 1 + stride, a + stride), tuple((x / 1.75, y / 1.75) for x, y in xy))
    return mesh.object(f"Ground_{station.title()}", [material], owner)


def review_scene(owner, natural=False):
    scene = configure_scene(owner, studio=not natural)
    cameras = {name: camera_at(name, spec, owner) for name, spec in VIEWS.items()}
    cameras["04-overhead"].data.type = "ORTHO"
    cameras["04-overhead"].data.ortho_scale = VIEWS["04-overhead"][2]
    cameras["04-overhead"].rotation_euler = (0, 0, 0)
    scene.camera = cameras["05-three-quarter"]
    return scene, cameras


def scale_figure(owner, cast):
    silhouette = ((0, 0), (0.205, 0), (0.163, 0.12), (0.113, 0.18), (0.086, 0.81),
                  (0.147, 0.86), (0.214, 0.92), (0.210, 1.36), (0.173, 1.45),
                  (0.080, 1.48), (0.093, 1.59), (0.067, 1.675), (0.025, 1.70),
                  (-0.025, 1.70), (-0.067, 1.675), (-0.093, 1.59), (-0.080, 1.48),
                  (-0.173, 1.45), (-0.210, 1.36), (-0.214, 0.92), (-0.147, 0.86),
                  (-0.086, 0.81), (-0.113, 0.18), (-0.163, 0.12), (-0.205, 0), (0, 0.62))
    position = Vector((-1.8, -1.7, ground_height(-1.8, -1.7)))
    mesh = MeshData()
    mesh.vertices.extend(position + Vector((x, y, z)) for y in (0, 0.065) for x, z in silhouette)
    count = len(silhouette)
    mesh.face(tuple(reversed(range(count))), ((0.0, 0.0),) * count)
    mesh.face(tuple(range(count, count * 2)), ((0.0, 0.0),) * count)
    for i in range(count):
        j = (i + 1) % count
        mesh.face((i, j, j + count, i + count), ((0.0, 0.0),) * 4)
    mesh.object("Reference_1_70m", [cast], owner, smooth=False)


def render_review(scene, cameras, output, names, width, samples, neutral=False):
    if neutral:
        neutral_lighting(scene)
    render_views(scene, [cameras[name] for name in names], output, width, round(width * 1.115), samples)


def flat_cast():
    return (base_material("Matte studio clay", (0.34, 0.31, 0.258)),
            base_material("Matte studio floor", (0.212, 0.232, 0.22)))
