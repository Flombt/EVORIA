"""Paper bark, wet microsites and separately staged reproductive organs."""

import math
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from beech_growth import BeechMesh
from birch_canopy import add_leaf, sample_pose
from birch_growth import stem_at
from birch_surfaces import WOOD_SLOTS
from oak_geometry import Axis, UP, frame, tube
from produce_oak import locator


class BarkSurface:
    def __init__(self, obj, stem):
        obj.data.calc_loop_triangles()
        self.bvh = BVHTree.FromPolygons([v.co for v in obj.data.vertices],
                                       [p.vertices for p in obj.data.loop_triangles], all_triangles=True)
        self.stem = stem

    def stem_point(self, angle, z):
        axis = stem_at(self.stem, z)
        outward = Vector((-math.sin(angle), math.cos(angle), 0))
        origin = axis + outward * 0.54
        hit, normal, _, _ = self.bvh.ray_cast(origin, -outward, 0.535)
        return hit, normal

    def top(self, x, y):
        hit, normal, _, _ = self.bvh.ray_cast(Vector((x, y, 0.66)), -UP, 0.74)
        return hit, normal


def leaf_of_paper(data, surface, angle, z, span, height, curl, phase):
    start = len(data.vertices)
    rows = 6
    columns = 17
    for face in (1, -1):
        for j in range(rows):
            t = j / (rows - 1)
            for i in range(columns):
                x = i / (columns - 1) * 2 - 1
                a = angle + span * x
                edge = max(0.10, (1 - x * x)**0.78)
                nick = 0.25 * math.sin(x * 21 + phase) + 0.14 * math.sin(x * 49 + phase * 2)
                h = z + height * (t * edge * (0.92 + nick) + 0.15 * x + 0.19 * math.sin(x * 1.9))
                hit, normal = surface.stem_point(a, h)
                if hit is None:
                    raise RuntimeError("Paper patch outside the primary stem.")
                depth = -0.0016 * (1 - t) + curl * t**2.15 * edge * (0.68 + 0.32 * math.sin(x * 5 + phase))
                data.point(hit + normal * (depth + face * 0.00036), 0, 0, phase)
    for face in (0, 1):
        base = start + face * rows * columns
        for j in range(rows - 1):
            for i in range(columns - 1):
                a = base + j * columns + i
                corners = (a, a + 1, a + columns + 1, a + columns)
                uv = [(i / (columns - 1), j / (rows - 1)), ((i + 1) / (columns - 1), j / (rows - 1)),
                      ((i + 1) / (columns - 1), (j + 1) / (rows - 1)), (i / (columns - 1), (j + 1) / (rows - 1))]
                data.face(corners if face == 0 else corners[::-1], uv if face == 0 else uv[::-1], face)
    for j in range(rows - 1):
        for i in (0, columns - 1):
            a = start + j * columns + i
            b = a + rows * columns
            ids = (a, a + columns, b + columns, b)
            data.face(ids if i == 0 else ids[::-1], ((0, 0), (0, 1), (1, 1), (1, 0)), 1)
    rim = start + (rows - 1) * columns
    for i in range(columns - 1):
        a, b = rim + i, rim + i + rows * columns
        data.face((a, b, b + 1, a + 1), ((0, 0), (0, 1), (1, 1), (1, 0)), 1)


def bark_peels(surface, collection, materials, rng):
    data = BeechMesh()
    specifications = [
        (2.76, 1.725, 0.34, 0.035, 0.011), (3.12, 1.692, 0.23, 0.018, 0.009),
        (3.32, 1.606, 0.16, 0.013, 0.007), (3.48, 2.102, 0.35, 0.019, 0.008),
        (0.43, 1.412, 0.20, 0.024, 0.012), (1.00, 2.534, 0.22, 0.018, 0.009),
        (4.3, 2.28, 0.27, 0.032, 0.013),
    ]
    for _ in range(21):
        specifications.append((rng.uniform(0, math.tau), rng.uniform(1.61, 4.93), rng.uniform(0.052, 0.24),
                               rng.uniform(0.006, 0.026), rng.uniform(0.003, 0.0095)))
    for angle, z, w, h, curl in specifications:
        leaf_of_paper(data, surface, angle, z, w, h, curl, rng.random() * math.tau)
    return data.object("Birch_PaperyEdge_LOD0", [materials["Birch_Paper"], materials["Birch_PaperVerso"]], collection)


