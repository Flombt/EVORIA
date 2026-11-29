"""Anatomical guides and ordered growth for the mature Indian banyan."""

import math
import random
from dataclasses import dataclass

import bpy
from mathutils import Vector

from oak_geometry import Axis, GOLDEN_ANGLE, UP, create_guides, frame


@dataclass
class Growth:
    axis: Axis
    kind: str
    parent: str
    station: float
    age: float
    flexion: float


def ground(x, y, site):
    if site == "slope":
        return 0.073 * x + 0.125 * math.sin(0.48 * x) * math.sin(0.55 * y)
    if site == "laterite":
        return 0.19 * math.sin(0.31 * x) * math.sin(0.47 * y) - 0.09 * math.sin(0.76 * x + 0.42 * y)**2
    return 0.0


def scaffold(profile, site="level", overrides=None):
    rng = random.Random(profile["seed"])
    overrides = overrides or {}
    nodes = {}

    def add(name, order, points, kind, parent="", station=0., age=1., flexion=0.):
        if name in overrides:
            points = overrides[name]
        node = Growth(Axis.make(name, order, points, phase=rng.random(), root=kind == "ground"),
                      kind, parent, station, age, flexion)
        nodes[name] = node
        return node.axis

    stem = add("Trunk", 0, profile["trunk"], "stem")
    for name, points in profile["limbs"].items():
        add(name, 1, points, "limb", "Trunk", age=0.85, flexion=0.16)
    for name, (parent, station, points) in profile["reiterations"].items():
        p, _, _ = nodes[parent].axis.at(station)
        add(name, 1, [(*p, points[0][3]), *points[1:]], "limb", parent, station, age=.64, flexion=.18)

    def foot(parent, name, base, radius, theta, reach, order):
        direction = Vector((math.cos(theta), math.sin(theta), 0))
        side = Vector((-direction.y, direction.x, 0)) * rng.uniform(-0.32, 0.34)
        positions = [(base, radius)]
        for distance, height, scale in ((0.29, 0.38, 0.72), (0.56, 0.15, 0.48), (0.76, 0.018, 0.27),
                                         (1.0, -0.22, 0.07)):
            p = base + reach * (direction * distance + side * math.sin(math.pi * distance))
            lift = min(height * min(1.10, radius * 3.55), radius * scale * .79 + .044) if height > 0 else height
            p.z = ground(p.x, p.y, site) + lift
            positions.append((p, radius * scale))
        return add(name, order, [(*p, r) for p, r in positions], "ground", parent, age=0.82)

    for i, (angle, length, radius, start_z) in enumerate((
        (-2.85, 4.4, .46, .72), (-2.14, 4.1, .53, .91), (-1.40, 2.74, .26, .51),
        (-0.50, 4.82, .44, .96), (0.42, 3.14, .31, .60), (1.86, 3.9, .44, .72), (2.57, 2.05, .23, .53),
    )):
        d = Vector((math.cos(angle), math.sin(angle), 0))
        origin = Vector((0.09, -0.05, start_z)) + d * 0.58
        root = foot(stem.name, f"Foot_{i:02d}", origin, radius, angle, length, 1)
        if i in (0, 1, 3, 5):
            origin, _, r = root.at(0.42)
            foot(root.name, f"ForkFoot_{i:02d}", origin, r * 0.66, angle + (-0.7 if i % 2 else 0.57),
                 length * 0.57, 2)

    for index, (parent, station, x, y, trunk_radius, n_feet) in enumerate(profile["pillars"]):
        axis = nodes[parent].axis
        top, tangent, parent_r = axis.at(station)
        angle = rng.uniform(0, math.tau)
        foot_z = ground(x, y, site)
        bottom = Vector((x, y, foot_z - 0.43))
        name = f"Prop_{index:02d}"
        points = [(top - UP * (0.07 * parent_r), min(0.76 * parent_r, trunk_radius * 0.90))]
        for ratio, scale, sway in ((.11, .69, .20), (.30, .59, .25), (.56, .64, .18),
                                    (.79, .75, .19), (.914, 1.0, .14), (1., 1.11, 0.)):
            p = top.lerp(bottom, ratio)
            p.x += sway * math.sin(angle + ratio * 7.3)
            p.y += sway * math.cos(angle + ratio * 4.2)
            points.append((p, trunk_radius * scale))
        pillar = add(name, 1, [(*p, r) for p, r in points], "pillar", parent, station, .87)
        for i in range(n_feet):
            theta = angle + math.tau * i / n_feet + rng.uniform(-.39, .37)
            p = Vector((x, y, foot_z + rng.uniform(0.16, 0.44)))
            foot(name, f"{name}_Foot_{i}", p, trunk_radius * rng.uniform(.48, .69), theta,
                 rng.uniform(0.91, 1.95) * (.65 + trunk_radius), 2)
        if index in (0, 1, 4, 6, 7):
            side = Vector((math.cos(angle), math.sin(angle), 0))
            sibling_top, _, _ = axis.at(station + 0.022)
            fork = []
            for t, r in ((0., .20), (.10, .17), (.40, .24), (.62, .18), (.81, .14), (1., .28)):
                p = sibling_top.lerp(bottom + side * trunk_radius * .54, t)
                p += side * (0.58 * math.sin(math.pi * t)) + tangent * (0.16 * math.sin(math.tau * t))
                fork.append((*p, trunk_radius * r))
            add(f"{name}_Coalescing", 1, fork, "pillar", parent, station + .022, .6)

    for index, (parent, station, count, reach) in enumerate(profile["curtains"]):
        axis = nodes[parent].axis
        for item in range(count):
            at = station + rng.gauss(0, .017 if index % 3 else .033)
            origin, tangent, radius = axis.at(at)
            lateral = tangent.cross(UP).normalized()
            side = rng.uniform(-.79, .79) * radius
            origin += side * lateral - UP * (math.sqrt(radius**2 - side**2) * .88)
            lower = ground(origin.x, origin.y, site) + rng.uniform(.44, 1.03)
            length = min(origin.z - lower, reach * rng.uniform(.16, 1.0) ** 1.8)
            width = rng.uniform(.007, .021) * (1.3 if length > 3.0 else .93)
            phase = rng.random() * math.tau
            bend = rng.uniform(.022, .11) + .031 * length
            drift = Vector((rng.uniform(-.19, .19), rng.uniform(-.16, .17), 0))
            points = []
            for row in range(9):
                t = row / 8
                p = origin - UP * (t * length) + (math.sin(t * math.tau * 1.3 + phase) - math.sin(phase)) * bend * t**.82 * lateral
                p += drift * t**1.2
                points.append((*p, width * (1.36 - t * .70) * (1.0 if row < 8 else .46)))
            add(f"Free_{index:02d}_{item:02d}", 1, points, "aerial", parent, at, .21, .94)
    return nodes


