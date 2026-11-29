"""Editable oak guides, swept wood, voxel junctions and bark UV transfer."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform


UP = Vector((0, 0, 1))
X_AXIS = Vector((1, 0, 0))
GOLDEN_ANGLE = math.pi * (3.0 - math.sqrt(5.0))


def frame(direction):
    across = direction.cross(UP if abs(direction.z) < 0.92 else X_AXIS).normalized()
    return across, direction.cross(across)


def ground_height(x, y):
    dish = 0.24 * math.exp(-((x + 3.1) / 1.28) ** 2 - ((y + 1.23) / 0.79) ** 2)
    return 0.19 * math.sin(0.23 * x) * math.sin(0.31 * y) + 0.047 * math.sin(0.8 * x + 0.31 * y) - dish


@dataclass
class Axis:
    name: str
    order: int
    guides: list
    points: list
    radii: list
    lengths: list
    base: Vector
    phase: float
    root: bool = False
    dead: bool = False

    @classmethod
    def make(cls, name, order, guides, base=None, phase=0.0, root=False, dead=False):
        points = [Vector(p[:3]) for p in guides]
        radii = [p[3] for p in guides]
        sampled, sizes = [], []
        for index, (a, b) in enumerate(zip(points, points[1:])):
            last = points[max(0, index - 1)]
            following = points[min(len(points) - 1, index + 2)]
            span = (b - a).length
            count = max(2, math.ceil(span / (0.12 if order < 2 else 0.34)))
            ma = (b - last).normalized() * span * 0.84
            mb = (following - a).normalized() * span * 0.84
            for step in range(count):
                t = step / count
                sampled.append(
                    a * (2 * t**3 - 3 * t**2 + 1) + ma * (t**3 - 2 * t**2 + t)
                    + b * (-2 * t**3 + 3 * t**2) + mb * (t**3 - t**2)
                )
                sizes.append((1 - t) * radii[index] + t * radii[index + 1])
        sampled.append(points[-1])
        sizes.append(radii[-1])
        lengths = [0.0]
        for a, b in zip(sampled, sampled[1:]):
            lengths.append(lengths[-1] + (b - a).length)
        return cls(name, order, guides, sampled, sizes, lengths, Vector(base) if base is not None else sampled[0], phase, root, dead)

    def at(self, fraction):
        from bisect import bisect_right

        distance = self.lengths[-1] * min(1, max(0, fraction))
        i = min(len(self.points) - 2, bisect_right(self.lengths, distance) - 1)
        f = (distance - self.lengths[i]) / (self.lengths[i + 1] - self.lengths[i])
        a, b = self.points[i:i + 2]
        r0, r1 = self.radii[i:i + 2]
        return a.lerp(b, f), (b - a).normalized(), r0 * (1 - f) + r1 * f


def scaffolds(profile):
    height = profile["height"] / 22.5
    girth = profile["diameter"] / 2.25
    trunk = [(x, y, z * height, r * girth) for x, y, z, r in profile["trunk"]]
    axes = [Axis.make("Trunk", 0, trunk, (0, 0, 0))]
    for index, (name, guides) in enumerate(profile["limbs"].items()):
        guides = [(x, y, z * height, r * girth) for x, y, z, r in guides]
        axes.append(Axis.make(name, 1, guides, phase=(index * 0.618) % 1, dead=name in {"StormBreak", "DeadCrown"}))
    for name, guides in profile["roots"].items():
        guides = [(x, y, z, r * girth) for x, y, z, r in guides]
        axes.append(Axis.make("Root_" + name, 1, guides, (0, 0, 0), root=True))
    return axes


def grow_secondary(profile, primary, rng):
    """Grow alternating, apically crowded laterals on the hand-placed axes."""
    levels = {2: [], 3: [], 4: [], 5: []}
    for parent_order, parents in enumerate([primary, levels[2], levels[3], levels[4]], start=1):
        for parent in parents:
            if parent.root or parent.name == "StormBreak" or (parent.dead and parent_order > 2):
                continue
            order = parent_order + 1
            counts = {2: (6, 11), 3: (5, 8), 4: (4, 7), 5: (4, 6)}
            count = rng.randint(*counts[order])
            if parent.dead:
                count = max(2, count // 2)
            start = {2: 0.20, 3: 0.25, 4: 0.24, 5: 0.32}[order]
            if parent.name == "Trunk":
                start = 0.38
            phase = rng.random() * math.tau
            for index in range(count):
                f = start + (1 - start) * ((index + rng.uniform(0.20, 0.86)) / count) ** 0.83
                p, direction, radius = parent.at(f)
                a, b = frame(direction)
                angle = phase + index * GOLDEN_ANGLE + rng.uniform(-0.35, 0.35)
                lateral = a * math.cos(angle) + b * math.sin(angle)
                heading = (direction * rng.uniform(0.31, 0.74) + lateral * 0.79 + UP * rng.uniform(0.03, 0.32)).normalized()
                crown_center = Vector((0, 0.8, 0))
                horizontal = Vector((p.x, p.y, 0)) - crown_center
                if order <= 3 and 2 < horizontal.length < 10.5:
                    heading = (heading + horizontal.normalized() * 0.22).normalized()
                if p.z < 7.2:
                    heading.z = max(0.08, heading.z)
                    heading.normalize()
                length = {2: (2.2, 5.15), 3: (0.91, 2.36), 4: (0.47, 1.02), 5: (0.23, 0.55)}[order]
                length = rng.uniform(*length) * (1.07 - 0.33 * f)
                r0 = radius * rng.uniform(0.26, 0.48)
                drift = (a * math.sin(angle) - b * math.cos(angle)) * length * rng.uniform(-0.29, 0.24)
                end = p + (heading * length) + drift * 0.69 + UP * length * rng.uniform(-0.06, 0.28)
                end.z = min(end.z, profile["height"] - 0.13 - 0.022 * (end.x * end.x + (end.y - 1.25) ** 2))
                base = p + lateral * (0.27 * radius)
                guides = [
                    (*base, r0),
                    (*(p.lerp(end, 0.36) - drift * 0.52), r0 * rng.uniform(0.57, 0.80)),
                    (*(p.lerp(end, 0.72) + drift * 0.12), r0 * 0.36),
                    (*end, max(0.0007, r0 * (0.16 if parent.dead else 0.052))),
                ]
                major_pivot = p if order == 2 else parent.base
                shared_phase = (parent.phase * 0.83 + rng.random() * 0.17) % 1
                name = f"{parent.name}_{index:02d}"
                levels[order].append(Axis.make(name, order, guides, major_pivot, shared_phase, dead=parent.dead))
    return levels


class MeshData:
    def __init__(self):
        self.vertices = []
        self.faces = []
        self.uvs = []
        self.materials = []
        self.colors = []

    def face(self, indices, uv, material=0):
        self.faces.append(indices)
        self.uvs.extend(uv)
        self.materials.append(material)

    def object(self, name, materials, collection, smooth=True):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.vertices, [], self.faces, shade_flat=not smooth)
        corrected = mesh.validate(verbose=False)
        if corrected:
            raise ValueError(f"Blender corrected invalid geometry in {name}")
        for material in materials:
            mesh.materials.append(material)
        if self.materials:
            mesh.polygons.foreach_set("material_index", np.asarray(self.materials, dtype=np.int32))
        if self.uvs:
            uv = mesh.uv_layers.new(name="SurfaceUV")
            uv.uv.foreach_set("vector", np.asarray(self.uvs, dtype=np.float32).ravel())
        if self.colors:
            color = mesh.color_attributes.new(name="Wind", type="FLOAT_COLOR", domain="POINT")
            color.data.foreach_set("color", np.asarray(self.colors, dtype=np.float32).ravel())
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        collection.objects.link(obj)
        return obj


def wind_at(point, stiffness, phase, flex):
    return (min(1.0, max(0.0, point.z / 22.5)) ** 1.55, stiffness, phase, flex)


def tube(data, axis, sides, step=1, material=0, cap_material=None):
    indices = list(range(0, len(axis.points) - 1, step)) + [len(axis.points) - 1]
    offset = len(data.vertices)
    reference = round(max(1, math.tau * min(axis.radii[0], axis.radii[int(len(axis.radii) * 0.36)] * 1.18)))
    shift = ((sum(map(ord, axis.name)) * 0.0687) % 1, (sum(map(ord, axis.name)) * 0.0821) % 1)
    prior = None
    for row in indices:
        point = axis.points[row]
        tangent = (axis.points[min(row + 1, len(axis.points) - 1)] - axis.points[max(row - 1, 0)]).normalized()
        right = frame(tangent)[0] if prior is None else (prior - tangent * prior.dot(tangent)).normalized()
        up = tangent.cross(right)
        prior = right
        distance = axis.lengths[row]
        radius = axis.radii[row]
        for j in range(sides):
            angle = j / sides * math.tau
            swirl = angle + 0.19 * math.sin(distance * 0.47 + axis.phase * 5.7)
            lobes = 0.068 * math.sin(3 * swirl + 0.54) + 0.052 * math.cos(5 * swirl - distance * 0.43)
            cords = 0.024 * math.sin(9 * swirl + 1.1 * math.sin(distance * 0.66))
            if axis.order == 0:
                lobes += 0.065 * math.cos(swirl * 7 + point.z * 0.63) * max(0.10, 1.0 - point.z / 4.8)
            elongation = 1.0 if not axis.root else 0.77 + 0.13 * math.sin(distance * 1.58)
            radial = right * math.cos(swirl) + up * (math.sin(swirl) * elongation)
            end_split = 0.0
            if cap_material is not None and row >= indices[-3]:
                end_split = (0.16 * math.sin(swirl * 3.0) + 0.095 * math.sin(swirl * 9.0 - 0.3)) * (distance / axis.lengths[-1]) ** 16
            vertex = point + radial * radius * (1 + lobes + cords) + tangent * end_split
            data.vertices.append(vertex)
            data.colors.append(wind_at(vertex, min(0.96, axis.order * 0.17), axis.phase, 0.0) if not axis.root else (0, 0, 0, 0))
    for row in range(len(indices) - 1):
        v0 = shift[1] + axis.lengths[indices[row]]
        v1 = shift[1] + axis.lengths[indices[row + 1]]
        for j in range(sides):
            k = (j + 1) % sides
            a = offset + row * sides
            u0 = shift[0] + j * reference / sides
            u1 = shift[0] + (j + 1) * reference / sides
            data.face((a + j, a + k, a + sides + k, a + sides + j), ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), material)
    # Triangular caps give the broken surface concentric grain UVs and stay closed for voxel union.
    for is_tip in (False, True):
        ring = offset + (len(indices) - 1) * sides if is_tip else offset
        center_index = len(data.vertices)
        lift = (-0.095 if cap_material is not None else 0.0) if is_tip else 0.0
        end = axis.points[-1] + (axis.points[-1] - axis.points[-2]).normalized() * lift if is_tip else axis.points[0]
        data.vertices.append(end)
        data.colors.append(data.colors[ring])
        for j in range(sides):
            k = (j + 1) % sides
            center_u, width = (0.749, 0.225) if cap_material is not None else (0.5, 0.46)
            radial = lambda s: (center_u + width * math.cos(math.tau * s / sides), 0.5 + 0.46 * math.sin(math.tau * s / sides))
            vertices = (center_index, ring + j, ring + k) if is_tip else (center_index, ring + k, ring + j)
            uvs = ((center_u, 0.5), radial(j), radial(k)) if is_tip else ((center_u, 0.5), radial(k), radial(j))
            data.face(vertices, uvs, cap_material if is_tip and cap_material is not None else material)


def apply(obj, modifier):
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=modifier.name)


def hollow_cutter(spec, collection, materials):
    center, radii = spec["center"], spec["radii"]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1)
    cutter = bpy.context.object
    cutter.name = "BasalHollowTool"
    for scene_collection in list(cutter.users_collection):
        scene_collection.objects.unlink(cutter)
    collection.objects.link(cutter)
    for vertex in cutter.data.vertices:
        x, y, z = vertex.co
        theta = math.atan2(x, z)
        crease = 1 + 0.11 * math.sin(theta * 3.0 + 1.4) + 0.12 * math.sin(z * 21 + y * 4.3) + 0.041 * math.sin(z * 68 + x * 14)
        vertex.co = (
            center[0] + x * radii[0] * crease - 0.087 * z + 0.046 * math.sin(z * 5.3),
            center[1] + (y + 0.080 * math.sin(x * 15.9 + z * 17.2)) * radii[1] + 0.12 * z,
            center[2] + z * radii[2] * (1 + 0.12 * math.cos(theta * 5.7)),
        )
    for material in materials:
        cutter.data.materials.append(material)
    for poly in cutter.data.polygons:
        poly.material_index = 1
        poly.use_smooth = True
    cutter.data.update()
    return cutter


def transferred_projection(source, target, cavity):
    """Transfer axial coordinates and ease their joins on the continuous surface."""
    original, mesh = source.data, target.data
    original.calc_loop_triangles()
    vertices = [v.co.copy() for v in original.vertices]
    triangles = [tuple(t.vertices) for t in original.loop_triangles]
    source_uv = original.uv_layers["SurfaceUV"].data
    source_color = original.color_attributes["Wind"].data
    source_uvs = [tuple(Vector((*source_uv[i].uv, 0)) for i in t.loops) for t in original.loop_triangles]
    source_indices = [original.polygons[t.polygon_index].material_index for t in original.loop_triangles]
    bvh = BVHTree.FromPolygons(vertices, triangles, all_triangles=True)
    uv = mesh.uv_layers.get("SurfaceUV") or mesh.uv_layers.new(name="SurfaceUV")
    for other in list(mesh.uv_layers):
        if other.name != "SurfaceUV":
            mesh.uv_layers.remove(other)
    uv = mesh.uv_layers["SurfaceUV"]
    mesh.uv_layers.active = uv
    uv.active_render = True
    coords = [v.co.copy() for v in mesh.vertices]
    base_uv = np.empty((len(coords), 2), dtype=np.float32)
    colors = np.empty((len(coords), 4), dtype=np.float32)
    projection_mat = np.empty(len(coords), dtype=np.int32)
    for i, position in enumerate(coords):
        nearest, _, index, _ = bvh.find_nearest(position)
        a, b, c = triangles[index]
        base_uv[i] = barycentric_transform(nearest, vertices[a], vertices[b], vertices[c], *source_uvs[index]).xy
        closest = min((a, b, c), key=lambda j: (vertices[j] - nearest).length_squared)
        colors[i] = source_color[closest].color
        projection_mat[i] = source_indices[index]

    pairs = np.empty(len(mesh.edges) * 2, dtype=np.int32)
    mesh.edges.foreach_get("vertices", pairs)
    starts, ends = pairs.reshape(-1, 2).T
    wood_edge = (projection_mat[starts] == 0) & (projection_mat[ends] == 0)
    starts, ends = starts[wood_edge], ends[wood_edge]
    for _ in range(3):
        span = base_uv[ends] - base_uv[starts]
        span -= np.rint(span)
        seam = np.clip((np.linalg.norm(span, axis=1) - 0.09) * 5.4, 0.07, 1.0)
        weight = np.zeros(len(coords), dtype=np.float32)
        shift = np.zeros_like(base_uv)
        np.add.at(weight, starts, seam)
        np.add.at(weight, ends, seam)
        np.add.at(shift, starts, span * seam[:, None])
        np.add.at(shift, ends, -span * seam[:, None])
        base_uv += 0.37 * shift / np.maximum(weight[:, None], 0.14)

    output_uv = np.empty((len(mesh.loops), 2), dtype=np.float32)
    output_mat = np.empty(len(mesh.polygons), dtype=np.int32)
    for poly in mesh.polygons:
        inside = poly.material_index == 1
        indices = tuple(poly.vertices)
        material = 1 if inside or all(projection_mat[v] == 1 for v in indices) else 0
        output_mat[poly.index] = material
        if inside:
            cx, cy, _ = cavity["center"]
            rx, ry, _ = cavity["radii"]
            for loop, v in zip(poly.loop_indices, indices):
                x, y, z = coords[v]
                # The opening faces -Y. Keep the angular cut on the missing front of the ellipsoid.
                around = math.atan2((x - cx) / rx, (y - cy) / ry)
                output_uv[loop] = (0.25 + 0.224 * around / math.pi, z * 0.90 + 0.079 * y)
        else:
            root = base_uv[indices[0]]
            for loop, v in zip(poly.loop_indices, indices):
                delta = base_uv[v] - root
                output_uv[loop] = root + delta - np.rint(delta)
    uv.uv.foreach_set("vector", output_uv.ravel())
    mesh.polygons.foreach_set("material_index", output_mat)
    attr = mesh.color_attributes.get("Wind") or mesh.color_attributes.new(name="Wind", type="FLOAT_COLOR", domain="POINT")
    attr.data.foreach_set("color", colors.ravel())
    mesh.update()


def solid_wood(axes, materials, collection, spec, voxel):
    source_data = MeshData()
    for axis in axes:
        sides = 100 if axis.order == 0 else 48 if axis.order == 1 else 16
        tube(source_data, axis, sides, cap_material=1 if axis.name == "StormBreak" else None)
    source = source_data.object("BarkProjectionGuides", materials, collection)
    solid = source.copy()
    solid.data = source.data.copy()
    solid.name = "ClosedOakWood"
    collection.objects.link(solid)
    modifier = solid.modifiers.new("Fuse collet and forks", "REMESH")
    modifier.mode = "VOXEL"
    modifier.voxel_size = voxel
    modifier.use_smooth_shade = True
    apply(solid, modifier)
    modifier = solid.modifiers.new("Round voxel junctions", "SMOOTH")
    modifier.factor = 0.91
    modifier.iterations = 4
    apply(solid, modifier)
    cutter = hollow_cutter(spec, collection, materials)
    modifier = solid.modifiers.new("Carve the basal hollow", "BOOLEAN")
    modifier.operation = "DIFFERENCE"
    modifier.solver = "EXACT"
    modifier.object = cutter
    apply(solid, modifier)
    bpy.data.objects.remove(cutter, do_unlink=True)
    transferred_projection(source, solid, spec)
    original_mesh = source.data
    bpy.data.objects.remove(source, do_unlink=True)
    bpy.data.meshes.remove(original_mesh)
    return solid


def copy_mesh(source, name, collection, ratio):
    result = source.copy()
    result.data = source.data.copy()
    result.name = name
    result.data.name = name
    collection.objects.link(result)
    if ratio < 1:
        mod = result.modifiers.new("Preserve outline with fewer triangles", "DECIMATE")
        mod.ratio = ratio
        mod.use_collapse_triangulate = True
        apply(result, mod)
    return result


def create_guides(axes, collection):
    for axis in axes:
        curve = bpy.data.curves.new("Guide_" + axis.name, "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = 0.012
        spline = curve.splines.new("POLY")
        spline.points.add(len(axis.guides) - 1)
        for point, (x, y, z, radius) in zip(spline.points, axis.guides):
            point.co = (x, y, z, 1)
            point.radius = radius
        obj = bpy.data.objects.new(curve.name, curve)
        collection.objects.link(obj)
        obj["axis"] = axis.name
        obj["root"] = axis.root


def ground_mesh(collection, material):
    data = MeshData()
    n = 197
    extent = 360
    def coordinate(i):
        param = i / (n - 1) * 2 - 1
        return 0.5 * extent * (param * 0.102 + 0.898 * param**3)

    for j in range(n):
        y = coordinate(j)
        for i in range(n):
            x = coordinate(i)
            data.vertices.append((x, y, ground_height(x, y)))
    for j in range(n - 1):
        for i in range(n - 1):
            a = j * n + i
            indices = (a, a + 1, a + n + 1, a + n)
            data.face(indices, [(data.vertices[v][0] / 2.3, data.vertices[v][1] / 2.3) for v in indices])
    return data.object("TreeLaboratory_Ground", [material], collection)