def mosses(surface, growth, owner, materials, rng):
    moss = BeechMesh()
    for root in (growth.roots[0], growth.roots[5], growth.roots[10]):
        for fraction in (0.20, 0.33, 0.49, 0.57):
            site, tangent, r = root.at(fraction)
            across = UP.cross(tangent)
            for _ in range(rng.randint(125, 210)):
                test = site + tangent * rng.gauss(0.0, 0.065) + across * rng.gauss(0.0, 0.27 * r)
                p, n = surface.top(test.x, test.y)
                if p is None or p.z < 0.02 or n.z < 0.19 or p.z > 0.24:
                    continue
                a, b = frame(n)
                angle = rng.uniform(0, math.tau)
                a, b = a * math.cos(angle) + b * math.sin(angle), n.cross(a * math.cos(angle) + b * math.sin(angle))
                height = rng.uniform(0.0027, 0.010)
                for k in range(3):
                    wiggle = a * math.cos(k * math.tau / 3) + b * math.sin(k * math.tau / 3)
                    base = p + wiggle * height * 0.09
                    top = p + n * height + wiggle * height * rng.uniform(0.30, 0.79)
                    mid = base.lerp(top, 0.48)
                    width = (n.cross(wiggle)).normalized() * height * rng.uniform(0.10, 0.19)
                    offset = len(moss.vertices)
                    for point in (base, mid - width, top, mid + width):
                        moss.point(point, -1, 0, 0)
                    moss.face((offset, offset + 1, offset + 3), ((0.5, 0), (0, 0.5), (1, 0.5)), 0)
                    moss.face((offset + 1, offset + 2, offset + 3), ((0, 0.5), (0.5, 1), (1, 0.5)), rng.randint(0, 1))
    return moss.object("Birch_BasalMoss_LOD0", [materials["Birch_Moss"], materials["Birch_MossTip"]], owner)


def textures_from_stem(surface, owner, materials, rng):
    data = BeechMesh()
    for i in range(17):
        phi, z = rng.uniform(0, math.tau), rng.uniform(0.57, 2.72)
        if i < 5:
            phi, z = rng.uniform(2.34, 3.69), rng.uniform(1.04, 1.40)
        for _ in range(rng.randint(8, 26)):
            x, y = phi + rng.gauss(0, 0.091), z + rng.gauss(0, 0.051)
            a, b = rng.uniform(0.010, 0.028), rng.uniform(0.0012, 0.0082)
            points = [surface.stem_point(x + a * math.cos(j * math.tau / 6), y + b * math.sin(j * math.tau / 6))
                      for j in range(6)]
            if any(p is None for p, _ in points):
                continue
            start = len(data.vertices)
            for point, normal in points:
                data.point(point + normal * rng.uniform(0.0003, 0.00088), 0, 0, 0)
            data.face(tuple(start + j for j in range(6)),
                      [(0.5 + 0.5 * math.cos(j * math.tau / 6), 0.5 + 0.5 * math.sin(j * math.tau / 6))
                       for j in range(6)], rng.randrange(2))
    return data.object("Birch_CrustoseLichen_LOD0", [materials["Birch_Lichen"], materials["Birch_LichenPale"]], owner)


BOTANY_MATS = ("Birch_Bud", "Birch_Male", "Birch_Female", "Birch_Fruit")


