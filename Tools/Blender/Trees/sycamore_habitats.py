"""Seasonal organs and small habitat modules for the mature sycamore."""

import math
import random

import bpy

from mathutils import Vector
from mathutils.bvhtree import BVHTree

from beech_growth import BeechMesh
from oak_geometry import Axis, UP, frame
from produce_oak import locator
from sycamore_canopy import Leaf, blade, tube
from sycamore_growth import family


def ellipsoid(data, center, forward, radii, branch, phase, material, sides=9, rings=4):
    a, b = frame(forward)
    start = len(data.vertices)
    for row in range(1, rings):
        elevation = math.pi * (row / rings - 0.5)
        for i in range(sides):
            theta = math.tau * i / sides
            radial = a * (radii[0] * math.cos(theta)) + b * (radii[1] * math.sin(theta))
            data.point(center + radial * math.cos(elevation) + forward * (radii[2] * math.sin(elevation)), branch, 5, phase)
    for row in range(rings - 2):
        for i in range(sides):
            j = (i + 1) % sides
            offset = start + row * sides
            data.face((offset + i, offset + j, offset + j + sides, offset + i + sides),
                      ((i / sides, row / rings), ((i + 1) / sides, row / rings), ((i + 1) / sides, (row + 1) / rings),
                       (i / sides, (row + 1) / rings)), material)
    for top in (False, True):
        pole = len(data.vertices)
        data.point(center + forward * (radii[2] * (1 if top else -1)), branch, 5, phase)
        ring = start + (rings - 2) * sides if top else start
        for i in range(sides):
            j = (i + 1) % sides
            a, b = (i, j) if top else (j, i)
            data.face((pole, ring + a, ring + b), ((0.5, 0.5), (a / sides, 0.8), (b / sides, 0.8)), material)


def samara_pair(data, fork, hang, spread, branch, phase, dry=False, length=0.035, close=False):
    normal = spread.cross(hang).normalized()
    angle = math.radians(82 if dry else 67) * 0.5
    for side in (-1, 1):
        forward = (hang * math.cos(angle) + spread * (side * math.sin(angle))).normalized()
        across = forward.cross(normal).normalized()
        origin = fork + spread * (side * length * 0.078)
        tube(data, (fork, origin + forward * (length * 0.065)), (0.00048, 0.00032), 4, branch, phase, 5, material=1)
        kernel = origin + forward * (length * 0.113)
        ellipsoid(data, kernel, forward, (length * 0.101, length * 0.096, length * 0.146),
                  branch, phase, 0, sides=9 if close else 5, rings=4 if close else 3)
        first = len(data.vertices)
        shape = [(-0.062, 0.12), (0.09, 0.16), (0.18, 0.44), (0.20, 0.72), (0.117, 0.94),
                 (0.016, 1.0), (-0.105, 0.90), (-0.132, 0.71), (-0.088, 0.43)]
        if close:
            shape = [point for a, b in zip(shape, shape[1:] + shape[:1])
                     for point in (a, ((a[0] + b[0]) * 0.5, (a[1] + b[1]) * 0.5))]
        for x, y in shape + [(0.019, 0.51)]:
            curve = 0.058 * math.sin(math.pi * y) + x * y * (0.42 if dry else 0.23)
            data.point(origin + (forward * y + across * (x * side) + normal * curve) * length, branch, 5, phase, 0.6)
        for i in range(len(shape)):
            j = (i + 1) % len(shape)
            a, b = (i, j) if side < 0 else (j, i)
            data.face((first + len(shape), first + a, first + b), ((0.5, 0.5), (a / len(shape), 1), (b / len(shape), 1)), 0)
        if close:
            for vein in range(4):
                x = (-0.088 + 0.073 * vein) * side
                a = origin + forward * (length * 0.13)
                b = origin + (forward * 0.47 + across * x * 0.67 + normal * 0.061) * length
                c = origin + (forward * (0.79 + 0.045 * vein) + across * x + normal * 0.044) * length
                tube(data, (a, b, c), (0.00016, 0.00012, 0.00005), 3, branch, phase, 5, material=1)


