"""Acer pseudoplatanus axes, woody surface and paired annual growth."""

import math
import random

from mathutils import Vector

from beech_growth import BeechMesh
from oak_geometry import Axis, UP, frame


def terrain(profile, station, x, y):
    dx, dy = profile["stations"][station]
    fall = dx * x + dy * y
    if station == "Scree":
        fall -= 0.17 * math.exp(-((x + 1.43) / 0.51) ** 2 - ((y + 0.59) / 0.44) ** 2)
        fall += 0.035 * math.sin(3 * x + y) * math.sin(2.7 * y)
    if station == "Slope":
        fall += 0.052 * math.sin(1.8 * x) * math.sin(2.1 * y)
    return fall


def root_axes(profile, station):
    roots = []
    for name, guides in profile["roots"].items():
        points = []
        for x, y, z, radius in guides:
            free = min(1.0, max(0.0, (math.hypot(x, y) - 0.45) / 0.7))
            points.append((x, y, z + free * terrain(profile, station, x, y), radius))
        roots.append(Axis.make(f"Root_{name}", 1, points, root=True))
    return roots


def crown_tip(profile, point):
    bands = profile["crown_envelope"]
    height = min(profile["height"] - 0.14, max(6.7, point.z))
    radius = bands[0][1]
    for (low, small), (high, large) in zip(bands, bands[1:]):
        if low <= height <= high:
            radius = small + (large - small) * (height - low) / (high - low)
            break
    center = Vector((0.28 + 0.56 * math.sin(height * 0.42), 0.56, height))
    outward = Vector((point.x - center.x, point.y - center.y, 0))
    theta = math.atan2(outward.y, outward.x)
    radius *= 1 + 0.071 * math.cos(3 * theta + 0.53 * height) + 0.054 * math.sin(5 * theta - 0.26 * height)
    if outward.length > radius:
        outward *= (radius + (outward.length - radius) * 0.15) / outward.length
    return center + outward


def grow(profile, station):
    rng = random.Random(profile["seed"])
    leader = Axis.make("Leader", 0, profile["trunk"])
    primaries = [leader] + [Axis.make(name, 1, points, phase=(0.61803399 * index) % 1)
                           for index, (name, points) in enumerate(profile["limbs"].items(), start=1)]
    roots = root_axes(profile, station)
    levels = {2: [], 3: [], 4: []}
    parents = primaries
    for order in levels:
        for parent in parents:
            available = (6, 8) if order == 2 else (4, 6) if order == 3 else (2, 3)
            pairs = rng.randint(*available)
            phase = rng.uniform(-0.45, 0.45)
            start = 0.48 if parent.order == 0 else 0.14 if order == 2 else 0.20
            for pair in range(pairs):
                fraction = start + (0.98 - start) * ((pair + rng.uniform(0.27, 0.72)) / pairs) ** 0.87
                origin, heading, radius = parent.at(fraction)
                across, radial = frame(heading)
                angle = phase + pair * (math.pi / 2 + 0.04)
                plane = across * math.cos(angle) + radial * math.sin(angle)
                for side in (-1, 1):
                    # Suppressed buds break symmetry on old wood. Current shoots retain pairs.
                    if order <= 3 and rng.random() < (0.21 if order == 2 else 0.11):
                        continue
                    lower, upper = ((2.36, 4.85), (0.94, 2.16), (0.29, 0.83))[order - 2]
                    length = rng.uniform(lower, upper) * (1.13 - 0.37 * fraction)
                    if order == 2 and pair == 1 and origin.z > 12:
                        length *= 1.19
                    outward = Vector((origin.x - 0.2, origin.y - 0.55, 0))
                    if outward.length > 0.001:
                        outward.normalize()
                    direct = (heading * rng.uniform(0.33, 0.82) + plane * side * rng.uniform(0.72, 1.22)
                              + UP * rng.uniform(-0.19, 0.42) + outward * (0.61 if order == 2 else 0.22)).normalized()
                    tip = crown_tip(profile, origin + direct * length)
                    if (tip - origin).length < length * 0.28:
                        tip = crown_tip(profile, origin + (heading * 0.35 + plane * side * 0.76 + UP * 0.3).normalized() * length)
                    if (tip - origin).length < 0.09:
                        continue
                    root = origin - heading * (radius * 0.24)
                    inflection = plane * side * length * rng.uniform(0.035, 0.14)
                    r0 = radius * rng.uniform(0.25, 0.44)
                    r0 = min(r0, 0.0039 if order == 4 else 0.027 if order == 3 else 0.145)
                    r0 = max(r0, 0.00068 if order == 4 else 0.0012)
                    points = [(*root, r0), (*(origin.lerp(tip, 0.34) + inflection - UP * length * 0.063), r0 * 0.71),
                              (*(origin.lerp(tip, 0.72) + inflection * 0.42), r0 * 0.38),
                              (*tip, max(0.00029, r0 * 0.125))]
                    name = f"{parent.name}.{pair + 1:02d}{'L' if side < 0 else 'R'}"
                    child = Axis.make(name, order, points, parent.base, (parent.phase + rng.uniform(0.016, 0.14)) % 1)
                    levels[order].append(child)
        parents = levels[order]
    return primaries, roots, levels


