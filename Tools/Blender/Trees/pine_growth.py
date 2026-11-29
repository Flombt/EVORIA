"""Authored Scots pine framework, distal annual shoots and editable axis relationships."""

import math
import random

import bpy
from mathutils import Vector

from oak_geometry import Axis, GOLDEN_ANGLE, UP, frame


def guide_object(axis, owner, parent):
    data = bpy.data.curves.new(axis.name, "CURVE")
    data.dimensions = "3D"
    spline = data.splines.new("POLY")
    spline.points.add(len(axis.guides) - 1)
    for point, guide in zip(spline.points, axis.guides):
        point.co = (*guide[:3], 1.0)
        point.radius = guide[3]
    obj = bpy.data.objects.new(axis.name, data)
    owner.objects.link(obj)
    obj["AnatomicalParent"] = parent
    obj["BranchOrder"] = axis.order
    obj["ApparentAge"] = "mature" if axis.order < 2 else "recent growth"
    obj["Flexion"] = (0.0 if axis.root else (0.12, 0.37, 0.64, 0.82, 1.0)[axis.order])
    obj["TipTangent"] = list(axis.at(1)[1])
    return obj


def edited_guides(path):
    if not path:
        return {}
    with bpy.data.libraries.load(str(path), link=False) as (source, target):
        target.objects = [name for name in source.objects if name.startswith("Guide_")]
    result = {}
    for obj in target.objects:
        points = obj.data.splines[0].points
        result[obj.name.removeprefix("Guide_")] = [(*(obj.matrix_world @ p.co.to_3d()), p.radius) for p in points]
        bpy.data.objects.remove(obj)
    return result


def framework(profile, overrides):
    rng = random.Random(profile["seed"])
    trunk = Axis.make("Trunk", 0, overrides.get("Trunk", profile["trunk"]))
    roots = [Axis.make(name, 1, overrides.get(name, guides), root=True)
             for key, guides in profile["roots"].items() for name in [f"Root_{key}"]]
    limbs = []
    for index, (name, z, bearing, reach, lift, radius) in enumerate(profile["limbs"]):
        row = min(range(len(trunk.points)), key=lambda i: abs(trunk.points[i].z - z))
        start = trunk.points[row]
        angle = math.radians(bearing)
        radial = Vector((math.cos(angle), math.sin(angle), 0.0))
        side = radial.cross(UP) * rng.uniform(-0.80, 0.76)
        dead = name.startswith(("Dead_", "Broken_"))
        arch = 0.05 if dead else rng.uniform(-0.23, 0.39)
        collar_rise = min(reach * 0.15, rng.uniform(0.025, 0.17))
        controls = [
            (*start, radius * 1.30),
            (*(start + radial * min(0.32, reach * 0.4) + UP * collar_rise), radius),
            (*(start + radial * (reach * 0.37) + side * 0.59 + UP * (lift * 0.14 + arch)), radius * 0.72),
            (*(start + radial * (reach * 0.74) + side + UP * (lift * 0.54 + arch * 0.61)), radius * 0.42),
            (*(start + radial * reach + side * 0.8 + UP * lift), radius * (0.24 if dead else 0.075)),
        ]
        limbs.append(Axis.make(name, 1, overrides.get(name, controls), phase=(index * 0.618) % 1, dead=dead))
    return trunk, roots, limbs


def distal_growth(trunk, limbs, profile, overrides):
    rng = random.Random(profile["seed"] + 121)
    branch_graph = []
    shoots = []
    for branch in limbs:
        if branch.dead:
            continue
        length = branch.lengths[-1]
        count = max(2, round(length * rng.uniform(2.6, 3.4)))
        for index in range(count):
            fraction = 0.23 + 0.73 * (index + rng.uniform(0.20, 0.95)) / count
            node, tangent, radius = branch.at(fraction)
            horizontal = Vector((tangent.x, tangent.y, 0)).normalized()
            side = horizontal.cross(UP) * (-1 if index % 2 else 1)
            heading = (horizontal * rng.uniform(0.22, 0.78) + side * rng.uniform(0.57, 1.12)).normalized()
            reach = rng.uniform(0.44, 1.48) * (0.84 + 0.42 * math.sin(fraction * math.pi))
            if branch.name in {"HighLeader", "RisingTip"}:
                reach *= 0.57
            rise = rng.uniform(0.12, 0.66) * reach
            end = node + heading * reach + UP * rise
            if end.z > 23.91:
                end.z = 23.91
            name = f"{branch.name}_{index:02d}"
            axes = [(name, branch.name, Axis.make(name, 2, overrides.get(name, [
                (*node, radius * rng.uniform(0.32, 0.55)),
                (*(node + heading * reach * 0.41 + UP * rise * 0.2), radius * 0.25),
                (*end, 0.0029),
            ]), phase=branch.phase))]
            side_axis = axes[0][2]
            for lateral in range(rng.randint(3, 5)):
                p, direction, thickness = side_axis.at(0.38 + (lateral + rng.uniform(0.25, 0.67)) * 0.135)
                across = heading.cross(UP) * (-1 if lateral % 2 else 1)
                shoot_heading = (direction * rng.uniform(0.51, 0.87) + across * rng.uniform(0.51, 0.94)).normalized()
                span = rng.uniform(0.29, 0.66)
                tip = p + shoot_heading * span + UP * rng.uniform(0.14, 0.39)
                tip.z = min(tip.z, 23.94)
                name = f"{side_axis.name}_{lateral:02d}"
                fine = Axis.make(name, 3, overrides.get(name, [
                    (*p, max(0.004, thickness * 0.48)),
                    (*(p.lerp(tip, 0.48) - UP * 0.063), 0.0036), (*tip, 0.00125),
                ]), phase=branch.phase)
                axes.append((name, side_axis.name, fine))
            for name, parent, axis in axes:
                branch_graph.append((axis, parent))
                # Clusters on annual increments. The oldest inner wood is clean.
                positions = [0.37, 0.54, 0.67, 0.78, 0.89, 0.96] if axis.order == 3 else [0.62, 0.76, 0.88, 0.97]
                if axis.order == 3 and axis.points[-1].z > 17 and rng.random() > 0.42:
                    positions.extend((0.82, 0.985))
                for bud, f in enumerate(positions):
                    p, tangent, _ = axis.at(f)
                    right, up = frame(tangent)
                    spread = (0.38 + 0.28 * rng.random()) * (-1 if bud % 2 else 1)
                    direction = (tangent * 0.82 + right * spread + up * rng.uniform(-0.21, 0.28) + UP * 0.15).normalized()
                    shoots.append((p, direction, rng.uniform(0.87, 1.13), rng.randrange(5), branch.name, name))
    # A few terminal and near-terminal annual shoots break the silhouette at the apex.
    for i in range(8):
        p, tangent, _ = trunk.at(0.948 + i * 0.0072)
        angle = i * GOLDEN_ANGLE
        direction = (Vector((math.cos(angle), math.sin(angle), 0.58)) + tangent * 0.16).normalized()
        shoots.append((p, direction, 0.79, i % 5, "Trunk", "Trunk"))
    return branch_graph, shoots