def fruit_cluster(data, root, across, branch, phase, rng, dry, close=False):
    reach = rng.uniform(0.103, 0.164)
    end = root - UP * reach + across * (0.021 * rng.uniform(-1, 1))
    points = [root.lerp(end, t / 8) + across * (0.018 * math.sin(t / 8 * math.pi)) for t in range(9)]
    tube(data, points, [0.00145 - t * 0.000128 for t in range(9)], 6 if close else 4, branch, phase, 5, material=1)
    for i in range(rng.randint(4, 6)):
        t = (i + 1) / 7
        radial = across * math.cos(i * 2.13) + UP.cross(across) * math.sin(i * 2.13)
        segment = min(7, int(t * 8))
        p = points[segment].lerp(points[segment + 1], t * 8 - segment)
        q = p + radial * (0.021 + 0.016 * (1 - t)) - UP * 0.016
        tube(data, (p, q), (0.00068, 0.00041), 3, branch, phase, 5, material=1)
        samara_pair(data, q, (-UP * 0.95 + radial * 0.32).normalized(), radial.cross(UP).normalized(),
                    branch, phase, dry, length=rng.uniform(0.030, 0.043), close=close)


def flower_cluster(data, root, across, branch, phase, rng, close=False):
    end = root - UP * rng.uniform(0.073, 0.109)
    points = [root.lerp(end, t / 8) + across * (0.014 * math.sin(t / 8 * math.pi)) for t in range(9)]
    tube(data, points, [0.00105 - t * 0.000088 for t in range(9)], 6 if close else 4, branch, phase, 5, material=2)
    for i in range(18):
        t = (i + 1) / 19
        segment = min(7, int(t * 8))
        p = points[segment].lerp(points[segment + 1], t * 8 - segment)
        angle = 2.399963 * i
        radial = across * math.cos(angle) + across.cross(UP) * math.sin(angle)
        q = p + (0.018 * (1 - t) + 0.005) * radial - UP * 0.006
        tube(data, (p, q), (0.00047, 0.00032), 3, branch, phase, 5, material=2)
        for petal in range(5):
            azimuth = petal * math.tau / 5 + i * 1.02
            direction = across * math.cos(azimuth) + across.cross(UP) * math.sin(azimuth)
            ellipsoid(data, q + direction * 0.0029, direction, (0.00105, 0.00135, 0.0023),
                      branch, phase, 0, sides=6 if close else 4, rings=3 if close else 2)
        ellipsoid(data, q - UP * 0.002, UP, (0.00142, 0.00142, 0.00171), branch, phase, 1, sides=5, rings=2)


def buds(data, twig, branch):
    for t in (0.49, 0.74, 0.91):
        p, heading, radius = twig.at(t)
        across, up = frame(heading)
        for sign in (-1, 1):
            side = (across * math.cos(t * 7) + up * math.sin(t * 7)) * sign
            direction = (side * 0.57 + heading * 0.78).normalized()
            center = p + side * (radius + 0.0014) + direction * 0.0042
            ellipsoid(data, center, direction, (0.0029, 0.0028, 0.0059), branch, twig.phase, 0, sides=7, rings=4)
            if t > 0.7:
                ellipsoid(data, center + direction * 0.0032, direction, (0.0024, 0.0023, 0.0039), branch, twig.phase, 1,
                          sides=6, rings=3)


def seasons(primaries, layers, owner, materials, seed):
    rng = random.Random(seed + 808)
    indices = {axis.name: i for i, axis in enumerate(primaries)}
    options = ["MapleFlower", "MapleAnther", "MaplePetiole"], ["MapleSamara", "MaplePetiole"], ["MapleDryFruit", "MapleDryVein"], ["MapleBud", "MapleYoung"]
    parts = [BeechMesh() for _ in options]
    for i, twig in enumerate(layers[4]):
        if i % 19 == 4:
            buds(parts[3], twig, family(twig, indices))
        if i % 61 != 17 or twig.lengths[-1] < 0.29:
            continue
        p, heading, _ = twig.at(0.61)
        across = frame(heading)[0]
        branch = family(twig, indices)
        flower_cluster(parts[0], p, across, branch, twig.phase, rng)
        fruit_cluster(parts[1], p, across, branch, twig.phase, rng, dry=False)
        fruit_cluster(parts[2], p, across, branch, twig.phase, rng, dry=True)
    names = ("SpringFlowers", "SummerSamaras", "AutumnSamaras", "WinterBuds")
    return [data.object("Maple_" + name, [materials[k] for k in slots], owner)
            for data, name, slots in zip(parts, names, options)]


