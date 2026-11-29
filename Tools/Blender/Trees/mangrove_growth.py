"""Meter-scale growth of the Rhizophora mangle hero, with named editable axes."""

import math
import random

import bpy
import numpy as np
from mathutils import Vector

from beech_growth import attach_families
from oak_geometry import Axis, MeshData, UP, frame


def ground_height(x, y, station):
    if station == "flat":
        return 0.0
    if station == "slope":
        return 0.091 * x - 0.058 * y + 0.055 * math.sin(1.4 * x - 0.7 * y)
    channel = -0.26 * math.exp(-((x + 2.35) / 1.55) ** 2 - ((y + 2.5) / 2.8) ** 2)
    return 0.058 * math.sin(0.71 * x + 0.43 * y) * math.cos(0.82 * y) + channel + 0.025


def fixed_axes(profile):
    trunk = Axis.make("Trunk", 0, profile["trunk"], phase=0.37)
    scaffold = [trunk]
    parents = {trunk.name: ""}
    for index, (name, guides) in enumerate(profile["limbs"].items()):
        scaffold.append(Axis.make(name, 1, guides, phase=(0.61 * (index + 1)) % 1))
        parents[name] = trunk.name
    roots = []
    for index, (name, record) in enumerate(profile["roots"].items()):
        key = "Root_" + name
        source = record["parent"]
        root_parent = source in profile["roots"]
        roots.append(Axis.make(key, 2 if root_parent else 1, record["points"], phase=(0.29 + index * 0.618) % 1, root=True))
        parents[key] = "Root_" + source if root_parent else source
    return scaffold, roots, parents


def grow_roots(profile, primary, parents, rng):
    """Branch from the outside of young arches, with increasingly vertical daughters."""
    daughters = []
    for axis in primary:
        sites = profile["root_forks"].get(axis.name.removeprefix("Root_"), ())
        for index, portion in enumerate(sites):
            start, tangent, radius = axis.at(portion)
            azimuth = math.atan2(start.y, start.x) + rng.choice((-1, 1)) * rng.uniform(0.26, 1.24)
            heading = Vector((math.cos(azimuth), math.sin(azimuth), 0))
            reach = min(1.83, max(0.25, start.z * rng.uniform(0.39, 0.85)))
            end = start + heading * reach
            ellipse = math.hypot(end.x / 3.53, end.y / 3.25)
            if ellipse > 1:
                end.x /= ellipse
                end.y /= ellipse
            end.z = rng.uniform(-0.70, -0.52)
            bend = Vector((-heading.y, heading.x, 0)) * rng.uniform(-0.24, 0.24)
            middle = start.lerp(end, 0.46) + bend
            middle.z += min(0.29, start.z * 0.12)
            near_soil = start.lerp(end, 0.78) + 0.65 * bend
            near_soil.z = max(0.08, near_soil.z)
            r = radius * rng.uniform(0.38, 0.68)
            initial = start.lerp(middle, 0.22) - 0.065 * tangent
            guides = [(*start, r), (*initial, r * 0.91), (*middle, r * 0.68),
                      (*near_soil, r * 0.56), (*end, max(0.007, r * 0.39))]
            child = Axis.make(f"{axis.name}.{index:02d}", axis.order + 1, guides, phase=rng.random(), root=True)
            parents[child.name] = axis.name
            daughters.append(child)
    laterals = []
    for index, axis in enumerate(daughters):
        if index % 2 or axis.lengths[-1] < 1.25:
            continue
        start, direction, radius = axis.at(rng.uniform(0.42, 0.69))
        side = frame(direction)[0] * rng.uniform(-0.38, 0.38)
        end = start + side + Vector((0.12, 0.07, 0))
        end.z = -0.58
        middle = start.lerp(end, 0.48) + side * 0.2
        guide = [(*start, radius * 0.52), (*middle, radius * 0.36), (*end, 0.0048)]
        lateral = Axis.make(axis.name + ".F", axis.order + 1, guide, phase=rng.random(), root=True)
        parents[lateral.name] = axis.name
        laterals.append(lateral)
    return daughters + laterals