def catkin(data, origin, along, length, width, kind, family, phase):
    direction, side = along.normalized(), frame(along.normalized())[0]
    other = direction.cross(side)
    bend = -UP * (0.09 * length) + side * (0.18 * length)
    end = origin + direction * length + bend
    material_index = BOTANY_MATS.index(kind)
    stem = Axis.make("Catkin axis", 3, [(*origin, width * 0.11),
                    (*(origin + direction * length * 0.26), width * 0.19),
                    (*(origin.lerp(end, 0.62)), width * 0.43), (*end, width * 0.19)])
    tube(data, stem, 7, material=material_index)
    count = min(20, max(6, round(length / 0.0031)))
    for tier in range(count):
        t = 0.15 + tier * 0.80 / (count - 1)
        center, tangent, _ = stem.at(t)
        n = (0.44 + 0.56 * math.sin(math.pi * t)**0.6) * width
        phase_angle = tier * 1.77 + phase * math.tau
        for segment in range(3):
            theta = phase_angle + math.tau * segment / 3
            radial = side * math.cos(theta) + other * math.sin(theta)
            lateral = direction.cross(radial)
            points = (
                center + radial * (n * 0.41) - tangent * 0.0011,
                center + radial * n * 0.77 - lateral * (n * 0.50),
                center + radial * n + tangent * 0.00155,
                center + radial * n * 0.77 + lateral * (n * 0.50),
                center + radial * (n * 0.56) + tangent * 0.00210,
            )
            offset = len(data.vertices)
            for point in points:
                data.point(point, family, 4, phase, t)
            data.face(tuple(offset + i for i in range(len(points))),
                      ((0.5, 0), (0.1, 0.25), (0.5, 1), (0.9, 0.25), (0.5, 0.56)), material_index)


def bud(data, p, axis, family, phase, size):
    # The separate scales are small raised surfaces over the pointed core, like stipule scars.
    side, tangent = frame(axis)
    for k in range(4):
        a = k * math.tau / 4 + phase
        r = side * math.cos(a) + tangent * math.sin(a)
        s = axis.cross(r)
        offset = len(data.vertices)
        for point in (p - s * size * 0.09, p + axis * size * 0.37 + r * size * 0.30 - s * size * 0.17,
                      p + axis * size * 0.93 + r * size * 0.06,
                      p + axis * size * 0.40 + r * size * 0.30 + s * size * 0.17):
            data.point(point, family, 5, phase, 0.2)
        data.face(tuple(offset + j for j in range(4)), ((0.5, 0), (0, 0.4), (0.5, 1), (1, 0.4)))


def bind_recent_core(data, before, family, phase):
    # The generic taper writes positions and colors only. Bind its new vertices to the same carrier.
    missing = len(data.vertices) - before
    data.families.extend([family] * missing)
    for i in range(before, len(data.vertices)):
        r, _, _, a = data.colors[i]
        data.colors[i] = (r, 0.68, phase, a)


def with_catkin(data, p, direction, length, radius, kind, family, phase):
    start = len(data.vertices)
    # Generate the tapered core separately so its family metadata remains parallel to the scale vertices.
    carrier = BeechMesh()
    catkin(carrier, p, direction, length, radius, kind, family, phase)
    core = len(carrier.vertices) - len(carrier.families)
    data.vertices.extend(carrier.vertices)
    data.colors.extend(carrier.colors)
    bind_recent_core(data, start, family, phase)
    data.families[start + core:] = carrier.families
    data.materials.extend(carrier.materials)
    data.faces.extend(tuple(i + start for i in face) for face in carrier.faces)
    data.uvs.extend(carrier.uvs)


def seasons(growth, families, collections, materials, rng):
    phases = {name: BeechMesh() for name in collections}
    candidates = growth.levels[4]
    for i, branchlet in enumerate(candidates):
        if i % 11:
            continue
        p, direction, _ = branchlet.at(rng.uniform(0.73, 0.95))
        branch = families[branchlet.name]
        phi = branchlet.phase
        bud(phases["Buds"], p, (direction + UP * 0.31).normalized(), branch, phi, rng.uniform(0.0039, 0.0073))
        if i % 5 == 0:
            delta = (Vector((direction.x, direction.y, 0)) * 0.20 - UP).normalized()
            for side in (-1, 1):
                start = p + direction * (side * 0.0052)
                with_catkin(phases["Spring"], start, delta, rng.uniform(0.036, 0.065), rng.uniform(0.0031, 0.0047),
                            "Birch_Male", branch, phi)
        if i % 6 == 0:
            with_catkin(phases["Spring"], p, (direction * 0.50 + UP).normalized(), rng.uniform(0.016, 0.025),
                        0.0028, "Birch_Female", branch, phi)
            with_catkin(phases["Fruit"], p, (direction * 0.35 - UP).normalized(),
                        rng.uniform(0.025, 0.034), rng.uniform(0.0042, 0.0051), "Birch_Fruit", branch, phi)
    return [data.object("Birch_Season_" + label, [materials[name] for name in BOTANY_MATS], collections[label])
            for label, data in phases.items()]


