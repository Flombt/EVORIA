"""Riparian Salix alba scaffolds, crown growth and axial wood geometry."""

from dataclasses import dataclass
import math
import random

import bpy
from mathutils import Vector

from oak_geometry import Axis, MeshData, UP, frame, apply, transferred_projection


@dataclass
class WillowAxis(Axis):
    parent: str = ""


def axis(name, order, points, parent=None, phase=0.0, root=False):
    result = WillowAxis.make(name, order, points, phase=phase, root=root)
    result.parent = parent or ""
    return result


def scaffolds(profile, overrides=None):
    overrides = overrides or {}
    trunk = axis("Trunk", 0, overrides.get("Trunk", profile["trunk"]))
    limbs = [
        axis(guide["name"], 1, overrides.get(guide["name"], guide["points"]),
             guide["parent"], ((index + 1) * 0.618034) % 1)
        for index, guide in enumerate(profile["limbs"])
    ]
    roots = [
        axis(guide["name"], 1, overrides.get(guide["name"], guide["points"]),
             guide.get("parent", "Trunk"), ((index + 1) * 0.382) % 1, root=True)
        for index, guide in enumerate(profile["roots"])
    ]
    return [trunk, *limbs], roots


def crown_limit(point):
    # The upper crown closes unevenly. Lower growth reaches farther over the water.
    point = point.copy()
    offset = Vector((point.x - 0.87, point.y - 0.05))
    azimuth = math.atan2(offset.y, offset.x)
    asymmetry = 1 + 0.10 * math.sin(azimuth * 3 + 2.3) + 0.055 * math.cos(azimuth * 5)
    taper = max(0.46, 1.0 - 0.016 * max(0, point.z - 13.5) ** 1.56)
    radial = math.hypot(offset.x / 7.53, offset.y / 6.75)
    limit = asymmetry * taper
    if radial > limit:
        offset *= (limit + min(0.12, (radial - limit) * 0.21)) / radial
    point.x, point.y = 0.87 + offset.x, 0.05 + offset.y
    point.z = min(point.z, 21.0 - 0.036 * offset.length_squared)
    return point


def laterals(profile, primary, blockout=False):
    rng = random.Random(profile["seed"] + 113)
    levels = {2: [], 3: [], 4: []}
    for order in (2, 3, 4):
        if blockout and order > 2:
            break
        for parent in primary if order == 2 else levels[order - 1]:
            low = parent.name.startswith("FirstPersonRecurve")
            positions = (6, 11) if order == 2 else ((6, 9) if low else (8, 11)) if order == 3 else (7, 10)
            count = rng.randint(*positions)
            start = 0.48 if parent.name == "Trunk" else 0.21 if order == 2 else 0.16
            phase = rng.uniform(0, math.tau)
            for index in range(count):
                fraction = start + (0.986 - start) * (index + rng.uniform(0.15, 0.92)) / count
                position, tangent, parent_radius = parent.at(fraction)
                across, top = frame(tangent)
                angle = phase + index * rng.uniform(2.01, 2.88) + rng.uniform(-0.38, 0.38)
                outward = across * math.cos(angle) + top * math.sin(angle)
                radial = Vector((position.x - 0.65, position.y, 0)).normalized()
                direction = (
                    tangent * rng.uniform(0.40, 0.92)
                    + outward * rng.uniform(0.55, 0.97)
                    + radial * (0.29 if order < 4 else 0.17)
                    + UP * (0.56 if order == 2 else 0.19 if order == 3 else 0.10)
                ).normalized()
                if low:
                    direction = (tangent * 0.87 + outward * 0.64 - UP * 0.015).normalized()
                    if position.z < 5.0:
                        direction.z = max(direction.z, -0.29)
                        direction.normalize()
                elif order == 2:
                    direction.z = max(0.20, direction.z)
                    direction.normalize()
                lengths = {2: (2.1, 4.65), 3: (0.91, 2.32), 4: (0.34, 0.79)}
                length = rng.uniform(*lengths[order]) * (1.09 - 0.39 * fraction if order < 4 else 1.0)
                if low and order == 2:
                    length *= 0.77
                weight = (rng.uniform(0.05, 0.43) if order == 2 else
                          rng.uniform(0.15, 0.55) if order == 3 else rng.uniform(0.13, 0.45))
                if low:
                    weight *= 0.69 + 0.19 * min(1.0, max(0.0, position.z - 4.0))
                turn = (tangent.cross(outward)) * rng.uniform(-0.17, 0.19) * length
                base = position + outward * parent_radius * (0.32 if order < 4 else 0.46)
                inner = position + direction * (length * 0.36) + turn * 0.27
                outer = position + direction * (length * 0.74) + turn - UP * (weight * length * 0.25)
                end = position + direction * length + turn * 0.66 - UP * (weight * length)
                inner, outer, end = map(crown_limit, (inner, outer, end))
                if low:
                    for point in (inner, outer, end):
                        floor = 2.62 + 0.32 * math.sin(0.62 * point.x + 0.48 * point.y)
                        point.z = floor + math.log1p(math.exp((point.z - floor) * 2.6)) / 2.6
                radius = max(0.0018, parent_radius * rng.uniform(0.31, 0.52))
                radius = min(radius, length * (0.024 if order == 2 else 0.021 if order == 3 else 0.012))
                if order == 4:
                    radius = max(0.0018, radius)
                points = [
                    (*base, radius), (*inner, radius * 0.64),
                    (*outer, radius * 0.30), (*end, max(0.00043, radius * 0.085)),
                ]
                shared = (parent.phase + rng.uniform(-0.115, 0.115)) % 1
                name = f"{parent.name}_{index:02d}"
                levels[order].append(axis(name, order, points, parent.name, shared))
    return levels


