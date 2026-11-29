"""Black alder leader, irregular lateral forks and shallow, bank-oriented roots."""

from dataclasses import dataclass
import math
import random

from mathutils import Vector

from oak_geometry import Axis, UP, frame


@dataclass
class Guide:
    axis: Axis
    parent: str = ""
    attachment: float = 0.0
    age: int = 0


def ground_height(x, y, station="bank"):
    if station == "flat":
        return 0.0
    irregular = 0.055 * (math.sin(x * 1.7 + y * 0.4) + math.sin(y * 1.5) * math.cos(x * 1.1))
    if station == "slope":
        return 0.12 * y + 0.07 * x + irregular
    low_bank = -0.36 * (0.5 + 0.5 * math.tanh((-y - 2.35) / 0.8))
    far_bank = 0.34 * (0.5 + 0.5 * math.tanh((y - 3.0) / 1.7))
    return low_bank + far_bank + 0.55 * irregular + 0.36 * (0.5 + 0.5 * math.tanh(-2.35 / 0.8)) - 0.34 * (0.5 + 0.5 * math.tanh(-3 / 1.7))


def build_guides(profile, fine=True):
    guides = {}
    overrides = profile.get("guide_overrides", {})

    def add(name, order, coordinates, parent="", attachment=0.0, seed=0.0, root=False):
        axis = Axis.make(name, order, overrides.get(name, coordinates), phase=seed, root=root)
        age = (39, 19, 9, 4, 2, 1)[min(order, 5)] if not root else max(5, 33 - 8 * order)
        guides[name] = Guide(axis, parent, attachment, age)
        return axis

    leader = add("Leader", 0, profile["trunk"])
    primary = []
    for i, (name, (z, radius, *coords)) in enumerate(profile["limbs"].items()):
        row = min(range(len(leader.points)), key=lambda j: abs(leader.points[j].z - z))
        origin = leader.points[row].copy()
        origin.z = z
        first, tip = Vector(coords[:3]), Vector(coords[3:])
        direction = (first - origin).normalized()
        elbow = origin.lerp(first, 0.31) + UP * (0.125 + 0.14 * math.sin(i * 2.37))
        base = origin + direction * (leader.radii[row] * 0.34)
        rise = UP * (0.09 + 0.26 * math.sin(i * 1.77 - 0.9))
        bend = direction.cross(UP) * (0.23 * math.sin(i * 2.01 + 0.9)) + rise
        primary.append(add(name, 1, [(*base, radius), (*elbow, radius * 0.83),
            (*first, radius * 0.62), (*(first.lerp(tip, 0.54) + bend), radius * 0.31), (*tip, 0.0032)],
            "Leader", leader.lengths[row] / leader.lengths[-1], (0.323 + 0.618 * i) % 1))

    roots = {name: add("Root_" + name, 1, points, "Leader", root=True, seed=(i * 0.618) % 1)
             for i, (name, points) in enumerate(profile["roots"].items())}
    for index, (name, (parent, fraction, bend, end)) in enumerate(profile["root_forks"].items()):
        parent_axis = roots[parent]
        point, _, width = parent_axis.at(fraction)
        add("Root_" + name, 2, [(*point, width * 0.57), (*bend, width * 0.36), (*end, 0.004)],
            parent_axis.name, fraction, (0.12 + 0.618 * index) % 1, root=True)

    if not fine:
        return guides

    rng = random.Random(profile["seed"])
    levels = [primary + [leader]]
    for order, limits in ((2, (8, 13)), (3, (5, 8)), (4, (4, 6)), (5, (3, 5))):
        children = []
        for axis in levels[-1]:
            crown_edge = axis.points[-1]
            sector = math.atan2(crown_edge.y, crown_edge.x)
            density = 0.94 + 0.18 * math.cos(sector + 1.6) + 0.09 * math.sin(sector * 3 + 0.7)
            count = max(2, round(rng.randint(*limits) * density))
            is_leader = axis.order == 0
            start = 0.51 if is_leader else (0.24 if order < 4 else 0.16)
            stop = 0.97 if order == 2 else 0.95
            phase = rng.uniform(-math.pi, math.pi)
            for index in range(count):
                t = start + (stop - start) * ((index + rng.uniform(0.09, 0.94)) / count) ** 0.90
                point, tangent, parent_radius = axis.at(t)
                horizontal = tangent.cross(UP)
                lateral = horizontal.normalized() if horizontal.length > 0.03 else frame(tangent)[0]
                inclination = math.cos(phase + index * 1.13) * 0.41 + rng.uniform(-0.40, 0.44)
                sign = (-1 if index % 2 else 1) * (-1 if phase < 0 else 1)
                direction = (tangent * rng.uniform(0.36, 0.9) + lateral * (sign * rng.uniform(0.58, 1.11)) + UP * inclination).normalized()
                if axis.name == "BankLow" and index % 3 != 0:
                    direction = (direction - UP * rng.uniform(0.25, 0.60)).normalized()
                if is_leader:
                    angle = index * 2.39 + phase + rng.uniform(-0.34, 0.34)
                    direction = Vector((math.cos(angle), math.sin(angle), rng.uniform(-0.1, 0.63))).normalized()
                limits_m = {2: (0.69, 2.29), 3: (0.40, 1.21), 4: (0.24, 0.61), 5: (0.16, 0.36)}[order]
                length = rng.uniform(*limits_m) * (1.12 - 0.31 * t)
                if point.z > 15.4:
                    length *= max(0.46, 1.0 - (point.z - 15.4) * 0.148)
                if axis.name == "BankLow":
                    length *= 0.83
                radius = max(0.00085, parent_radius * rng.uniform(0.31, 0.59))
                radius = min(radius, {2: 0.041, 3: 0.016, 4: 0.006, 5: 0.0029}[order])
                drift = (UP * rng.uniform(-0.11, 0.26) + lateral * rng.uniform(-0.17, 0.19)) * length
                end = point + direction * length + drift
                relative = Vector((end.x + 0.14, end.y - 0.10))
                span = max(1.08, 5.1 - max(0.0, end.z - 12.2) * 0.55)
                if relative.length > span:
                    relative *= span / relative.length
                    end.x, end.y = relative.x - 0.14, relative.y + 0.10
                end.z = min(profile["height"] - 0.10, end.z)
                knee = point.lerp(end, 0.42) - drift * 0.39
                neck = point + direction * min(length * 0.11, max(0.009, parent_radius * 0.66))
                child = add(f"{axis.name}.{index:02}", order,
                    [(*point, radius), (*neck, radius * 0.92), (*knee, radius * 0.55),
                     (*end, max(0.00037, radius * 0.13))], axis.name, t,
                    (axis.phase * 0.56 + rng.random() * 0.44) % 1)
                children.append(child)
        levels.append(children)
    return guides


def wood_axes(guides):
    return (record.axis for record in guides.values())