def winged_seed(owner, materials, offset=(0, 0, 0)):
    origin = Vector(offset)
    shape = BeechMesh()
    for direction in (-1, 1):
        points = ((0, 0, 0.00028), (0.0006, -0.00055, 0.00002), (0.0021, -0.00072, 0.00008),
                  (0.0032, 0.00009, 0.00013), (0.0022, 0.00144, 0.00023), (0.00091, 0.00152, 0.00018),
                  (0.0, 0.00102, 0.00030))
        start = len(shape.vertices)
        for x, y, z in points:
            shape.point(origin + Vector((x * direction, y, z)), -1, 0, 0)
        coords = [(abs(x) / 0.0033, (y + 0.001) / 0.003) for x, y, z in points]
        face = tuple(start + j for j in range(len(points)))
        shape.face(face if direction == 1 else face[::-1], coords if direction == 1 else coords[::-1], 1)
    before = len(shape.vertices)
    tube(shape, Axis.make("Nutlet", 2, [(*(origin + Vector((0, -0.00073, 0.00017))), 0.00025),
                                      (*(origin + Vector((0, 0.0001, 0.00033))), 0.00057),
                                      (*(origin + Vector((0, 0.00120, 0.00017))), 0.00015)]),
         8, material=0)
    bind_recent_core(shape, before, -1, 0)
    return shape.object("Birch_WingedSeed", [materials["Birch_Fruit"], materials["Birch_SeedWing"]], owner)


def litter(owner, materials, rng, height):
    data = BeechMesh()
    for i in range(124):
        radius = (rng.random() ** 1.4) * 3.7 + 0.27
        angle = rng.uniform(0, math.tau)
        x, y = math.cos(angle) * radius, math.sin(angle) * radius
        z = height(x, y) + rng.uniform(0.0045, 0.016)
        pose = sample_pose((x, y, z), i % 5, length=rng.uniform(0.030, 0.066), phase=rng.random(),
                           angle=rng.uniform(0, math.tau), invert=i % 3 == 0)
        add_leaf(data, pose, -1, "hero")
    return data.object("Birch_AutumnLitter", [materials["Birch_Gold"]], owner)


def attachments(growth, owner):
    locator("Anchor_Ground", (0, 0, 0), owner)
    locators = {
        "Anchor_Lichen": (-0.16, -0.19, 1.20),
        "Anchor_WetBark": (0.06, -0.239, 0.45),
        "Anchor_Debris": (0.70, -0.82, 0.016),
        "Anchor_CanopyFork": growth.boughs[7].at(0.28)[0],
        "Anchor_Perch": growth.boughs[5].at(0.64)[0],
    }
    for name, point in locators.items():
        locator(name, point, owner, size=0.095)
    for (i, (z, radius)) in enumerate(((0.025, 0.259), (0.85, 0.238), (2.55, 0.218), (4.94, 0.18))):
        ref = locator(f"Collision_Stem_{i}", stem_at(growth.stem, z), owner, size=radius)
        ref["radius_m"] = radius
    for i, root in enumerate(a for a in growth.roots if a.order == 1 and a.radii[0] > 0.095):
        for end, f in enumerate((0.12, 0.49)):
            p, _, radius = root.at(f)
            ref = locator(f"Collision_Root_{i}_{end}", p, owner, size=radius)
            ref["radius_m"] = radius