def bank_height(x, y, mode="bank"):
    if mode == "flat":
        return 0.0
    if mode == "slope":
        return 0.045 * math.sin(y * 0.9) - 0.08 * max(0.0, x) + 0.05 * max(0.0, -x)
    if mode != "bank":
        raise ValueError(f"Unknown terrain section: {mode}")
    edge = 0.81 + 0.33 * math.sin(y * 0.49) + 0.15 * math.sin(y * 0.96)
    slope = min(1.0, max(0.0, (x - edge) / 2.93))
    shelf = 0.10 * math.sin(3.0 * x + 1.7 * y) * math.sin(math.pi * slope)
    shore = -1.86 * slope ** 1.04
    roughness = 0.045 * math.sin(y * 0.84 + x * 0.39) * math.sin(x * 1.41)
    return shore + shelf + roughness + 0.03 * math.sin(y * 1.3)


def color_wind(point, item, flutter=0.0):
    if item.root:
        return (0, 0, 0, 0)
    rigidity = (0.02, 0.24, 0.51, 0.73, 0.94)[min(4, item.order)]
    return (max(0.0, min(1.0, point.z / 21)) ** 1.55, rigidity, item.phase, flutter)


def ring_rows(item, maximum_step):
    length = item.lengths[-1]
    count = max(2, math.ceil(length / maximum_step))
    return [(distance * length / count, *item.at(distance / count)) for distance in range(count + 1)]


def wood_tube(data, item, sides, maximum_step, material=0, ridges=1.0):
    rows = ring_rows(item, maximum_step)
    offset = len(data.vertices)
    reference = max(1, round(math.tau * max(item.radii) / 0.82))
    previous = None
    for distance, point, direction, radius in rows:
        normal = frame(direction)[0] if previous is None else (previous - direction * previous.dot(direction)).normalized()
        up = direction.cross(normal)
        previous = normal
        young = min(1, radius / 0.135)
        for side in range(sides):
            theta = math.tau * side / sides
            warp = theta + 0.047 * math.sin(distance * 1.08 + item.phase * 9.0)
            warp += 0.031 * math.sin(distance * 2.82 + 3 * theta)
            fluting = 0.061 * math.cos(4 * warp - distance * 0.29) + 0.052 * math.sin(7 * warp + distance * 0.47)
            if item.order == 0:
                fluting += 0.081 * math.sin(6 * warp - 0.9) * max(0.0, 1.0 - point.z / 5.3)
            annual = math.cos(12 * warp + math.sin(distance * 3.9 - 3 * warp))
            fissures = -(max(0.0, annual) ** 8) * (0.031 + 0.017 * math.sin(distance * 3.1 + 5 * theta))
            scale = 1.0 - 0.18 * young if item.root else 1.0
            radial = normal * math.cos(theta) + up * (math.sin(theta) * scale)
            vertex = point + radial * (radius * (1.0 + fluting * young + fissures * young * ridges))
            data.vertices.append(vertex)
            data.colors.append(color_wind(vertex, item))
    shift = item.phase * 0.97
    for row, (previous_row, next_row) in enumerate(zip(rows, rows[1:])):
        v0, v1 = shift + previous_row[0] / 0.82, shift + next_row[0] / 0.82
        ring = offset + row * sides
        for side in range(sides):
            following = (side + 1) % sides
            u0, u1 = shift + side * reference / sides, shift + (side + 1) * reference / sides
            data.face((ring + side, ring + following, ring + sides + following, ring + sides + side),
                      ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), material)
    for row, tip in ((0, False), (len(rows) - 1, True)):
        ring = offset + row * sides
        index = len(data.vertices)
        data.vertices.append(rows[row][1])
        data.colors.append(data.colors[ring])
        for side in range(sides):
            following = (side + 1) % sides
            if not tip:
                data.face((index, ring + following, ring + side), ((0.5, 0.5), (0.75, 0.6), (0.25, 0.6)), material)
            else:
                data.face((index, ring + side, ring + following), ((0.5, 0.5), (0.25, 0.6), (0.75, 0.6)), material)


