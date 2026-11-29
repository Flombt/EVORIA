"""Localized bryophytes, lichen thalli, brackets and loose oak litter."""

import math
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from oak_canopy import Blade
from oak_geometry import MeshData, UP, X_AXIS, frame, ground_height


def wood_surface(obj):
    obj.data.calc_loop_triangles()
    return BVHTree.FromPolygons([v.co for v in obj.data.vertices], [f.vertices for f in obj.data.loop_triangles], all_triangles=True)


def habitat_uv(kind, u, v):
    return ((kind + 0.06 + 0.88 * u) / 3, 0.05 + 0.9 * v)


def thallus(data, p, normal, radius, lift, rng, kind):
    right, forward = frame(normal)
    base = len(data.vertices)
    size = rng.randint(5, 8)
    data.vertices.append(p + normal * lift)
    theta = rng.uniform(0, math.tau)
    for i in range(size):
        angle = i * math.tau / size + theta
        radius_i = radius * rng.uniform(0.49, 1.19)
        vector = right * math.cos(angle) + forward * math.sin(angle)
        data.vertices.append(p + vector * radius_i + normal * lift * rng.uniform(-0.15, 0.33))
    u, v = rng.uniform(0.15, 0.85), rng.uniform(0.14, 0.86)
    for i in range(size):
        j = (i + 1) % size
        a, b = i * math.tau / size, j * math.tau / size
        data.face((base, base + i + 1, base + j + 1), tuple(habitat_uv(kind, x, y) for x, y in (
            (u, v), (u + 0.14 * math.cos(a), v + 0.13 * math.sin(a)), (u + 0.14 * math.cos(b), v + 0.13 * math.sin(b))
        )))


def moss_sprig(data, center, normal, length, rng):
    right, front = frame(normal)
    front *= rng.uniform(0.8, 1.0)
    for node in range(rng.randint(4, 7)):
        tilt = node * 2.39996 + rng.uniform(0, 0.31)
        direction = right * math.cos(tilt) + front * math.sin(tilt)
        across = direction.cross(normal)
        base = center + normal * length * node / 7
        edge = length * rng.uniform(0.3, 0.65) * (1 - node * 0.077)
        tip = base + direction * edge + normal * edge * rng.uniform(0.38, 0.93)
        mid = (tip + base) * 0.5 + normal * edge * 0.16
        start = len(data.vertices)
        data.vertices.extend((base, mid - across * edge * 0.19, tip, mid + across * edge * 0.19))
        u, v = rng.uniform(0.0, 0.7), rng.uniform(0.0, 0.70)
        data.face((start, start + 1, start + 2, start + 3), [habitat_uv(0, u, v), habitat_uv(0, u + 0.24, v + 0.1),
                                                             habitat_uv(0, u + 0.16, v + 0.22), habitat_uv(0, u, v + 0.15)])


def make_moss(surface, material, collection, rng):
    data = MeshData()
    patches = [(-1.32, -0.68, 0.48, 0.40), (-2.02, -0.99, 0.48, 0.29), (-3.14, -1.13, 0.44, 0.21),
               (1.03, -1.46, 0.40, 0.27), (1.72, -2.05, 0.37, 0.27), (2.37, -2.38, 0.53, 0.24),
               (0.34, 1.15, 0.52, 0.64), (-1.4, 1.16, 0.42, 0.54), (1.56, 1.72, 0.49, 0.42),
               (-0.61, -1.68, 0.42, 0.35), (1.29, 0.49, 0.34, 0.28)]
    for x, y, sx, sy in patches:
        for _ in range(rng.randint(260, 440)):
            angle, r = rng.random() * math.tau, rng.random() ** 0.56
            wobble = 0.82 + 0.15 * math.sin(angle * 5.2) + 0.08 * math.cos(angle * 9.4)
            px = x + sx * math.cos(angle) * r * wobble
            py = y + sy * math.sin(angle) * r * wobble
            if math.sin(px * 23 + 0.5 * math.cos(py * 53)) * math.cos(py * 18 - px * 4) < -0.57:
                continue
            hit, normal, _, _ = surface.ray_cast(Vector((px, py, 2.6)), -UP, 3.2)
            if hit is None or hit.z < ground_height(px, py) + 0.015 or normal.z < 0.28:
                continue
            radius = rng.uniform(0.007, 0.021)
            center = hit + normal * 0.004
            thallus(data, center, normal, radius, radius * 0.32, rng, 0)
            if rng.random() < 0.85:
                moss_sprig(data, center, normal, rng.uniform(0.009, 0.022), rng)
    return data.object("Oak_Bryophytes", [material], collection)


