"""Viviparous fruit, four-petalled cymes and intertidal epibionts."""

import math
import random

from mathutils import Vector
from mathutils.bvhtree import BVHTree

from mangrove_canopy import organ_tube
from mangrove_growth import MangroveMesh
from mangrove_materials import atlas_uv
from oak_geometry import UP, frame


def propagule(data, node, family, phase, length, young=False, detached=False):
    direction = Vector((0.08 * math.sin(phase * 5), 0.103 * math.cos(phase * 6), -1)).normalized()
    if detached:
        direction = Vector((0.16, 0.98, -0.017)).normalized()
    side = frame(direction)[0]
    if not detached:
        elbow = node + direction * 0.024 + side * 0.016
        sepal = elbow + direction * 0.025
        organ_tube(data, [node, elbow, sepal], [0.00155, 0.00118, 0.00205], 8, 0, family, phase)
        organ_tube(data, [sepal - direction * 0.004, sepal, sepal + direction * 0.009],
                   [0.0046, 0.0103, 0.0074], 16, 2, family, phase)
        for i in range(4):
            angle = math.tau * (i / 4 + phase)
            ray = side * math.cos(angle) + direction.cross(side) * math.sin(angle)
            petal(data, sepal + ray * 0.004, (ray * 0.64 + direction * 0.77).normalized(),
                  direction.cross(ray).normalized(), 0.011, 0.0035, 2, family, phase)
        fruit = sepal + direction * 0.004
        sections = (0.0, 0.22, 0.44, 0.74, 1.0)
        organ_tube(data, [fruit + direction * (0.025 * t) for t in sections],
                   [0.0070, 0.0103, 0.0095, 0.0066, 0.0044], 16, 4, family, phase)
        base = fruit + direction * 0.0235
    else:
        base = node - direction * (length * 0.5)
    spans = (0.0, 0.07, 0.18, 0.31, 0.52, 0.71, 0.84, 0.94, 0.985, 1.0)
    points = [base + direction * (t * length) + side * (0.012 * math.sin(t * 2.15) * t) for t in spans]
    radii = [0.0034, 0.0041, 0.0045, 0.0050, 0.0062, 0.00605, 0.00492, 0.00305, 0.00152, 0.00028]
    if young:
        radii = [r * 0.79 for r in radii]
    organ_tube(data, points, radii, 16, 5 if young else 6, family, phase, order=5)
    return base.lerp(points[-1], 0.48)


def petal(data, base, forward, across, length, halfwidth, cell, family, phase):
    normal = across.cross(forward).normalized()
    rows = ((0, 0.31), (0.24, 0.88), (0.53, 1), (0.76, 0.74), (1, 0.055))
    start = len(data.vertices)
    for t, width in rows:
        for s in (-1, 0, 1):
            bend = math.sin(math.pi * t) * (0.19 - 0.18 * abs(s)) - 0.19 * t**2
            point = base + forward * (t * length) + across * (s * width * halfwidth) + normal * (bend * length)
            data.point(point, family, 5, phase, 0.4)
    for row in range(len(rows) - 1):
        t0, t1 = rows[row][0], rows[row+1][0]
        for col in (0, 1):
            a = start + row * 3 + col
            u0, u1 = col * 0.5, (col + 1) * 0.5
            uv = ((u0, t0), (u1, t0), (u1, t1), (u0, t1))
            data.face((a, a+1, a+4, a+3), tuple(atlas_uv(point, cell, 3) for point in uv))


def blossom(data, base, heading, family, phase, open_flower):
    across, back = frame(heading)
    if not open_flower:
        organ_tube(data, [base, base + heading * 0.005, base + heading * 0.011],
                   [0.0023, 0.0032, 0.00013], 10, 2, family, phase)
        return
    for k in range(4):
        theta = math.tau * (k / 4 + phase)
        rad = across * math.cos(theta) + back * math.sin(theta)
        section = heading.cross(rad).normalized()
        petal(data, base, (rad * 0.89 + heading * 0.48).normalized(), section, 0.0115, 0.0030, 2, family, phase)
        theta += math.pi / 4
        rad = across * math.cos(theta) + back * math.sin(theta)
        section = heading.cross(rad).normalized()
        petal(data, base + heading * 0.0011, (rad * 0.78 + heading * 0.55).normalized(), section,
              0.0087, 0.00135, 3, family, phase)
    organ_tube(data, [base, base + heading * 0.0029, base + heading * 0.0042],
               [0.00225, 0.0018, 0.00035], 10, 2, family, phase)
    for k in range(8):
        a = k * math.tau / 8
        rad = across * math.cos(a) + back * math.sin(a)
        start = base + rad * 0.0011
        tip = start + heading * 0.0037 + rad * 0.0015
        organ_tube(data, [start, tip - heading * 0.00042, tip],
                   [0.00019, 0.00045, 0.00017], 5, 3, family, phase)


