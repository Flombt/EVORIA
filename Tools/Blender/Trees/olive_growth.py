"""Architecture and swept wood for the open crown of a veteran olive."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Vector

from beech_growth import attach_families
from oak_geometry import Axis, MeshData, UP, apply, copy_mesh, frame, hollow_cutter, transferred_projection


@dataclass
class Growth:
    axis: Axis
    parent: str
    family: int


class OliveMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.families = []

    def point(self, position, family, order, phase, flex=0.0):
        self.vertices.append(position)
        self.families.append(family)
        anchor = min(1, max(0, (position.z - 1.85) / 5.45)) ** 1.2
        self.colors.append((anchor, min(1, order * 0.18), phase, flex) if family >= 0 else (0, 0, 0, 0))

    def object(self, name, materials, collection, smooth=True):
        obj = super().object(name, materials, collection, smooth)
        attach_families(obj.data, np.asarray(self.families, dtype=np.int32))
        return obj


def authored(profile):
    trunk = Growth(Axis.make("Trunk", 0, profile["trunk"]), "", 0)
    ribs = [Growth(Axis.make(name, 0, points, phase=(i * 0.263 + 0.23) % 1, dead=name == "DrySpur"),
                   "Trunk", 0) for i, (name, points) in enumerate(profile["ribs"].items())]
    limbs = [Growth(Axis.make(name, 1, points, phase=(i * 0.618 + 0.19) % 1),
                    profile["parents"].get(name, "Trunk"), i + 1)
             for i, (name, points) in enumerate(profile["limbs"].items())]
    roots = [Growth(Axis.make("Root_" + name, 1, points, root=True, phase=i * 0.137),
                    {"WestFork": "Root_WestFoot", "EastFork": "Root_EastFoot"}.get(name, "Trunk"), -1)
             for i, (name, points) in enumerate(profile["roots"].items())]
    return [trunk, *ribs, *limbs, *roots], limbs, roots


def branch_limits(end, order):
    # Leave an open central area and round off the ends of the asymmetric crown.
    lateral = Vector((end.x - 0.05, (end.y - 0.22) * 1.16, 0))
    limit = 5.25 - 0.16 * max(0, end.z - 5.35)
    if lateral.length > limit:
        correction = lateral.normalized() * (lateral.length - limit) * 0.82
        end.x -= correction.x
        end.y -= correction.y / 1.16
    roof = 7.89 - 0.072 * ((end.x - 0.55) ** 2 + (end.y - 0.58) ** 2)
    end.z = min(roof - 0.012 * order, max(2.55, end.z))
    return end


def grow_crown(limbs, seed):
    rng = random.Random(seed + 17)
    levels = {1: limbs}
    # Longer rising axes precede forked, partly pendulous terminal shoots.
    settings = {
        2: ((5, 7), 0.34, (1.03, 1.88), (0.32, 0.52)),
        3: ((4, 6), 0.23, (0.54, 1.11), (0.30, 0.52)),
        4: ((4, 6), 0.23, (0.30, 0.63), (0.26, 0.50)),
        5: ((3, 4), 0.22, (0.21, 0.43), (0.30, 0.56)),
    }
    for order, (count_range, start, lengths, tapers) in settings.items():
        children = levels[order] = []
        for parent in levels[order - 1]:
            axis = parent.axis
            count = rng.randint(*count_range)
            roll = rng.random() * math.tau
            for index in range(count):
                f = start + (0.99 - start) * (index + rng.uniform(0.14, 0.91)) / count
                point, tangent, radius = axis.at(f)
                side, other = frame(tangent)
                angle = roll + (index // 2) * math.pi * 0.52 + (index % 2) * math.pi + rng.uniform(-0.52, 0.52)
                spread = math.cos(angle) * side + math.sin(angle) * other
                forward = rng.uniform(0.20, 0.83) + 0.43 * f
                bias = rng.uniform(0.16, 0.78) if order == 2 else rng.uniform(-0.38, 0.51)
                outward = Vector((point.x - 0.32, point.y - 0.10, 0)).normalized()
                direction = (tangent * forward + spread * rng.uniform(0.62, 1.0) + UP * bias + outward * 0.17).normalized()
                length = rng.uniform(*lengths) * (1.20 - f * 0.31)
                root = point + spread * radius * 0.12 - tangent * radius * 0.20
                end = branch_limits(point + direction * length, order)
                arc = spread * rng.uniform(-0.18, 0.13) * length
                rise = UP * (rng.uniform(0.015, 0.19) if order >= 3 else rng.uniform(-0.13, 0.13)) * length
                r0 = max(0.00155, radius * rng.uniform(*tapers))
                p1 = point.lerp(end, 0.33) + arc + rise
                p2 = point.lerp(end, 0.70) + arc * 0.67 + rise * 0.72
                guides = [(*root, r0), (*p1, r0 * 0.73), (*p2, r0 * 0.43),
                          (*end, max(0.00048, r0 * 0.135))]
                name = f"{axis.name}.{index:02}"
                children.append(Growth(Axis.make(name, order, guides, root, axis.phase), axis.name, parent.family))
    return levels


def sweep(data, growth, sides, step=1):
    axis = growth.axis
    rows = list(range(0, len(axis.points) - 1, step)) + [len(axis.points) - 1]
    first = len(data.vertices)
    pitch = 0.86
    repeats = max(1, round(math.tau * axis.radii[int(0.33 * len(axis.radii))] / pitch))
    angular_uv = []
    previous_right = None
    phase = axis.phase * math.tau
    for row in rows:
        center = axis.points[row]
        radius = axis.radii[row]
        tangent = (axis.points[min(len(axis.points) - 1, row + 1)] - axis.points[max(0, row - 1)]).normalized()
        right = frame(tangent)[0] if previous_right is None else (previous_right - tangent * tangent.dot(previous_right)).normalized()
        cross = tangent.cross(right)
        previous_right = right
        distance = axis.lengths[row]
        ancient = min(1.0, radius / 0.34)
        twist = 0.49 * distance + 0.47 * math.sin(0.88 * distance + phase) if axis.order < 2 else 0.17 * distance
        angular_uv.append(axis.phase - twist / math.tau * repeats)
        for col in range(sides):
            angle = math.tau * col / sides
            fiber = angle - twist + phase
            lobes = 0.13 * math.cos(3 * fiber + 0.63) + 0.092 * math.cos(5 * fiber - 0.74)
            lobes += 0.058 * math.sin(7 * fiber + 0.61 * distance)
            cords = 0.053 * math.sin(11 * fiber + math.sin(2.2 * distance + 1.3))
            cords += 0.029 * math.cos(19 * fiber + 1.3 * math.sin(distance * 2.7 + phase))
            cords += 0.013 * math.sin(33 * fiber + 0.83 * math.sin(distance * 7.15))
            shape = 1 + (lobes + cords) * (0.22 + ancient * 0.78)
            if axis.root:
                shape += 0.09 * math.cos(4 * fiber + 0.78 * distance)
            vertical = 0.66 + 0.10 * math.sin(distance * 1.44) if axis.root else 1.0
            outward = right * math.cos(angle) + cross * (vertical * math.sin(angle))
            vertex = center + outward * (radius * shape)
            if axis.dead:
                vertex += tangent * (0.10 * (distance / axis.lengths[-1]) ** 8 * math.sin(5 * fiber))
            data.point(vertex, growth.family, axis.order, axis.phase)
    style = int(axis.dead)
    for row, (lo, hi) in enumerate(zip(rows, rows[1:])):
        a = first + row * sides
        v0, v1 = axis.lengths[lo] / pitch + axis.phase, axis.lengths[hi] / pitch + axis.phase
        for col in range(sides):
            following = (col + 1) % sides
            u0, u1 = repeats * col / sides, repeats * (col + 1) / sides
            low, high = angular_uv[row:row + 2]
            data.face((a + col, a + following, a + sides + following, a + sides + col),
                      ((u0 + low, v0), (u1 + low, v0), (u1 + high, v1), (u0 + high, v1)), style)
    for is_tip, row in ((False, 0), (True, -1)):
        ring = first + (len(rows) - 1) * sides if is_tip else first
        center_index = len(data.vertices)
        data.point(axis.points[row], growth.family, axis.order, axis.phase)
        for col in range(sides):
            following = (col + 1) % sides
            indices = (col, following) if is_tip else (following, col)
            uv = [(0.5 + 0.38 * math.cos(math.tau * k / sides),
                   0.5 + 0.38 * math.sin(math.tau * k / sides)) for k in indices]
            data.face((center_index, ring + indices[0], ring + indices[1]), ((0.5, 0.5), *uv), style)


def fused_wood(scaffold, included, cavity, collection, materials):
    # Fuse only the collet and main forks; smaller axes keep efficient continuous rings.
    from mathutils.kdtree import KDTree

    data = OliveMesh()
    for growth in scaffold + included:
        axis = growth.axis
        sides = 112 if axis.name == "Trunk" else 64 if axis.order == 0 or axis.root else 45 if axis.order == 1 else 20
        sweep(data, growth, sides)
    raw = data.object("OliveFlowUVSource", materials, collection)
    solid = copy_mesh(raw, "OliveSculptedBole", collection, 1)
    remesh = solid.modifiers.new("Fuse overlapping live grain and root collars", "REMESH")
    remesh.mode = "VOXEL"
    remesh.voxel_size = 0.018
    remesh.use_smooth_shade = True
    apply(solid, remesh)
    smooth = solid.modifiers.new("Soften fused ridges", "SMOOTH")
    smooth.factor = 0.74
    smooth.iterations = 4
    apply(solid, smooth)
    cutter = hollow_cutter(cavity, collection, materials)
    cut = solid.modifiers.new("Carve the recessed heartwood", "BOOLEAN")
    cut.operation = "DIFFERENCE"
    cut.solver = "EXACT"
    cut.object = cutter
    apply(solid, cut)
    bpy.data.objects.remove(cutter, do_unlink=True)
    transferred_projection(raw, solid, cavity)
    lookup = KDTree(len(data.vertices))
    for index, vertex in enumerate(data.vertices):
        lookup.insert(vertex, index)
    lookup.balance()
    families = np.asarray([data.families[lookup.find(v.co)[1]] for v in solid.data.vertices], dtype=np.int32)
    attach_families(solid.data, families)
    mesh = raw.data
    bpy.data.objects.remove(raw, do_unlink=True)
    bpy.data.meshes.remove(mesh)
    return solid


def axis_curves(growths, owner):
    for growth in growths:
        axis = growth.axis
        curve = bpy.data.curves.new("Guide_" + axis.name, "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = 0.014
        spline = curve.splines.new("POLY")
        spline.points.add(len(axis.guides) - 1)
        for point, (x, y, z, radius) in zip(spline.points, axis.guides):
            point.co = (x, y, z, 1)
            point.radius = radius
        obj = bpy.data.objects.new(curve.name, curve)
        owner.objects.link(obj)
        obj["parent_axis"] = growth.parent
        obj["ramification_order"] = axis.order
        obj["maturity"] = 1.0 if axis.order < 2 else max(0.1, 1 - axis.order * 0.17)
        obj["flexibility"] = min(1.0, 0.2 * axis.order) if not axis.root else 0.0