def dead_stub(stem):
    return Axis.make("Leader.HealedStub", 2, [(0.0, 0.09, 3.69, 0.121), (0.26, 0.20, 3.74, 0.104),
                                           (0.49, 0.25, 3.85, 0.077), (0.57, 0.28, 3.91, 0.070)], dead=True)


def ground_modules(owner, materials, seed):
    rng = random.Random(seed + 1131)
    leaf_mesh, seed_mesh, bed = [BeechMesh() for _ in range(3)]
    leaf = Leaf(Vector((0, 0, 0.012)), Vector((0, 1, 0)), Vector((1, 0, 0)), 0.146, 3, -1, 0, 0.94)
    blade(leaf_mesh, leaf, detail=2)
    tube(leaf_mesh, (Vector((0.02, -0.081, 0.004)), Vector((0.008, -0.035, 0.011)), leaf.origin),
         (0.00071, 0.0010, 0.0012), 5, -1, 0, 1, material=1)
    samara_pair(seed_mesh, Vector((0, 0, 0.004)), Vector((0, 1, 0)), Vector((1, 0, 0)), -1, 0,
                True, close=True)
    for i in range(215):
        angle = rng.uniform(0, math.tau)
        radius = rng.uniform(0.42, 3.44) * rng.uniform(0.7, 1.12)
        position = Vector((math.cos(angle) * radius, math.sin(angle) * radius, rng.uniform(0.007, 0.017)))
        forward = Vector((math.cos(angle + i), math.sin(angle + i), rng.uniform(-0.052, 0.19))).normalized()
        right = forward.cross(UP).normalized()
        if i % 3:
            leaf = Leaf(position, forward, right, rng.uniform(0.063, 0.148), i % 4, -1, 0, rng.uniform(0.64, 1.10))
            blade(bed, leaf, detail=1)
        else:
            first = len(bed.materials)
            samara_pair(bed, position, forward, right, -1, 0, True, length=rng.uniform(0.026, 0.043))
            bed.materials[first:] = [1] * (len(bed.materials) - first)
    leaf_asset = leaf_mesh.object("SYCAMORE_DRY_LEAF", [materials["MapleLitter"], materials["MapleDryVein"]], owner)
    samara = seed_mesh.object("SYCAMORE_DRY_SAMARAS", [materials["MapleDryFruit"], materials["MapleDryVein"]], owner)
    patch = bed.object("Maple_LitterPatch", [materials["MapleLitter"], materials["MapleDryFruit"]], owner)
    return leaf_asset, samara, patch


