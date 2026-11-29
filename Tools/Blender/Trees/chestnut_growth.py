"""Scale, editable axes, bark geometry and root stations for Castanea sativa."""

import math
import random

import bpy
import numpy as np
from mathutils import Vector

from oak_geometry import Axis, MeshData, UP, apply, frame
from beech_growth import attach_families, project_axial


STATIONS = ("Flat", "Slope", "Stony")


def terrain_height(x, y, station):
    if station == "Flat":
        return 0.0
    influence = 1 - math.exp(-(x * x + y * y) / 2.4)
    relief = (0.18 * x + 0.075 * y + 0.102 * math.sin(x * 1.51 + 0.6 * y)) if station == "Slope" else (
        0.18 * math.sin(x * 1.54 - y * 1.77) * math.cos(y * 1.71) - 0.18 * math.exp(-((x + 1.7)**2 + (y + 1.0)**2)))
    return influence * relief


def ground_mesh(collection, material, station, span=32, grid=96):
    data = MeshData()
    for i in range(grid + 1):
        for j in range(grid + 1):
            x = span * (i / grid - 0.5)
            y = span * (j / grid - 0.5)
            data.vertices.append((x, y, terrain_height(x, y, station)))
    for i in range(grid):
        for j in range(grid):
            index = i * (grid + 1) + j
            face = (index, index + grid + 1, index + grid + 2, index + 1)
            data.face(face, [(data.vertices[k][0] / 2.8, data.vertices[k][1] / 2.8) for k in face])
    return data.object("ReviewTerrain_" + station, [material], collection)


def source_controls(path):
    if path is None:
        return {}
    with bpy.data.libraries.load(str(path.resolve())) as (source, target):
        target.objects = [name for name in source.objects if name.startswith("ChestnutGuide_") and "." not in name]
    controls = {}
    for obj in target.objects:
        try:
            spline = obj.data.splines[0]
            points = spline.points if spline.type == "POLY" else spline.bezier_points
            controls[obj.name.removeprefix("ChestnutGuide_")] = [
                (*(obj.matrix_basis @ point.co.to_3d()), point.radius) for point in points]
        finally:
            bpy.data.objects.remove(obj)
    if "Trunk" not in controls:
        raise ValueError(f"No editable chestnut trunk in {path}")
    return controls


def grow(profile, station="Flat", controls=None, max_order=4):
    controls = controls or {}
    rng = random.Random(profile["seed"])
    trunk = Axis.make("Trunk", 0, controls.get("Trunk", profile["trunk"]))
    scaffold = [trunk]
    relatives = {trunk.name: (None, 0)}
    for family, (name, spec) in enumerate(profile["limbs"].items(), 1):
        stem, _, _ = trunk.at(spec["attachment"])
        guides = controls.get(name, [(*stem, spec["radius"]), *spec["guides"]])
        limb = Axis.make(name, 1, guides, phase=rng.random())
        scaffold.append(limb)
        relatives[name] = (trunk.name, family)

    roots = []
    for name, guides in profile["roots"].items():
        name = "Root_" + name
        guide = controls.get(name, guides)
        fitted = [(x, y, z + terrain_height(x, y, station), radius) for x, y, z, radius in guide]
        root = Axis.make(name, 1, fitted, phase=rng.random(), root=True)
        roots.append(root)
        parent = "Root_" + name.removeprefix("Root_").removesuffix("Split") if name.endswith("Split") else "Trunk"
        relatives[name] = (parent, -1)

    settings = profile["canopy"]
    levels = {1: scaffold}
    for order in range(2, max_order + 1):
        children = levels[order] = []
        for parent in levels[order - 1]:
            family = relatives[parent.name][1]
            size = parent.lengths[-1]
            count = rng.randint(*settings["counts"][str(order)])
            if order == 4:
                count = max(3, round(count * (0.62 + 0.35 * min(size, 1.5))))
            if parent.name in {"WestFork", "EastShoulder", "NorthSweep"}:
                count += 2
            minimum = 0.49 if parent is trunk else {2: 0.21, 3: 0.19, 4: 0.14}[order]
            azimuth = rng.uniform(0, math.tau)
            for index in range(count):
                fraction = minimum + (0.990 - minimum) * ((index + rng.uniform(0.23, 0.92)) / count)**0.91
                point, tangent, thickness = parent.at(fraction)
                across, over = frame(tangent)
                # Alternate around the shoot, with branch-scale changes in the preferred plane.
                angle = azimuth + index * (math.pi + 0.44) + rng.uniform(-0.34, 0.34)
                lateral = across * math.cos(angle) + over * math.sin(angle)
                heading = (tangent * rng.uniform(0.31, 0.71) + lateral * 0.91 + UP * rng.uniform(0.08, 0.39)).normalized()
                length = rng.uniform(*settings["lengths"][str(order)]) * (1.16 - 0.42 * fraction)
                if parent is trunk:
                    length *= 1.03 - 0.32 * fraction
                end = point + heading * length + UP * rng.uniform(-0.07, 0.23) * length
                # Leave irregular spaces between low crowns and carry the uppermost shoots back toward the leader.
                limit = settings["lateral_limit"] - 0.048 * max(0, end.z - 16.2)**2
                for channel in (0, 1):
                    end[channel] = min(limit, max(-limit, end[channel]))
                if end.z > 21.3:
                    end.z = min(end.z, 24.72 - 0.038 * (end.x * end.x + end.y * end.y))
                end.z = max(settings["lower_bare_limit"], end.z)
                if (end - point).length < 0.19:
                    continue
                r0 = min(thickness * 0.67, {2: 0.135, 3: 0.034, 4: 0.009}[order])
                r0 = max(0.0016, r0 * rng.uniform(0.61, 1.00))
                bow = length * (across * rng.uniform(-0.18, 0.18) + UP * rng.uniform(-0.15, 0.045))
                base = point + lateral * thickness * 0.24
                guides = [(*base, r0), (*(point.lerp(end, 0.40) + bow), r0 * 0.67),
                          (*(point.lerp(end, 0.74) + bow * 0.58), r0 * 0.33), (*end, max(0.00048, r0 * 0.071))]
                name = f"{parent.name}.{index + 1:02d}"
                phase = (parent.phase * 0.72 + rng.random() * 0.28) % 1
                child = Axis.make(name, order, guides, base=point, phase=phase)
                children.append(child)
                relatives[name] = (parent.name, family)
    return scaffold, roots, levels, relatives