def solid_wood(primary, roots, materials, collection, fracture):
    original = MeshData()
    for item in [*primary, *roots]:
        wood_tube(original, item, 96 if item.order == 0 else 56, 0.044, ridges=1.0)
    projection = original.object("WillowAxialProjection", materials, collection)
    solid = projection.copy()
    solid.data = projection.data.copy()
    solid.name = "WillowContinuousWood"
    collection.objects.link(solid)
    remesh = solid.modifiers.new("Fuse collet, roots and primary forks", "REMESH")
    remesh.mode = "VOXEL"
    remesh.voxel_size = 0.018
    remesh.use_smooth_shade = True
    apply(solid, remesh)
    smooth = solid.modifiers.new("Round the cambium at unions", "SMOOTH")
    smooth.factor, smooth.iterations = 0.74, 3
    apply(solid, smooth)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=28, radius=1)
    cutter = bpy.context.object
    center = Vector(fracture["center"])
    rx, ry, rz = fracture["radii"]
    for vertex in cutter.data.vertices:
        x, y, z = vertex.co
        corrugation = 1 + 0.12 * math.sin(z * 20 + x * 3) + 0.065 * math.cos(z * 51)
        vertex.co = center + Vector((x * rx * corrugation + z * 0.067, y * ry, z * rz))
    cutter.data.materials.append(materials[0])
    cutter.data.materials.append(materials[1])
    for polygon in cutter.data.polygons:
        polygon.material_index = 1
        polygon.use_smooth = True
    cut = solid.modifiers.new("Carve an oblique cambium fracture", "BOOLEAN")
    cut.operation, cut.solver, cut.object = "DIFFERENCE", "EXACT", cutter
    apply(solid, cut)
    bpy.data.objects.remove(cutter, do_unlink=True)
    transferred_projection(projection, solid, fracture)
    mesh = projection.data
    bpy.data.objects.remove(projection, do_unlink=True)
    bpy.data.meshes.remove(mesh)
    return solid


def author_guides(primary, roots, levels, collection):
    for item in [*primary, *roots, *levels[2]]:
        key = "Guide_" + item.name
        curve = bpy.data.curves.new(key, "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = 1
        curve.bevel_resolution = 1
        spline = curve.splines.new("POLY")
        spline.points.add(len(item.guides) - 1)
        for control, (x, y, z, radius) in zip(spline.points, item.guides):
            control.co, control.radius = (x, y, z, 1), radius
        obj = bpy.data.objects.new(key, curve)
        collection.objects.link(obj)
        obj["axis"] = item.name
        obj["parent_axis"] = item.parent
        obj["order"] = item.order
        obj["age_class"] = "root" if item.root else ("mature" if item.order < 2 else "intermediate")
        obj["tip_tangent"] = list(item.at(1.0)[1])
        obj["flex_weight"] = color_wind(item.points[-1], item)[1]


def read_guide_overrides(path):
    """Load hand edits to the scaffold curves without opening or rewriting their file."""
    with bpy.data.libraries.load(str(path), link=False) as (source, linked):
        linked.objects = [name for name in source.objects if name.startswith("Guide_")]
    result = {}
    for obj in linked.objects:
        points = obj.data.splines[0].points
        result[obj["axis"]] = [(*(obj.matrix_world @ point.co).xyz, point.radius) for point in points]
        curve = obj.data
        bpy.data.objects.remove(obj)
        if curve.users == 0:
            bpy.data.curves.remove(curve)
    if not result:
        raise ValueError(f"No willow guide curves found in {path}")
    return result