def make_lichens(surface, material, collection, rng):
    data = MeshData()
    colonies = [(-2.20, 1.13, 0.27), (-1.24, 2.46, 0.22), (-1.43, 0.91, 0.19), (-0.68, 1.57, 0.29),
                (-2.67, 2.82, 0.26), (1.81, 2.41, 0.24), (2.89, 1.18, 0.36), (1.33, 3.12, 0.16),
                (-1.17, 3.06, 0.103), (-2.70, 1.92, 0.14), (-0.38, 1.77, 0.111)]
    for azimuth, height, extent in colonies:
        for i in range(rng.randint(55, 84)):
            angle = rng.uniform(0, math.tau)
            r = rng.random() ** 0.66 * extent
            rho = azimuth + r * math.cos(angle)
            origin = Vector((5 * math.cos(rho) - 0.27, 5 * math.sin(rho) + 0.14, height + r * math.sin(angle)))
            around = Vector((-math.cos(rho), -math.sin(rho), 0))
            hit, normal, _, _ = surface.ray_cast(origin, around, 6.4)
            if hit is None or normal.dot(-around) < 0.38 or (hit.y < 0 and abs(hit.y) < 0.91 and abs(hit.x) < 0.42):
                continue
            crust = (i % 4) != 0
            thallus(data, hit + normal * (0.001 if crust else 0.004), normal, rng.uniform(0.004, 0.014) if crust else rng.uniform(0.012, 0.024),
                    rng.uniform(0.001, 0.003) if crust else rng.uniform(0.003, 0.007), rng, 1)
    return data.object("Oak_LichenThalli", [material], collection)


def bracket(data, anchor, normal, width, depth, rng):
    outward = Vector((normal.x, normal.y, 0)).normalized()
    across = UP.cross(outward)
    start = len(data.vertices)
    rings, sectors = 9, 29
    for side in (1, -1):
        for row in range(rings + 1):
            r = 0.023 + row * 0.977 / rings
            for j in range(sectors + 1):
                angle = (j / sectors - 0.5) * 3.2
                radius = r * (1 + 0.075 * math.sin(angle * 8.9) + 0.046 * math.cos(angle * 17))
                rim = depth * 0.105 * max(0.1, 1 - r) * side
                x, y = width * math.sin(angle) * radius, depth * math.cos(angle) * radius
                z = (0.13 - r * 0.21 + 0.09 * math.sin(angle * 6.3 + r * 4.3)) * depth + rim
                data.vertices.append(anchor + across * x + outward * (y - 0.018) + UP * z)
        offset = start + (rings + 1) * (sectors + 1) * (side < 0)
        for row in range(rings):
            for j in range(sectors):
                k = offset + row * (sectors + 1) + j
                corners = [(k, j, row), (k + 1, j + 1, row), (k + sectors + 2, j + 1, row + 1), (k + sectors + 1, j, row + 1)]
                if side < 0:
                    corners.reverse()
                data.face(tuple(v[0] for v in corners), [habitat_uv(2, 0.1 + 0.8 * v[1] / sectors, 0.12 + v[2] * 0.80 / rings) for v in corners])
    a = start + rings * (sectors + 1)
    b = a + (rings + 1) * (sectors + 1)
    for j in range(sectors):
        data.face((a + j, a + j + 1, b + j + 1, b + j), [habitat_uv(2, j / sectors, 0.96), habitat_uv(2, (j + 1) / sectors, 0.96),
                                                            habitat_uv(2, (j + 1) / sectors, 0.91), habitat_uv(2, j / sectors, 0.91)])


def make_brackets(surface, material, collection, rng):
    data = MeshData()
    for angle, z, width, depth in [(-0.95, .61, .145, .19), (-0.84, .77, .124, .148), (-0.78, .85, .078, .097),
                                    (2.11, .33, .136, .16), (2.12, .44, .087, .11)]:
        outward = Vector((math.cos(angle), math.sin(angle), 0))
        hit, normal, _, _ = surface.ray_cast(outward * 5 + UP * z, -outward, 6)
        if hit is not None:
            bracket(data, hit, normal, width, depth, rng)
    return data.object("Oak_BracketFungi", [material], collection)


def make_habitats(solid, materials, collection, seed):
    surface = wood_surface(solid)
    generator = random.Random(seed + 27)
    return [make_moss(surface, materials["Moss"], collection, generator),
            make_lichens(surface, materials["Lichen"], collection, generator),
            make_brackets(surface, materials["Bracket"], collection, generator)]


def make_litter(material, collection, seed):
    data = MeshData()
    rng = random.Random(seed + 25)
    blades = (Blade(4), Blade(7), Blade(7))
    for _ in range(920):
        radius = rng.uniform(1.20, 8.8) ** 1.046
        theta = rng.uniform(0, math.tau)
        x, y = radius * math.cos(theta), radius * math.sin(theta)
        if rng.random() < 0.35 * (1 + math.sin(x * 1.8 + y * 0.66)):
            continue
        height = ground_height(x, y)
        spin = rng.uniform(0, math.tau)
        forward = Vector((math.cos(spin), math.sin(spin), rng.uniform(-0.03, 0.20))).normalized()
        across = forward.cross(UP).normalized()
        blades[rng.randrange(len(blades))].append(data, Vector((x, y, height + rng.uniform(0.008, 0.038))),
                                                   across, forward, across.cross(forward), rng.uniform(0.05, 0.119), 0,
                                                   petiole=False)
    return data.object("Oak_LeafLitter", [material], collection)