def write_guides(axes, relatives, collection):
    for axis in axes:
        name = "ChestnutGuide_" + axis.name
        curve = bpy.data.curves.new(name, "CURVE")
        curve.dimensions = "3D"
        spline = curve.splines.new("POLY")
        spline.points.add(len(axis.guides) - 1)
        for point, guide in zip(spline.points, axis.guides):
            point.co = (*guide[:3], 1)
            point.radius = guide[3]
        obj = bpy.data.objects.new(name, curve)
        collection.objects.link(obj)
        parent, family = relatives[axis.name]
        obj["parent_axis"] = parent or ""
        obj["order"] = axis.order
        obj["family"] = family
        obj["age_class"] = "mature" if axis.order < 2 else "secondary" if axis.order < 4 else "current shoot"
        obj["flex"] = 0.0 if axis.root else axis.order / 4
        tangent = [list((Vector(b[:3]) - Vector(a[:3])).normalized()) for a, b in zip(axis.guides, axis.guides[1:])]
        obj["guide_tangents"] = tuple(v for direction in tangent for v in direction)


class ChestnutMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.families = []

    def point(self, position, family, order=0, phase=0.0, flutter=0.0):
        self.vertices.append(position)
        self.families.append(family)
        rise = min(1, max(0, (position[2] - 3.4) / 21.6))
        self.colors.append((rise**1.30, min(1, order * 0.205), phase, flutter) if family >= 0 else (0, 0, 0, 0))
        return len(self.vertices) - 1

    def object(self, name, materials, collection, smooth=True):
        obj = super().object(name, materials, collection, smooth)
        attach_families(obj.data, np.asarray(self.families, dtype=np.int32))
        return obj