def fit_crown(point, profile):
    center_x, center_y = profile["crown_center"]
    dx, dy = point.x - center_x, point.y - center_y
    rx, ry = profile["crown_radii"]
    height = point.z / profile["height"]
    # The slowly tapering dome has room for leaves above the terminal buds.
    factor = 1.0 - 1.35 * max(0, height - 0.77) ** 1.4
    distance = math.hypot(dx / rx, dy / ry) / factor
    if distance > 1.0:
        point.x = center_x + dx / distance
        point.y = center_y + dy / distance
    ridge = (profile["height"] - 0.86 + 0.48 * math.exp(-((dx-0.41)/2.05)**2 - ((dy-0.46)/2.4)**2)
             + 0.18 * math.sin(1.36 * dx - 0.59 * dy) + 0.12 * math.sin(1.57 * dy))
    if point.z > ridge:
        point.z = ridge + 0.19 * math.tanh((point.z-ridge) / 0.45)
    return point


def grow_fans(profile, axes, parents, rng):
    """Form oblique fans on distal wood, leaving the lower forks in the clear."""
    fans = []
    for family, axis in enumerate(axes):
        count = 16 if family == 0 else 13 if family in (1, 2, 4) else 10
        min_portion = 0.48 if family == 0 else 0.21
        phase = rng.uniform(-0.45, 0.45)
        for index in range(count):
            f = min_portion + (1 - min_portion) * ((index + rng.uniform(0.31, 0.85)) / count) ** 0.79
            origin, direction, radius = axis.at(f)
            azimuth = phase + index * math.pi * 0.57 + rng.uniform(-0.44, 0.44)
            a, b = frame(direction)
            lateral = a * math.cos(azimuth) + b * math.sin(azimuth)
            heading = (0.63 * direction + 0.79 * lateral + UP * rng.uniform(0.21, 0.52)).normalized()
            length = rng.uniform(0.83, 2.31) * (1.19 - 0.34 * f)
            bend = b * rng.uniform(-0.38, 0.38)
            end = fit_crown(origin + heading * length + UP * rng.uniform(0.06, 0.51), profile)
            end.z = max(end.z, 5.55 if family in (1, 2) else 6.45)
            middle = origin.lerp(end, 0.52) + bend
            size = radius * rng.uniform(0.30, 0.49)
            guides = [(*origin, size), (*(origin.lerp(middle, 0.45) - bend * 0.17), size * 0.81),
                      (*middle, size * 0.60), (*(middle.lerp(end, 0.54) + UP * 0.02), size * 0.33),
                      (*end, max(0.002, size * 0.126))]
            fan = Axis.make(f"{axis.name}.{index:02d}", 2, guides, phase=(axis.phase * 0.69 + 0.31 * rng.random()) % 1)
            parents[fan.name] = axis.name
            fans.append((family, fan))
    return fans


class MangroveMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.families = []

    def point(self, vertex, family, order, phase, flex=0.0):
        self.vertices.append(vertex)
        self.families.append(family)
        height = max(0.0, min(1.0, (vertex.z - 4.6) / 7.4))
        self.colors.append((height ** 1.25, min(1, 0.16 * order), phase, flex) if family >= 0 else (0, 0, 0, 0))

    def object(self, name, materials, collection, smooth=True):
        obj = super().object(name, materials, collection, smooth)
        if self.families:
            attach_families(obj.data, np.asarray(self.families, dtype=np.int32))
        return obj