def cyme(data, node, family, phase, both_open=False):
    aim = Vector((0.71, -0.55, 0.27)).normalized()
    a, _ = frame(aim)
    fork = node + aim * 0.032
    organ_tube(data, [node, fork], [0.00125, 0.00080], 7, 0, family, phase)
    for side in (-1, 1):
        heading = (aim + a * (side * 0.91) + UP * 0.39).normalized()
        base = fork + heading * 0.0095
        organ_tube(data, [fork, base], [0.00078, 0.00062], 6, 0, family, phase)
        blossom(data, base, heading, family, phase, side > 0 or both_open)
    return fork


def reproduce(shoots, owner, library, material, seed):
    rng = random.Random(seed + 95)
    favored = Vector((-2.6, -2.48, 6.73))
    closest = min(shoots, key=lambda shoot: (shoot.axil-favored).length_squared)
    picks = [closest]
    candidates = sorted(shoots, key=lambda shoot: (
        (1.04 - max(0, min(1, (8.9-shoot.axil.z) / 3.8))) + rng.random() * 1.5))
    for shoot in candidates:
        if all((shoot.axil - previous.axil).length_squared > 0.43**2 for previous in picks):
            picks.append(shoot)
        if len(picks) >= 38:
            break
    fruit, flower = MangroveMesh(), MangroveMesh()
    best = None
    for i, shoot in enumerate(picks):
        p = shoot.axil
        if i < 26:
            young = i % 4 == 2
            length = rng.uniform(0.096, 0.142) if young else rng.uniform(0.185, 0.257)
            center = propagule(fruit, p, shoot.family, shoot.axis.phase, length, young)
            if i == 0:
                best = center
        else:
            cyme(flower, p, shoot.family, shoot.axis.phase, both_open=i % 3 == 0)
    fruit_obj = fruit.object("Attached_Propagules", [material], owner)
    flower_obj = flower.object("Attached_Cymes", [material], owner)
    flower_obj.hide_render = True
    flower_obj.hide_set(True)
    for name, young in (("Propagule_Mature", False), ("Propagule_Immature", True)):
        data = MangroveMesh()
        propagule(data, Vector((0, 0, 0)), -1, 0.5, 0.117 if young else 0.235, young)
        data.object(name, [material], library)
    data = MangroveMesh()
    cyme(data, Vector((0, 0, 0)), -1, 0.34, both_open=True)
    data.object("Cyme_FlowerAndBud", [material], library)
    floating_data = MangroveMesh()
    propagule(floating_data, Vector((0, 0, 0)), -1, 0.65, 0.236, detached=True)
    floating = floating_data.object("PROP_RED_MANGROVE_FLOATING_01", [material], library)
    return [fruit_obj, flower_obj], floating, best, closest


def patch(data, bvh, center, normal, size, rng):
    a, b = frame(normal)
    center_id = len(data.vertices)
    data.point(center + normal * 0.00085, -1, 1, 0)
    rim = []
    for i in range(11):
        turn = math.tau * i / 11
        d = size * rng.uniform(0.66, 1.18)
        candidate = center + d * (math.cos(turn) * a + math.sin(turn) * b)
        position, outward, _, distance = bvh.find_nearest(candidate)
        if outward is None or outward.dot(normal) < 0.15 or distance > size:
            return
        rim.append((position + outward * 0.00055, (0.5+0.47 * math.cos(turn), 0.5+0.47 * math.sin(turn))))
    for point, _ in rim:
        data.point(point, -1, 1, 0)
    for i, (_, uv) in enumerate(rim):
        j = (i+1) % len(rim)
        data.face((center_id, center_id+1+i, center_id+1+j), tuple(atlas_uv(item, 7, 3) for item in ((0.5, 0.5), uv, rim[j][1])))


def epibionts(wood, roots, collection, material, seed):
    rng = random.Random(seed + 67)
    bvh = BVHTree.FromPolygons([vertex.co for vertex in wood.data.vertices],
                              [tuple(face.vertices) for face in wood.data.polygons])
    data = MangroveMesh()
    visited = {"Root_SouthSill", "Root_CreekArch", "Root_TideArch", "Root_WestBank", "Root_BankArch", "Root_Divergence"}
    for axis in roots:
        if axis.name not in visited:
            continue
        for _ in range(29):
            point, direction, radius = axis.at(rng.uniform(0.67, 0.95))
            if not 0.002 < point.z < 0.59:
                continue
            a, b = frame(direction)
            angle = rng.uniform(0, math.tau)
            radial = a * math.cos(angle) + b * math.sin(angle)
            surface, normal, _, gap = bvh.find_nearest(point + radial * (radius + 0.015))
            if gap > 0.045 or normal.dot(radial) < 0.27:
                continue
            patch(data, bvh, surface, normal, rng.uniform(0.009, 0.023), rng)
            if axis.name in {"Root_SouthSill", "Root_CreekArch", "Root_TideArch"} and rng.random() < 0.34:
                r = rng.uniform(0.003, 0.0062)
                # A funnel leaves an actual aperture in the shell at close range.
                lifts = (-0.0013, r * 0.23, r * 0.91, r * 0.98, r * 0.53)
                organ_tube(data, [surface + h * normal for h in lifts],
                           [r, r * 0.92, r * 0.56, r * 0.44, r * 0.36], 9, 8, -1, rng.random(), 1)
    return data.object("Epibionts_Intertidal", [material], collection)
