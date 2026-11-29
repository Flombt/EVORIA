"""Species-specific structure for a mature, open-grown European silver fir."""

from dataclasses import dataclass
from bisect import bisect_right
import math
import random

import bpy
from mathutils import Vector

from oak_geometry import Axis, GOLDEN_ANGLE, MeshData, UP, frame


TAU = math.tau
ROOT_STATIONS = ("Flat", "Slope", "Rocky")


def radial(angle):
    return Vector((math.cos(angle), math.sin(angle), 0))


def site_height(x, y, station):
    if station == "Flat":
        return 0.0
    if station == "Slope":
        return 0.19 * x - 0.095 * y + 0.074 * math.sin(2.4 * x) * math.cos(1.7 * y)
    return (0.089 * math.sin(1.5 * x + 0.45 * y) + 0.045 * math.sin(3.1 * y - 0.7 * x)
            + 0.14 * math.exp(-((x - 1.8)**2 + (y + 0.24)**2) * 2.4))


def stem_at(stem, z):
    i = max(0, min(len(stem.points) - 2, bisect_right(stem.points, z, key=lambda p: p.z) - 1))
    a, b = stem.points[i:i + 2]
    t = (z - a.z) / (b.z - a.z)
    return a.lerp(b, t), stem.radii[i] * (1 - t) + stem.radii[i + 1] * t


def axis(name, order, controls, rng, overrides, root=False, dead=False):
    return Axis.make(name, order, overrides.get(name, controls), phase=rng.random(), root=root, dead=dead)


def roots(profile, station, overrides=()):
    rng = random.Random(profile["seed"] + 87)
    overrides = dict(overrides)
    result = []
    for i, (azimuth, length, radius, height) in enumerate(profile["roots"]):
        outward, tangent = radial(azimuth), radial(azimuth + math.pi / 2)
        direction_change = rng.uniform(-0.19, 0.24)
        controls = []
        for t, inset, depth, width in (
            (0.16, 0.0, 0.181, 1.18), (0.32, 0.15, -0.018, 0.91),
            (0.56, 0.55, -0.072, 0.61), (0.79, 0.94, -0.135, 0.28), (1.0, 1.0, -0.31, 0.045)
        ):
            x, y, _ = length * (outward * t + tangent * inset * direction_change)
            z = site_height(x, y, station) + depth + height * (1 - 0.8 * t)
            controls.append((x, y, z, radius * width))
        root = axis(f"Root_{i:02}", 1, controls, rng, overrides, root=True)
        result.append(root)
        if i in {0, 2, 4}:
            point, forward, width = root.at(0.48)
            side = radial(azimuth + (-0.72 if i == 2 else 0.66))
            tip = point + side * rng.uniform(0.34, 0.62)
            tip.z = site_height(tip.x, tip.y, station) - 0.21
            mid = point.lerp(tip, 0.53) + forward * 0.055
            result.append(axis(root.name + ".Fork", 2, [
                (*point, width * 0.66), (*mid, width * 0.37), (*tip, 0.009)
            ], rng, overrides, root=True))
    return result


def scaffolds(profile, overrides=()):
    overrides = dict(overrides)
    rng = random.Random(profile["seed"])
    stem = axis("Stem", 0, profile["stem"], rng, overrides)
    limbs = []
    for tier, (z, count, span) in enumerate(profile["tiers"]):
        phase = tier * GOLDEN_ANGLE * 0.43 + rng.uniform(-0.34, 0.34)
        for slot in range(count):
            turn = phase + slot * TAU / count + rng.uniform(-0.25, 0.27)
            outward, lateral = radial(turn), radial(turn + math.pi / 2)
            height = z + rng.uniform(-0.49, 0.41) * min(1, span)
            height += (0.27 * math.sin(turn * 1.6 + tier * 0.44)) * min(1, span * 0.7)
            p, radius = stem_at(stem, height)
            # The light-facing sector carries longer, slightly higher boughs.
            strength = 1 + 0.13 * math.cos(turn + 0.69) + 0.063 * math.cos(2 * turn - tier * 0.46)
            length = min(5.92, span * strength * rng.uniform(0.73, 1.06))
            if tier < 12 and (slot + tier * 3) % 13 == 0:
                length *= 0.66
            drop = rng.uniform(0.14, 0.62) * min(1, length / 3.0)
            lift = rng.uniform(0.08, 0.91) * min(1, length / 2.2) + max(0, tier - 8) * 0.012
            kink = rng.uniform(-0.43, 0.45) * min(1, length / 3)
            size = min(radius * 0.64, length * rng.uniform(0.022, 0.032))
            start = p + outward * radius * 0.39
            controls = []
            for t in (0.0, 0.056, 0.16, 0.36, 0.58, 0.77, 0.92, 1.0):
                point = start + outward * (length * t) + lateral * (kink * math.sin(t * 2.7))
                point.z += -drop * math.sin(t * 2.54) + lift * t**2.1 + size * 0.35 * math.sin(t * 14)
                r = size * ((1 - t)**1.19 * (1 + 0.24 * math.exp(-t * 35))) + 0.0016
                controls.append((*point, r))
            limbs.append(axis(f"Bough_{tier:02}_{slot}", 1, controls, rng, overrides))
    for i, (height, azimuth, extent, lift) in enumerate(((1.94, -0.72, 0.37, 0.04),
                                                          (3.12, 1.91, 0.51, 0.11),
                                                          (4.15, -2.24, 0.91, -0.12),
                                                          (5.63, -1.23, 0.77, 0.03))):
        p, radius = stem_at(stem, height)
        out = radial(azimuth)
        start = p + out * radius * 0.59
        end = start + out * extent + UP * lift
        limbs.append(axis(f"Stub_{i:02}", 1, [
            (*start, 0.087), (*(start.lerp(end, 0.28) - UP * 0.083), 0.061), (*end, 0.022)
        ], rng, overrides, dead=True))
    return stem, limbs


