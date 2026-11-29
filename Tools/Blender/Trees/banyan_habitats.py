"""Localized moss, epiphyte geometry and stable habitat/placement anchors."""

import math
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from banyan_foliage import Blade, blade_mesh, mesh
from banyan_rig import BoundMesh, FIXED
from oak_geometry import UP, frame


def trunk_bvh(obj):
    return BVHTree.FromPolygons([v.co for v in obj.data.vertices], [tuple(f.vertices) for f in obj.data.polygons])


def marker(name, p, collection, draw=.24):
    obj = bpy.data.objects.new(name, None)
    collection.objects.link(obj)
    obj.empty_display_type = "PLAIN_AXES"
    obj.empty_display_size = draw
    obj.location = p
    return obj


def habitat(nodes, materials, bark, collection, lod):
    rng = random.Random(946018)
    bvh = trunk_bvh(bark)
    fixed = ((FIXED, 1.),)
    moss = BoundMesh()
    patches = (('Trunk', .07, -.6, .51, .23), ('Trunk', .041, 2.6, .37, .22),
               ('Foot_03', .41, 1.05, .41, .21), ('Prop_00', .88, 2.25, .37, .25),
               ('Prop_01', .90, .1, .28, .21), ('Prop_02', .89, -.7, .43, .22),
               ('Prop_04', .92, -.8, .40, .19), ('Prop_06', .97, -.6, .44, .19))
    for index, (name, station, angle, width, height) in enumerate(patches):
        axis = nodes[name].axis
        center, tangent, radius = axis.at(station)
        normal, across = frame(tangent)
        direction = normal * math.cos(angle) + across * math.sin(angle)
        side = direction.cross(tangent).normalized()
        sample = center + direction * (radius + .08)
        patch_location, _, _, _ = bvh.ray_cast(sample, -direction, .23)
        if patch_location:
            marker(f"Anchor_Moss_{index:02d}", patch_location, collection, .08)
        for _ in range(225):
            s, t = rng.uniform(-1, 1), rng.uniform(-1, 1)
            if s*s + t*t > rng.uniform(.59, 1.14):
                continue
            sample = center + direction * (radius + .14) + side * width * s + tangent * height * t
            p, surface_normal, _, _ = bvh.ray_cast(sample, -direction, .38)
            if p is None or p.z < .015:
                continue
            base = p - surface_normal * .004
            local, cross = frame(surface_normal)
            plant_height = rng.uniform(.007, .028) * (1.05 - .5 * max(abs(s), abs(t)))
            for j in range(rng.randint(4, 8)):
                a = j * 2.3999632 + rng.uniform(-.7, .7)
                radial = local * math.cos(a) + cross * math.sin(a)
                width_vec = surface_normal.cross(radial) * rng.uniform(.0018, .004)
                tip = base + surface_normal * plant_height * rng.uniform(.66, 1.29) + radial * plant_height * rng.uniform(.35, .78)
                start = len(moss.vertices)
                moss.vertices.extend((base - width_vec, base + width_vec, tip))
                moss.colors.extend(((0, .12, .25, .12),) * 3)
                moss.face((start, start + 1, start + 2), ((.19, .078), (.17, .078), (.174, .16)))
                moss.bind_to(fixed)
    mesh(moss, "Banyan_Moss_LOD0", materials["moss"], lod)

    p, tangent, radius = nodes["SouthArch"].axis.at(.385)
    p, _, _, _ = bvh.ray_cast(p + UP * (radius + .16), -UP, .46)
    if p is not None:
        marker("Anchor_Epiphyte", p, collection)
        fern = BoundMesh()
        for f in range(6):
            a = f * 2.3999632 + rng.uniform(-.51, .51)
            d = Vector((math.cos(a), math.sin(a), 0))
            length = rng.uniform(.15, .36)
            for i in range(6):
                t = (i + 1) / 7
                base = p + length * (d * t + UP * (.41 * math.sin(t * math.pi * .87)))
                for sign in (-1, 1):
                    heading = (d * .52 + sign * d.cross(UP) * .85 - UP * (.29 * t)).normalized()
                    side = heading.cross(UP).normalized()
                    blade = Blade(base, base, heading, side, side.cross(heading), length * (.24 - .16 * t),
                                  length * (.081 - .046 * t), .46, 1, 1, .4, t)
                    blade_mesh(fern, blade, fixed)
            stem = BoundMesh()
            from oak_geometry import Axis, tube
            guides = [(*(p + length * (d * (i / 8) + UP * (.41 * math.sin(i / 8 * math.pi * .87)))),
                       .0024 * (1. - i / 9)) for i in range(9)]
            tube(stem, Axis.make(f"Fern_{f}", 5, guides), 4, step=2)
            mesh(stem, f"Banyan_FernAxis_{f}_LOD0", materials["twig"], lod)
        mesh(fern, "Banyan_Epiphyte_LOD0", materials["fern"], lod)

    p, _, r = nodes["EastReach"].axis.at(.52)
    marker("Anchor_Perch", p + UP * r, collection)
    p, _, r = nodes["NorthwestFan"].axis.at(.26)
    marker("Anchor_Fork", p + UP * r, collection)
    marker("Anchor_Litter", Vector((-1.8, -1.7, .018)), collection)
    marker("Anchor_Drip", nodes["Free_04_00"].axis.points[-1], collection)
    for node in nodes.values():
        name = node.axis.name
        if node.kind == "pillar" and not name.endswith("Coalescing"):
            marker("Anchor_" + name + "_Upper", node.axis.points[0], collection, .08)
            marker("Anchor_" + name + "_Buried", node.axis.points[-1], collection, .08)