def sweep(data, axis, family, sides, detail=True, step=1, material=0):
    indices = [*range(0, len(axis.points) - 1, step), len(axis.points) - 1]
    start = len(data.vertices)
    distance_scale = 1.86 if axis.radii[0] > 0.12 else 0.67
    around = max(1, round(math.tau * axis.radii[len(axis.radii) // 6] / 0.90))
    prior = None
    for row in indices:
        pos = axis.points[row]
        tangent = (axis.points[min(row + 1, len(axis.points) - 1)] - axis.points[max(row - 1, 0)]).normalized()
        right = frame(tangent)[0] if prior is None else (prior - tangent * prior.dot(tangent)).normalized()
        over = tangent.cross(right)
        prior = right
        length = axis.lengths[row]
        radius = axis.radii[row]
        spiral = 0.164 * length + 0.24 * math.sin(0.67 * length + 0.9 * axis.phase)
        for col in range(sides):
            angle = math.tau * col / sides
            torsion = angle + spiral
            swell = 0.054 * math.sin(3 * torsion - length * 0.38) + 0.043 * math.sin(5 * torsion + 0.35)
            if axis.order == 0:
                swell += (0.10 * math.sin(6 * torsion + 1.03) + 0.073 * math.cos(4 * torsion)) * math.exp(-max(0, pos.z) * 1.1)
                scar = math.atan2(math.sin(angle - 1.97), math.cos(angle - 1.97))
                scar_field = (scar / 0.22)**2 + ((pos.z - 2.74 - 0.21 * scar) / 0.31)**2
                swell += 0.059 * math.exp(-((scar_field - 0.65) / 0.62)**2) - 0.044 * math.exp(-scar_field * 4.0)
            if detail and radius > 0.072:
                groove = math.sin(16 * torsion + 1.41 * math.sin(3 * torsion - length * 0.72))
                branch_groove = math.sin(27 * torsion + 1.23 * math.sin(5 * torsion + length * 0.37))
                swell -= min(0.075, radius * 0.115) / radius * max(0, groove)**7
                swell += min(0.019, radius * 0.066) / radius * branch_groove
            shape = 0.76 + 0.088 * math.sin(length * 1.24) if axis.root else 1.0
            radial = right * math.cos(angle) + over * (shape * math.sin(angle))
            data.point(pos + radial * radius * (1 + swell), family, axis.order, axis.phase)

    offset_u, offset_v = axis.phase, axis.phase * 0.35
    for row, (i, j) in enumerate(zip(indices, indices[1:])):
        v0, v1 = offset_v + axis.lengths[i] / distance_scale, offset_v + axis.lengths[j] / distance_scale
        shift0, shift1 = axis.lengths[i] * 0.077, axis.lengths[j] * 0.077
        for col in range(sides):
            next_col = (col + 1) % sides
            u0, u1 = offset_u + around * col / sides, offset_u + around * (col + 1) / sides
            a = start + row * sides
            data.face((a + col, a + next_col, a + sides + next_col, a + sides + col),
                      ((u0 + shift0, v0), (u1 + shift0, v0), (u1 + shift1, v1), (u0 + shift1, v1)), material)

    for is_tip in (False, True):
        ring = start + (len(indices) - 1) * sides if is_tip else start
        center = data.point(axis.points[-1 if is_tip else 0], family, axis.order, axis.phase)
        for col in range(sides):
            a, b = (col, (col + 1) % sides) if is_tip else ((col + 1) % sides, col)
            uv = ((0.5, 0.5), *((0.5 + 0.45 * math.cos(math.tau * k / sides), 0.5 + 0.45 * math.sin(math.tau * k / sides)) for k in (a, b)))
            data.face((center, ring + a, ring + b), uv, material)


def trimmed(axis, start, end):
    return Axis(axis.name, axis.order, axis.guides, axis.points[start:end], axis.radii[start:end],
                axis.lengths[start:end], axis.base, axis.phase, axis.root)


def fused_wood(scaffold, roots, levels, relatives, collection, bark, voxel=0.029):
    data = ChestnutMesh()
    thin = []
    core = [*scaffold, *roots, *(axis for axis in levels[2] if axis.radii[0] >= 0.078)]
    for axis in core:
        family = relatives[axis.name][1]
        sides = 136 if axis.order == 0 else 56 if axis.root or axis.order == 1 else 32
        if axis.root:
            sweep(data, axis, family, sides)
            continue
        stop = next((i for i, r in enumerate(axis.radii) if r < voxel * 1.85), len(axis.points))
        sweep(data, trimmed(axis, 0, min(len(axis.points), stop + 2)), family, sides)
        if stop < len(axis.points) - 2:
            thin.append(trimmed(axis, max(0, stop - 2), len(axis.points)))
    raw = data.object("ChestnutAxialProjection", [bark], collection)
    joined = raw.copy()
    joined.data = raw.data.copy()
    joined.name = "ChestnutWoodMaster"
    collection.objects.link(joined)
    union = joined.modifiers.new("Continuous collar and scaffold forks", "REMESH")
    union.mode = "VOXEL"
    union.voxel_size = voxel
    union.use_smooth_shade = True
    apply(joined, union)
    settle = joined.modifiers.new("Blend union surfaces", "SMOOTH")
    settle.factor = 0.63
    settle.iterations = 2
    apply(joined, settle)
    project_axial(raw.data, joined.data, data.families)
    raw_mesh = raw.data
    bpy.data.objects.remove(raw, do_unlink=True)
    bpy.data.meshes.remove(raw_mesh)
    fused = {axis.name for axis in core}
    for order in (2, 3, 4):
        thin.extend(axis for axis in levels[order] if axis.name not in fused)
    return joined, thin