def habitat(wood, stub, owner, materials, seed):
    rng = random.Random(seed - 227)
    tree = BVHTree.FromObject(wood, bpy.context.evaluated_depsgraph_get())
    lichen, moss, fungi = [BeechMesh() for _ in range(3)]
    for i in range(360):
        theta = rng.uniform(0, math.tau)
        azimuth = Vector((math.cos(theta), math.sin(theta), 0))
        origin = azimuth * 3.6 + UP * rng.uniform(0.18, 4.5)
        center, normal, _, _ = tree.ray_cast(origin, -azimuth, 3.65)
        if center is None or (math.sin(3 * theta + center.z * 0.82) < -0.16 and rng.random() < 0.83):
            continue
        x, y = frame(normal)
        width = rng.uniform(0.009, 0.062) * (1.13 if i % 7 == 0 else 0.68)
        first = len(lichen.vertices)
        sides = 24
        amplitudes = [width * (0.91 + 0.15 * math.cos(j * math.tau / 6 + i) + rng.uniform(-0.164, 0.15)) for j in range(sides)]
        for ring, elevation in ((1, 0.00048), (0.82, 0.00095), (0.46, 0.00121)):
            for j in range(sides):
                angle = j * math.tau / sides
                ray = (x * math.cos(angle) + y * math.sin(angle)) * (ring * amplitudes[j])
                near, out, _, _ = tree.find_nearest(center + ray)
                lichen.point(near + out * (elevation * rng.uniform(0.60, 1.47)), -1, 0, 0)
        lichen.point(center + normal * rng.uniform(0.00092, 0.00158), -1, 0, 0)
        for j in range(sides):
            k = (j + 1) % sides
            for ring in (0, 1):
                a = first + ring * sides
                lichen.face((a + j, a + k, a + k + sides, a + j + sides), ((0, 0), (1, 0), (1, 1), (0, 1)),
                            int(ring == 0 and j % 4 != 1))
            lichen.face((first + 3 * sides, first + 2 * sides + j, first + 2 * sides + k), ((0.5, 0.5), (0, 0), (1, 0)))
    for i in range(480):
        theta = rng.choice((2.88, 3.59, 4.35, 5.95)) + rng.uniform(-0.47, 0.47)
        unit = Vector((math.cos(theta), math.sin(theta), 0))
        ideal = unit * rng.uniform(0.32, 1.26) + UP * rng.uniform(0.015, 0.41)
        position, normal, _, distance = tree.find_nearest(ideal)
        if distance > 0.145 or position.z < 0.016:
            continue
        tang, side = frame(normal)
        for _ in range(7):
            p = position + tang * rng.uniform(-0.014, 0.014) + side * rng.uniform(-0.016, 0.016)
            near, out, _, _ = tree.find_nearest(p)
            length = rng.uniform(0.003, 0.022)
            end = near + out * length + (tang * rng.uniform(-0.6, 0.6) + side * rng.uniform(-0.6, 0.6)) * length
            tube(moss, (near - out * 0.0018, near.lerp(end, 0.47), end), (length * 0.093, length * 0.077, length * 0.010),
                 3, -1, 0, 1, material=int(rng.random() < 0.36))
    for i in range(4):
        center = stub.points[-2] + Vector((-0.038 * i, 0.032 + i * 0.008, -0.041 - 0.020 * (i % 2)))
        width = (0.039 + i * 0.016) if i < 3 else 0.026
        rows, count = 6, 13
        start = len(fungi.vertices)
        for row in range(rows):
            radius = (row + 1) / rows
            for t in range(count):
                angle = (t / (count - 1) - 0.5) * math.pi
                curve = 1 + 0.035 * math.sin(11 * angle + 3 * radius + i) + 0.025 * math.sin(23 * angle)
                vertex = center + Vector((width * radius * curve * math.sin(angle), width * radius * curve * 0.78 * math.cos(angle),
                                          0.021 * math.sin(math.pi * radius * 0.87) - radius * 0.016))
                fungi.point(vertex, 0, 2, 0)
        for row in range(rows - 1):
            for col in range(count - 1):
                a = start + row * count + col
                fungi.face((a, a + count, a + count + 1, a + 1), ((0, 0), (0, 1), (1, 1), (1, 0)), int(row == rows - 2))
    return [lichen.object("Maple_Lichen", [materials["MapleLichen"], materials["MapleLichenRim"]], owner),
            moss.object("Maple_Moss", [materials["MapleMoss"], materials["MapleMossTip"]], owner),
            fungi.object("Maple_Fungi", [materials["MapleFungus"], materials["MapleFungusRim"]], owner)]


def anchors(primaries, roots, stub, owner):
    locator("Anchor_Ground", (0, 0, 0), owner)
    locator("Anchor_Maple_Stem", (0, -0.44, 1.65), owner, 0.08)
    locator("Anchor_Maple_Root", roots[0].at(0.42)[0], owner, 0.08)
    locator("Anchor_Maple_Perch", primaries[3].at(0.29)[0], owner)
    locator("Anchor_Maple_Fork", primaries[1].at(0.11)[0], owner)
    locator("Anchor_Maple_Decay", stub.points[-1], owner, 0.08)
    locator("Anchor_Maple_MoistBark", (-0.42, -0.34, 0.18), owner, 0.06)
    locator("Anchor_Maple_Litter", (-1.68, 0.37, 0.01), owner, 0.11)