@dataclass
class Shoot:
    position: Vector
    forward: Vector
    side: Vector
    length: float
    variant: int
    family: int
    branch_fraction: float
    near: bool
    season_tip: bool


def spray(position, direction, length, cell, family, along, near, tip, rng):
    across = UP.cross(direction).normalized()
    if across.length_squared < 0.5:
        across = Vector((0, 1, 0))
    across = (across - direction * across.dot(direction)).normalized()
    b = direction.cross(across)
    roll = rng.uniform(-0.67, 0.59) if cell < 3 else rng.uniform(-0.9, 0.9)
    side = (across * math.cos(roll) + b * math.sin(roll)).normalized()
    return Shoot(position, direction, side, length, cell, family, along, near, tip)


def canopy(profile, stem, limbs, overrides=()):
    overrides = dict(overrides)
    rng = random.Random(profile["seed"] + 511)
    branches, shoots, cone_sites = [], [], []
    for family, bough in enumerate(limbs, start=1):
        if bough.dead:
            continue
        length = bough.lengths[-1]
        height = bough.points[0].z
        mass = 1.07 - 0.16 * (height / 34)
        n = max(2, round(length * 3.25))
        for k in range(n):
            t = 0.21 + (k + rng.uniform(-0.21, 0.32)) / n * 0.76
            if t < 0.64 and rng.random() < (0.20 if height < 15 else 0.11):
                continue
            point, forward, radius = bough.at(t)
            across = UP.cross(forward).normalized()
            sign = -1 if k % 2 == 0 else 1
            spread = math.sin(math.pi * (t * 0.78 + 0.19))**0.78
            size = (0.28 + length * 0.232 * spread) * mass * rng.uniform(0.68, 1.53)
            size *= min(1.0, 0.49 + length * 0.31)
            angle = rng.uniform(0.52, 1.12)
            direction = (forward * math.cos(angle) + across * math.sin(angle) * sign).normalized()
            advance = direction * size
            dip = rng.uniform(-0.31, 0.32) * size
            tip_lift = rng.uniform(0.17, 0.42) * size
            side_wave = across * rng.uniform(-0.22, 0.23) * size
            base_radius = min(radius * 0.71, 0.019 * size + 0.004)
            secondary = axis(f"{bough.name}.Lateral_{k:02}", 2, [
                (*point, base_radius),
                (*(point + advance * 0.31 + UP * dip * 0.5), base_radius * 0.73),
                (*(point + advance * 0.69 + UP * dip + side_wave), base_radius * 0.33),
                (*(point + advance + UP * (dip + tip_lift)), 0.0015)
            ], rng, overrides)
            branches.append((secondary, family, t, bough.name))
            count = max(3, round(size * 10.4))
            for j in range(count + 1):
                f = 0.22 + min(1, (j + rng.uniform(-0.14, 0.26)) / count) * 0.78
                now, ahead, _ = secondary.at(f)
                cross = UP.cross(ahead).normalized()
                flank = (-1 if (j + k) % 2 else 1) * rng.uniform(0.39, 0.97)
                if j == count:
                    flank *= 0.32
                heading = (ahead + cross * flank + UP * rng.uniform(-0.25, 0.49)).normalized()
                extent = rng.uniform(0.20, 0.39) * (1.12 - 0.34 * f) * min(1, 0.60 + length * 0.34)
                near = now.z < 8.75 and math.hypot(now.x, now.y) > 2.35
                cell = rng.randrange(3) if height < 19 else rng.choice((0, 2, 3, 3, 4))
                shoots.append(spray(now, heading, extent, cell, family, t, near, j == count, rng))
                if height > 24.5 and t > 0.39 and k % 3 == 1 and j == 2 and rng.random() < 0.44:
                    cone_sites.append((now, family, t, rng.uniform(0.88, 1.13)))
                # One independently directed subsidiary tuft keeps the spray from reading as a flat comb at tree scale.
                if size > 0.70 and j % 3 == 1:
                    inner = (ahead - cross * flank * 0.7 + UP * rng.uniform(-0.40, 0.22)).normalized()
                    shoots.append(spray(now, inner, extent * rng.uniform(0.65, 0.92), cell, family, t, near, False, rng))
        for index, t in enumerate((0.72, 0.81, 0.88, 0.95, 1.0)):
            point, direction, _ = bough.at(t)
            heading = (direction + UP * rng.uniform(0.05, 0.49) + UP.cross(direction) *
                       rng.uniform(-0.57, 0.57)).normalized()
            size = min(0.32, 0.16 + length * 0.045) * rng.uniform(0.84, 1.18)
            cell = rng.randrange(3) if height < 20 else rng.choice((3, 4))
            shoots.append(spray(point, heading, size, cell, family, t, point.z < 9.3, index == 4, rng))
    for i in range(25):
        t = i / 24
        point, _ = stem_at(stem, 32.80 + 1.20 * t)
        direction = (radial(i * GOLDEN_ANGLE + 0.39) * (0.88 - 0.58 * t) + UP * (0.29 + t * 0.59)).normalized()
        shoots.append(spray(point, direction, 0.185 - t * 0.136, i % 2 + 3, 0, 1.0, False, True, rng))
    return branches, shoots, cone_sites