def canopy_limit(p, clearance=0.):
    x, y = (p.x - 0.08) / 16.15, (p.y + .52) / 15.68
    theta = math.atan2(y, x)
    rim = .974 + .034 * math.cos(3 * theta + .54) + .038 * math.sin(5 * theta - .48)
    distance = math.hypot(x, y)
    if distance > rim:
        p.x = .08 + (p.x - .08) * rim / distance
        p.y = -.52 + (p.y + .52) * rim / distance
        distance = rim
    roof = 20.24 - 6.25 * distance**1.46 + .41 * math.sin(p.x * .38 + p.y * .26)
    p.z = min(p.z, roof - clearance)
    return p


def lateral_axes(profile, nodes, overrides=None, max_order=5):
    rng = random.Random(profile["seed"] + 101)
    overrides = overrides or {}
    levels = {1: [n for n in nodes.values() if n.kind in ("stem", "limb")]}
    for order in range(2, max_order + 1):
        grown = []
        for node in levels[order - 1]:
            parent = node.axis
            start = {2: .24, 3: .23, 4: .22, 5: .23}[order]
            if node.kind == "stem":
                start = .65
            count = rng.randint(*{2: (7, 10), 3: (5, 7), 4: (5, 7), 5: (4, 6)}[order])
            if order == 2 and parent.name in profile["reiterations"]:
                count -= 3
            azimuth = rng.random() * math.tau
            for index in range(count):
                t = start + (1 - start) * ((index + rng.uniform(.13, .94)) / count) ** .80
                p, direction, parent_r = parent.at(t)
                across, cross = frame(direction)
                turn = azimuth + index * GOLDEN_ANGLE + rng.uniform(-.38, .38)
                out = across * math.cos(turn) + cross * math.sin(turn)
                drift = across * -math.sin(turn) + cross * math.cos(turn)
                heading = (direction * rng.uniform(.42, .78) + out * .76).normalized()
                if order == 2:
                    spread = Vector((p.x, p.y + .5, 0)).normalized()
                    fan = UP.cross(spread)
                    side = -1 if out.dot(fan) < 0 else 1
                    rise = rng.uniform(.36, .84) + .21 * (1 - t)
                    heading = (heading * .42 + spread * .20 + fan * (side * rng.uniform(.58, 1.01)) + UP * rise).normalized()
                if order > 2:
                    heading = (heading * .89 + UP * rng.uniform(-.09, .48)).normalized()
                length = rng.uniform(*{2: (3.54, 6.8), 3: (1.4, 3.34), 4: (.56, 1.47), 5: (.33, .63)}[order])
                length *= 1.05 - .24 * t
                if order == 2 and parent.name in ("WestGallery", "SouthArch", "EastReach", "NorthwestFan"):
                    length *= 1.20 if t < .79 else 1.08
                if order == 2 and parent.name == "SouthArch" and index == 1:
                    heading = Vector((.14, -.77, -.49)).normalized()
                    length = 4.4
                tip = canopy_limit(p + heading * length, {2: .92, 3: .46, 4: .21, 5: .1}[order])
                span = tip - p
                r = parent_r * rng.uniform(.33, .53)
                r = min(r, {2: .277, 3: .091, 4: .026, 5: .0068}[order])
                if order == 5:
                    r = max(r, .0025)
                base = p + out * (parent_r * .21)
                joints = [(*base, r), (*(p + span * .35 + drift * (.13 * length)), r * .78),
                          (*(p + span * .72 - drift * (.028 * length) - UP * .051 * length), r * .41),
                          (*tip, max(.0007, r * .10))]
                name = f"{parent.name}_{index:02d}"
                if name in overrides:
                    joints = overrides[name]
                axis = Axis.make(name, order, joints, phase=(parent.phase * .77 + .23 * rng.random()) % 1)
                child = Growth(axis, "crown" if order < 5 else "shoot", parent.name, t, .56 - .105 * (order - 2),
                               .24 + .19 * (order - 2))
                nodes[name] = child
                grown.append(child)
        levels[order] = grown
    return levels


def make_guides(nodes, collection):
    create_guides([n.axis for n in nodes.values() if n.axis.order <= 3], collection)
    for obj in collection.objects:
        node = nodes[obj["axis"]]
        obj["organ"] = node.kind
        obj["parent_axis"] = node.parent
        obj["order"] = node.axis.order
        obj["origin_station"] = node.station
        obj["tangent"] = tuple((node.axis.points[1] - node.axis.points[0]).normalized())
        obj["apparent_age"] = node.age
        obj["flexion"] = node.flexion


def read_guide_overrides():
    collection = bpy.data.collections.get("SOURCE_GUIDES")
    if not collection:
        raise ValueError("No SOURCE_GUIDES collection in the opened Blender file")
    return {
        obj["axis"]: [(*(obj.matrix_world @ p.co.xyz), float(p.radius)) for p in obj.data.splines[0].points]
        for obj in collection.objects if obj.get("export_edited_guide", False)
    }
