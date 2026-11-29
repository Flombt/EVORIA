"""Fruiting and spring modules, sparse colonisation and dry ground studies."""

import math
import random

from mathutils import Vector
from mathutils.bvhtree import BVHTree

from cork_oak_canopy import blade, petiole
from cork_oak_geometry import sweep, wind
from oak_geometry import Axis, MeshData, UP, frame


def uv(u, v, tile):
    return ((tile % 4 + 0.07 + u * 0.86) * 0.25, (tile // 4 + 0.07 + v * 0.86) * 0.50)


def strip(data, rings, tile, axis, close=True):
    start = len(data.vertices)
    sides = len(rings[0])
    for row in rings:
        for p in row:
            data.vertices.append(p)
            data.colors.append(wind(p, axis, 0.15))
    for j in range(len(rings) - 1):
        a = start + j * sides
        t0, t1 = j / (len(rings) - 1), (j + 1) / (len(rings) - 1)
        for i in range(sides):
            nxt = (i + 1) % sides
            s0, s1 = i / sides, (i + 1) / sides
            data.face((a + i, a + nxt, a + sides + nxt, a + sides + i),
                      (uv(s0, t0, tile), uv(s1, t0, tile), uv(s1, t1, tile), uv(s0, t1, tile)))
    if close:
        for j, cap in ((0, rings[0]), (len(rings) - 1, rings[-1])):
            center = len(data.vertices)
            p = sum(cap, Vector()) / sides
            data.vertices.append(p)
            data.colors.append(wind(p, axis, 0.15))
            a = start + j * sides
            for i in range(sides):
                ids = (center, a + i, a + (i + 1) % sides)
                data.face(ids[::-1] if j == 0 else ids,
                          (uv(0.5, 0.5, tile), uv(0.39, 0.42, tile), uv(0.60, 0.42, tile)))


def lathe(data, p, direction, profile, sides, tile, axis):
    u, v = frame(direction)
    rings = [[p + direction * z + (u * math.cos(a * math.tau / sides) + v * math.sin(a * math.tau / sides)) * r
              for a in range(sides)] for z, r in profile]
    strip(data, rings, tile, axis)
    return u, v


def scale(data, base, radial, tangent, axis, length, width, tile):
    point, ridge = base + tangent * length + radial * (0.31 * length), base + tangent * (0.48 * length) + radial * (0.45 * length)
    lateral = tangent.cross(radial).normalized()
    vertices = (base, base + tangent * (0.30 * length) + lateral * width, point,
                base + tangent * (0.32 * length) - lateral * width, ridge, ridge - radial * (0.19 * length))
    start = len(data.vertices)
    data.vertices.extend(vertices)
    data.colors.extend(wind(p, axis, 0.18) for p in vertices)
    coordinates = (uv(0.5, 0.08, tile), uv(0.94, 0.40, tile), uv(0.5, 0.95, tile),
                   uv(0.07, 0.40, tile), uv(0.54, 0.45, tile), uv(0.56, 0.45, tile))
    for i in range(4):
        j = (i + 1) % 4
        for a, b, c in ((i, j, 4), (j, i, 5)):
            data.face((start + a, start + b, start + c), (coordinates[a], coordinates[b], coordinates[c]))


def acorn(data, p, direction, size, axis, rng, ripe=True, cup=True):
    nut = ((0, 0.0031), (0.08, 0.0059), (0.26, 0.0082), (0.53, 0.0088),
           (0.76, 0.0076), (0.91, 0.0053), (0.98, 0.0025), (1.034, 0.00065))
    lathe(data, p, direction, [(t * 0.0288 * size, r * size) for t, r in nut], 25, 0 if ripe else 1, axis)
    if not cup:
        return
    cupule = ((-0.10, 0.0028), (-0.023, 0.0047), (0.11, 0.0077), (0.25, 0.0093),
              (0.40, 0.0101), (0.48, 0.0097), (0.49, 0.0088), (0.42, 0.0087), (0.34, 0.0082))
    u, v = lathe(data, p, direction, [(t * 0.0288 * size, r * size) for t, r in cupule], 24, 2, axis)
    for row, count in enumerate((11, 16, 19, 21, 19)):
        for index in range(count):
            theta = math.tau * (index + row * 0.43 + rng.uniform(-0.16, 0.16)) / count
            radial = u * math.cos(theta) + v * math.sin(theta)
            z = (-0.0008 + 0.0028 * row + rng.uniform(-0.00046, 0.00046)) * size
            radius = (0.0053 + 0.0011 * row) * size
            base = p + (direction * z + radial * radius)
            length = (0.0024 + 0.00064 * row) * rng.uniform(0.79, 1.19) * size
            scale(data, base, radial, direction, axis, length, radius * math.pi / count * rng.uniform(0.60, 0.90), 2)


def bud(data, p, direction, axis, rng):
    u, v = lathe(data, p, direction, [(0, 0.00048), (0.0011, 0.0011), (0.0022, 0.00093), (0.00325, 0.00038)], 10, 5, axis)
    for row in range(3):
        for i in range(5):
            angle = math.tau * (i + row * 0.53) / 5
            radial = u * math.cos(angle) + v * math.sin(angle)
            base = p + direction * (0.0003 + 0.00064 * row) + radial * (0.00081 - row * 0.00014)
            scale(data, base, radial, direction, axis, rng.uniform(0.00099, 0.00170), 0.00039, 5)


def catkins(data, origin, axis, rng):
    for i in range(3):
        p = origin + Vector((i * 0.019, i * 0.012, i * 0.005))
        length = rng.uniform(0.046, 0.080)
        end = p + Vector((-0.006 * i, 0.011, -length))
        petiole(data, p, end, 0.00071, axis)
        for j in range(17):
            t = 0.08 + 0.87 * j / 17
            center = p.lerp(end, t)
            around = Vector((math.cos(j * 2.4), math.sin(j * 2.4), 0.22)).normalized()
            lathe(data, center, around, [(0, 0.00065), (0.0012, 0.00149), (0.0025, 0.00046)],
                  5, 3 if j % 3 else 4, axis)


def build_organs(fruit, material, lods, library, seed):
    rng = random.Random(seed + 132)
    data = MeshData()
    for idx, shoot in enumerate(fruit):
        bud(data, shoot.points[-1], shoot.at(0.99)[1], shoot, rng)
        if idx == 0 or idx == 4:
            continue
        for i in range(1 + int(idx in (1, 3, 5))):
            p, _, _ = shoot.at(0.42 + i * 0.21)
            direction = Vector((0.12 - 0.45 * i, 0.28, -0.78)).normalized()
            base = p + direction * (0.013 + 0.008 * i)
            petiole(data, p, base, 0.00115, shoot)
            acorn(data, base, direction, rng.uniform(0.81, 1.23), shoot, rng, ripe=idx != 2)
    data.object("CorkOak_FruitAndBuds_LOD0", [material], lods[0])

    ripe, young, fallen, spring = MeshData(), MeshData(), MeshData(), MeshData()
    acorn(ripe, Vector(), UP, 1.0, fruit[0], rng)
    acorn(young, Vector(), UP, 0.85, fruit[0], rng, ripe=False)
    acorn(fallen, Vector((0, 0, 0.0088)), Vector((1, 0, 0)), 1.0, fruit[0], rng, cup=False)
    catkins(spring, Vector(), fruit[0], rng)
    for data, name in ((ripe, "CorkOak_MatureAcorn"), (young, "CorkOak_YoungAcorn"),
                       (fallen, "CorkOak_FallenAcorn"), (spring, "CorkOak_SpringCatkins")):
        data.object(name, [material], library)


def colonize(solid, main, owner, material, seed):
    rng = random.Random(seed + 299)
    mesh = solid.data
    tree = BVHTree.FromPolygons([v.co for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons])
    data = MeshData()
    for height, angle, footprint in ((0.18, 0.43, 0.20), (0.57, 3.21, 0.11), (1.15, 4.97, 0.12),
                                     (1.44, 1.85, 0.15), (2.21, 2.60, 0.095), (3.46, 5.6, 0.12)):
        for _ in range(22):
            az = angle + rng.gauss(0, 0.087)
            outward = Vector((math.cos(az), math.sin(az), 0))
            target = Vector((0, 0, height + rng.gauss(0, footprint)))
            loc, normal, _, _ = tree.ray_cast(target + outward * 1.55, -outward, 2.65)
            if loc is None:
                continue
            n, m = frame(normal.normalized())
            r = rng.uniform(0.0045, 0.025)
            i0 = len(data.vertices)
            data.vertices.append(loc + normal * 0.0015)
            data.colors.append(wind(loc, main[0]))
            for i in range(11):
                theta = math.tau * i / 11
                sample = loc + (n * math.cos(theta) + m * math.sin(theta)) * r * rng.uniform(0.53, 1.0)
                hit, out, _, _ = tree.ray_cast(sample + normal * 0.035, -normal, 0.068)
                p = hit + out * 0.0012 if hit is not None else sample - normal * 0.0025
                data.vertices.append(p)
                data.colors.append(wind(loc, main[0]))
            for i in range(11):
                data.face((i0, i0 + 1 + i, i0 + 1 + (i + 1) % 11),
                          (uv(0.5, 0.4, 4), uv(0.44, 0.30, 4), uv(0.53, 0.25, 4)))
    data.object("CorkOak_Lichen_LOD0", [material], owner)


def ground_details(profile, roof, library, review, materials, height):
    rng = random.Random(profile["seed"] + 574)
    debris, litter = MeshData(), MeshData()
    for i in range(1150):
        a = rng.uniform(0, math.tau)
        radius = rng.uniform(0.48, 8.0)
        x, y = radius * math.cos(a), radius * math.sin(a)
        length = rng.uniform(0.033, 0.066)
        z = height(x, y) + 0.002
        ahead = Vector((math.cos(i), math.sin(i), 0.10))
        across = ahead.cross(UP).normalized()
        blade(litter, Vector((x, y, z)), ahead, across, length, 2, roof, dry=True)
    litter.object("Rocky ground litter", [materials["litter"]], review)

    dried = MeshData()
    blade(dried, Vector((0, 0, 0.007)), Vector((0, 1, 0.035)), Vector((1, 0, 0)), 0.059, 2, roof, dry=True)
    dried.object("CorkOak_DryLeaf", [materials["litter"]], library)
    for _ in range(185):
        x, y = rng.uniform(-12, 12), rng.uniform(-10, 12)
        size = 0.025 + rng.random() ** 2.5 * 0.22
        r = size * rng.uniform(0.72, 1.6)
        p = Vector((x, y, height(x, y) - 0.029))
        rings = []
        for z, ratio in ((-0.03, 0.79), (0.02, 1), (0.22 * size + 0.025, 0.71), (0.35 * size + 0.02, 0.22)):
            rings.append([p + Vector((r * ratio * math.cos(i * math.tau / 8) * rng.uniform(0.70, 1.14),
                                      size * ratio * math.sin(i * math.tau / 8) * rng.uniform(0.82, 1.18), z)) for i in range(8)])
        strip(debris, rings, 7, roof)
    debris.object("Rocky ground debris", [materials["organs"]], review)
    chips = MeshData()
    strip(chips, [[Vector((0.038 * math.cos(a * math.tau / 10) * (1 + 0.18 * math.sin(a)),
                           0.017 * math.sin(a * math.tau / 10), z + math.cos(a) * 0.002)) for a in range(10)]
                  for z in (0.001, 0.009, 0.016)], 6, roof)
    chips.object("CorkOak_FallenCork", [materials["organs"]], library)


def collisions(main, roots, owner, bark):
    tronc, racines = MeshData(), MeshData()
    base = main[0]
    axis = Axis.make("Collision trunk", 0, [p for p in base.guides if p[2] < 4.3], base=base.base)
    sweep(tronc, axis, 12, step=4)
    for axis in roots[:5]:
        sweep(racines, axis, 8, step=4)
    tronc.object("COL_CorkOak_Trunk", [bark], owner)
    racines.object("COL_CorkOak_Roots", [bark], owner)