def guides(owner, stem, limb_axes, root_axes, branches):
    metadata = {a.name: (0, "Stem", 34) for a in limb_axes}
    metadata.update({a.name: (0, a.name.split(".")[0] if "." in a.name else "Stem", 65) for a in root_axes})
    metadata.update({a.name: (family, parent, 9) for a, family, _, parent in branches})
    metadata[stem.name] = (-1, "", 78)
    for a in [stem, *limb_axes, *root_axes, *(entry[0] for entry in branches)]:
        data = bpy.data.curves.new(a.name, "CURVE")
        data.dimensions = "3D"
        curve = data.splines.new("BEZIER")
        curve.bezier_points.add(len(a.guides) - 1)
        for point, (x, y, z, radius) in zip(curve.bezier_points, a.guides):
            point.co = (x, y, z)
            point.handle_left_type = point.handle_right_type = "AUTO"
            point.radius = radius
        obj = bpy.data.objects.new(a.name, data)
        owner.objects.link(obj)
        family, parent, age = metadata[a.name]
        tangent = (a.points[1] - a.points[0]).normalized()
        obj["parent_axis"] = parent
        obj["branch_family"] = family
        obj["branch_order"] = a.order
        obj["tangent"] = list(tangent)
        obj["apparent_age_years"] = age if a.order != 1 or a.root else max(4, int(age * (1.2 - a.points[0].z / 36)))
        obj["flexion_weight"] = 0.0 if a.root else min(1.0, a.order * 0.4 + max(0, a.points[0].z) / 170)
        obj["generated_control_points"] = [coordinate for guide in a.guides for coordinate in guide]
    owner.hide_render = True
    owner.hide_viewport = True


def read_guides(path):
    with bpy.data.libraries.load(str(path), link=False) as (existing, loaded):
        loaded.collections = ["SOURCE_GUIDES"] if "SOURCE_GUIDES" in existing.collections else []
    if not loaded.collections:
        raise ValueError(f"SOURCE_GUIDES is missing from {path}")
    owner = loaded.collections[0]
    values = {}
    has_stem = False
    for obj in owner.objects:
        if obj.type != "CURVE":
            continue
        has_stem |= obj.name == "Stem"
        authored = [(*(obj.matrix_world @ p.co), p.radius) for p in obj.data.splines[0].bezier_points]
        baseline = obj.get("generated_control_points", [])
        flat = [coordinate for guide in authored for coordinate in guide]
        if len(flat) != len(baseline) or any(abs(a - b) > 0.00001 for a, b in zip(flat, baseline)):
            values[obj.name] = authored
    for obj in list(owner.objects):
        data = obj.data
        curve = obj.type == "CURVE"
        bpy.data.objects.remove(obj, do_unlink=True)
        if curve and data.users == 0:
            bpy.data.curves.remove(data)
    bpy.data.collections.remove(owner)
    if not has_stem:
        raise ValueError(f"Stem guide is missing from {path}")
    return values


class FirMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.families = []
        self.along = []
        self.flex = []

    def add(self, point, family=0, along=0.0, flex=0.0, wet=0.0):
        self.vertices.append(point)
        self.families.append(family)
        self.along.append(along)
        self.flex.append(flex)
        rise = min(1.0, max(0, point[2] - 2.5) / 31.5)
        self.colors.append((rise**1.33, along, (family * 0.6180339887) % 1, max(flex, wet)))


def sweep(data, a, sides, stride, material=0, family=0, along=None, exposed_end=None):
    rows = list(range(0, len(a.points) - 1, stride)) + [len(a.points) - 1]
    start = len(data.vertices)
    ends = a.lengths[-1]
    tiles = max(1, round(TAU * a.radii[len(a.radii) // 3] / 1.38))
    shift = a.phase * 0.97
    right = None
    for row in rows:
        p = a.points[row]
        tangent = (a.points[min(row + 1, len(a.points) - 1)] - a.points[max(row - 1, 0)]).normalized()
        right = frame(tangent)[0] if right is None else (right - tangent * right.dot(tangent)).normalized()
        normal = tangent.cross(right)
        dist = a.lengths[row]
        for k in range(sides):
            theta = k * TAU / sides + 0.036 * math.sin(dist * 0.65 + 6 * a.phase)
            r = a.radii[row]
            wrinkles = (0.026 * math.sin(3 * theta + 0.48 * dist) + 0.014 * math.sin(7 * theta - 0.72 * dist)
                        + 0.009 * math.cos(11 * theta - dist * 1.78))
            if a.order == 0:
                phase = dist * 0.75 + 2 * math.sin(dist * 0.15)
                wrinkles += (0.028 * math.cos(4 * theta - phase) + 0.032 * math.sin(6 * theta - phase)) * math.exp(
                    -max(0, p.z) * 0.35)
                # Closed branch scars redirect the wood on the lower fût.
                for z, angle, width in ((0.88, 1.02, 0.21), (1.66, 0.21, 0.25), (2.76, -1.02, 0.18), (3.77, 2.44, 0.19)):
                    azimuth = math.remainder(theta - angle, TAU) / width
                    vertical = (p.z - z - 0.031 * azimuth) / (width * 0.69)
                    d = azimuth**2 + vertical**2
                    wrinkles += 0.048 * math.exp(-0.45 * d) - 0.028 * math.exp(-((d - 0.7) / 0.44)**2)
            elongation = 0.77 + 0.09 * math.sin(dist * 3.2) if a.root else 1.0
            point = p + (right * math.cos(theta) + normal * (math.sin(theta) * elongation)) * r * (1 + wrinkles)
            if a.dead and row == rows[-1]:
                point += tangent * (0.012 * math.sin(theta * 5) + 0.008 * math.sin(theta * 3 + 1))
            data.add(point, family, dist / ends if along is None else along)
    for ring, (lo, hi) in enumerate(zip(rows, rows[1:])):
        v0, v1 = shift + a.lengths[lo] / 1.38, shift + a.lengths[hi] / 1.38
        for k in range(sides):
            next_k = (k + 1) % sides
            corner = start + sides * ring
            u0, u1 = shift + k * tiles / sides, shift + (k + 1) * tiles / sides
            data.face((corner + k, corner + next_k, corner + sides + next_k, corner + sides + k),
                      ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), material)
    for end in (False, True):
        index = len(data.vertices)
        p = a.points[-1 if end else 0].copy()
        if end and a.dead:
            p -= (p - a.points[-2]).normalized() * 0.008
        data.add(p, family, (1.0 if end else 0.0) if along is None else along)
        ring = start + (len(rows) - 1) * sides if end else start
        for k in range(sides):
            nex = (k + 1) % sides
            corners = (k, nex) if end else (nex, k)
            uv = [(0.5 + 0.48 * math.cos(TAU * c / sides), 0.5 + 0.48 * math.sin(TAU * c / sides)) for c in corners]
            data.face((index, ring + corners[0], ring + corners[1]), ((0.5, 0.5), *uv),
                      exposed_end if end and exposed_end is not None else material)