def family(axis, indices):
    return -1 if axis.root else indices[axis.name.split(".", 1)[0]]


def sweep(data, axis, sides, index, step=1, simple=False):
    """Use a transported section frame and a seam on a full texture repeat."""
    rows = list(range(0, len(axis.points) - 1, step)) + [len(axis.points) - 1]
    first = len(data.vertices)
    turns = max(1, round(math.tau * axis.radii[len(axis.radii) // 4] / 0.96))
    offset = axis.phase * 0.79
    right = None
    for row in rows:
        point = axis.points[row]
        direction = (axis.points[min(row + 1, len(axis.points) - 1)] - axis.points[max(0, row - 1)]).normalized()
        right = frame(direction)[0] if right is None else (right - direction * right.dot(direction)).normalized()
        y_axis = direction.cross(right)
        distance = axis.lengths[row]
        for side in range(sides):
            angle = math.tau * side / sides
            shape = 0.025 * math.cos(3 * angle + distance * 0.49)
            shape += 0.022 * math.sin(5 * angle - 0.64 * distance)
            if axis.order == 0:
                shape += 0.092 * math.sin(5 * angle - distance * 0.37) * math.exp(-max(0, point.z) * 0.91)
                for z, azimuth, width in ((1.39, 2.95, 0.23), (3.65, 0.1, 0.17), (5.43, 4.9, 0.16)):
                    rotation = math.atan2(math.sin(angle - azimuth), math.cos(angle - azimuth))
                    scar = (rotation / width) ** 2 + ((point.z - z - rotation * 0.37) / (width * 1.28)) ** 2
                    shape += 0.080 * math.exp(-scar * 0.54) - 0.052 * math.exp(-scar * 4.0)
            if simple:
                shape *= 0.48
            oval = 0.76 + 0.10 * math.cos(distance * 1.77) if axis.root else 1.0
            normal = right * math.cos(angle) + y_axis * math.sin(angle) * oval
            data.point(point + normal * axis.radii[row] * (1 + shape), index, axis.order, axis.phase)
    for ring, (a, b) in enumerate(zip(rows, rows[1:])):
        va, vb = axis.lengths[a] / 1.2, axis.lengths[b] / 1.2
        base = first + ring * sides
        for side in range(sides):
            following = (side + 1) % sides
            u, v = offset + turns * side / sides, offset + turns * (side + 1) / sides
            data.face((base + side, base + following, base + following + sides, base + side + sides),
                      ((u, va), (v, va), (v, vb), (u, vb)))
    for top in (False, True):
        cap = len(data.vertices)
        data.point(axis.points[-1 if top else 0], index, axis.order, axis.phase)
        ring = first + (len(rows) - 1) * sides if top else first
        for side in range(sides):
            following = (side + 1) % sides
            a, b = (side, following) if top else (following, side)
            uv = [(0.5 + 0.45 * math.cos(math.tau * i / sides), 0.5 + 0.45 * math.sin(math.tau * i / sides)) for i in (a, b)]
            data.face((cap, ring + a, ring + b), ((0.5, 0.5), *uv))