def sweep(data, axis, sides, family=-1, step=1, material=0):
    """Sweep bark with a transported frame, axial grain, taper and rounded ribs."""
    rows = list(range(0, len(axis.points)-1, step)) + [len(axis.points)-1]
    start = len(data.vertices)
    base_uv = (axis.phase * 3.259) % 1
    u_span = max(1, round(math.tau * axis.radii[int((len(axis.radii)-1) * 0.28)] / 0.51))
    right = None
    for row in rows:
        p = axis.points[row]
        tangent = (axis.points[min(row+1, len(axis.points)-1)] - axis.points[max(row-1, 0)]).normalized()
        right = frame(tangent)[0] if right is None else (right - tangent * right.dot(tangent)).normalized()
        across = tangent.cross(right)
        d = axis.lengths[row]
        radius = axis.radii[row]
        for col in range(sides):
            theta = math.tau * col / sides
            phi = theta + 0.045 * math.sin(d * 0.95 + axis.phase * math.tau)
            ribs = (0.044 * math.sin(phi * 3 + d * 0.42 + axis.phase * 6)
                    + 0.029 * math.sin(phi * 5 - d * 0.96)
                    + 0.014 * math.cos(phi * 9 + d * 2.73))
            ratio = 1.0
            if axis.root:
                ratio = 0.83 - 0.13 * math.sin(1.3 * d + axis.phase * 3) * math.exp(-0.07 * d)
                ribs += 0.041 * math.cos(phi * 4 - d * 1.12)
            elif axis.order == 0:
                ribs += 0.082 * math.sin(phi * 5 + d * 0.77) * math.exp(-max(0, p.z) * 0.27)
                scar_a = math.atan2(math.sin(phi - 3.67), math.cos(phi - 3.67)) / 0.33
                scar_z = (p.z - 2.67 + 0.022 * scar_a) / 0.092
                r2 = scar_a * scar_a + scar_z * scar_z
                ribs += 0.14 * math.exp(-0.71 * r2) - 0.037 * math.exp(-((r2 - 0.95) * 1.7) ** 2)
            offset = right * math.cos(phi) + across * (math.sin(phi) * ratio)
            data.point(p + offset * radius * (1 + ribs), family, axis.order, axis.phase)
    for index, (first, second) in enumerate(zip(rows, rows[1:])):
        low = axis.lengths[first] / 0.84 + axis.phase
        high = axis.lengths[second] / 0.84 + axis.phase
        a = start + index * sides
        for col in range(sides):
            b = (col + 1) % sides
            u0, u1 = base_uv + u_span * col / sides, base_uv + u_span * (col + 1) / sides
            data.face((a+col, a+b, a+sides+b, a+sides+col), ((u0, low), (u1, low), (u1, high), (u0, high)), material)
    for last in (False, True):
        center = len(data.vertices)
        data.point(axis.points[-1 if last else 0], family, axis.order, axis.phase)
        ring = start + (len(rows)-1)*sides if last else start
        for col in range(sides):
            b = (col + 1) % sides
            lo, hi = (col, b) if last else (b, col)
            rim = [(0.5 + 0.46 * math.cos(math.tau * c / sides), 0.5 + 0.46 * math.sin(math.tau * c / sides)) for c in (lo, hi)]
            data.face((center, ring+lo, ring+hi), ((0.5, 0.5), *rim), material)


def write_guides(axes, parents, collection):
    for axis in axes:
        curve = bpy.data.curves.new(axis.name, "CURVE")
        curve.dimensions = "3D"
        spline = curve.splines.new("POLY")
        spline.points.add(len(axis.guides) - 1)
        for item, guide in zip(spline.points, axis.guides):
            item.co = (*guide[:3], 1)
            item.radius = guide[3]
        obj = bpy.data.objects.new(axis.name, curve)
        collection.objects.link(obj)
        obj["parent_axis"] = parents[axis.name]
        obj["branch_order"] = axis.order
        obj["phase"] = axis.phase
        obj["apparent_age"] = "mostly woody" if axis.order < 2 else "young wood"
        obj["root_axis"] = axis.root
        obj["flexibility"] = 0.0 if axis.root else min(1, 0.18 + axis.order * 0.18)
