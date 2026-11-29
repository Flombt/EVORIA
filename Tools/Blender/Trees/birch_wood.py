"""Birch-specific axial sections, fused junctions and UV reprojection."""

from collections import Counter, defaultdict
import math

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform

from beech_growth import BeechMesh, attach_families
from birch_surfaces import WOOD_SLOTS, stem_v
from oak_geometry import Axis, apply, copy_mesh, frame


def motion_families(growth):
    families = {growth.stem.name: 0, **{root.name: -1 for root in growth.roots}}
    families.update((axis.name, k) for k, axis in enumerate(growth.boughs, 1))
    for level in growth.levels.values():
        for axis in level:
            families[axis.name] = families[growth.parent[axis.name]]
    return families


def section(axis, row, prior):
    tangent = (axis.points[min(row + 1, len(axis.points) - 1)] - axis.points[max(0, row - 1)]).normalized()
    across = frame(tangent)[0] if prior is None else (prior - tangent * prior.dot(tangent)).normalized()
    return tangent, across, tangent.cross(across)


def wood_slot(axis, radius):
    if axis.root:
        return 3
    if axis.name == "Stem":
        return 0
    return 1 if axis.order == 1 or radius >= 0.017 else 2


def sweep(mesh, axis, family, sides, step=1):
    rows = list(range(0, len(axis.points) - 1, step)) + [len(axis.points) - 1]
    start = len(mesh.vertices)
    frames = []
    prior = None
    for index in rows:
        tangent, across, upper = section(axis, index, prior)
        prior = across
        p, r, d = axis.points[index], axis.radii[index], axis.lengths[index]
        sill = (0.71 + 0.11 * math.sin(d * 3.10 + axis.phase * 4.5)) if axis.root else 1.0
        flares = math.exp(-max(0, p.z) * 1.7) if axis.name == "Stem" else 0.0
        for k in range(sides):
            angle = math.tau * k / sides
            bend = angle + 0.052 * math.sin(d * 0.85 + axis.phase * math.tau)
            ridges = (0.045 * math.sin(3 * bend + d * 0.79) + 0.024 * math.cos(5 * bend - d * 1.61)
                      + flares * (0.073 * math.cos(6 * bend + d * 0.86) + 0.042 * math.sin(9 * bend)))
            if axis.name == "Stem":
                scar_u = math.remainder(angle - math.tau * 0.475, math.tau)
                scar_d = (p.z - 1.67 + 0.047 * abs(scar_u))
                ridges += 0.080 * math.exp(-((scar_u / 0.44)**2 + (scar_d / 0.11)**2))
            radial = across * math.cos(bend) + upper * (math.sin(bend) * sill)
            mesh.point(p + radial * r * (1 + ridges), family, axis.order, axis.phase)
        frames.append((p, r, d))

    scales = {1: (1.03, 2.80), 2: (0.40, 0.96), 3: (0.93, 1.25)}
    for j, ((p, r, d), (q, s, e)) in enumerate(zip(frames, frames[1:])):
        material = wood_slot(axis, (r + s) * 0.5)
        u_scale, v_scale = scales.get(material, (1, 1))
        source_radius = axis.radii[0]
        # Use a cylindrical branch chart with sufficient tile density, retaining a visible seam only
        # where the UV wraps. On smaller axes a compact arc uses a fraction of a repeat.
        angular_scale = 1.0 if material == 0 else min(1.0, max(0.16, math.tau * source_radius / u_scale))
        v0, v1 = (stem_v(p.z), stem_v(q.z)) if material == 0 else (axis.phase + d / v_scale, axis.phase + e / v_scale)
        phase = 0.0 if material == 0 else axis.phase
        base = start + sides * j
        for k in range(sides):
            following = (k + 1) % sides
            u0, u1 = phase + k / sides * angular_scale, phase + (k + 1) / sides * angular_scale
            mesh.face((base + k, base + following, base + sides + following, base + sides + k),
                      ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), material)

    for end in (False, True):
        p, r, _ = frames[-1 if end else 0]
        ring = start + (len(rows) - 1 if end else 0) * sides
        center = len(mesh.vertices)
        mesh.point(p, family, axis.order, axis.phase)
        material = wood_slot(axis, r)
        for k in range(sides):
            next_k = (k + 1) % sides
            a, b = (k, next_k) if end else (next_k, k)
            if material == 0:
                v = stem_v(p.z)
                coords = ((0.5, v - 0.00031), (k / sides, v), ((k + 1) / sides, v))
                if not end:
                    coords = (coords[0], coords[2], coords[1])
            else:
                angles = (math.tau * a / sides, math.tau * b / sides)
                coords = ((0.5, 0.5), *((0.5 + 0.25 * math.cos(t), 0.5 + 0.25 * math.sin(t)) for t in angles))
            mesh.face((center, ring + a, ring + b), coords, material)


def segment(axis, start, end):
    samples = axis.points[start:end]
    return Axis(axis.name, axis.order, axis.guides, samples, axis.radii[start:end],
                axis.lengths[start:end], axis.base, axis.phase, axis.root)


def split_structure(growth, voxel):
    support = [*growth.roots]
    tails = []
    for axis in (growth.stem, *growth.boughs):
        cut = next((i for i, radius in enumerate(axis.radii) if radius < 1.92 * voxel), len(axis.points) - 2)
        if cut < 5:
            tails.append(axis)
            continue
        # The cap is covered by the matching thin, tapered section, with both charts sharing UVs.
        support.append(segment(axis, 0, min(len(axis.points), cut + 1)))
        tails.append(segment(axis, max(0, cut - 2), len(axis.points)))
    return support, tails


class Projection:
    """Nearest source triangle with independent axial charts for the four wood tissues."""

    def __init__(self, mesh):
        mesh.calc_loop_triangles()
        self.points = [v.co.copy() for v in mesh.vertices]
        self.tris = list(mesh.loop_triangles)
        uv = mesh.uv_layers["SurfaceUV"].data
        self.tex = np.array([value.uv[:] for value in uv], dtype=np.float32)
        self.candidates = {}
        self.bvh = self.make_bvh(self.tris)
        for slot in range(len(WOOD_SLOTS)):
            subset = [triangle for triangle in self.tris if triangle.material_index == slot]
            if subset:
                self.candidates[slot] = (self.make_bvh(subset), subset)
        self.wind = np.empty(len(mesh.vertices) * 4, dtype=np.float32)
        mesh.color_attributes["Wind"].data.foreach_get("color", self.wind)
        self.wind = self.wind.reshape(-1, 4)
        self.family = np.empty(len(mesh.vertices), dtype=np.int32)
        mesh.attributes["BranchIndex"].data.foreach_get("value", self.family)

    def make_bvh(self, triangles):
        return BVHTree.FromPolygons(self.points, [tuple(t.vertices) for t in triangles], all_triangles=True)

    def project(self, output):
        material = np.empty(len(output.polygons), dtype=np.int32)
        layout = np.empty((len(output.loops), 2), dtype=np.float32)
        families = np.empty(len(output.vertices), dtype=np.int32)
        wind = np.empty((len(output.vertices), 4), dtype=np.float32)
        vertices = [v.co.copy() for v in output.vertices]
        dominant = []
        for i, point in enumerate(vertices):
            near, _, index, _ = self.bvh.find_nearest(point)
            tri = self.tris[index]
            dominant.append(tri.material_index)
            closest = min(tri.vertices, key=lambda src: (self.points[src] - near).length_squared)
            families[i], wind[i] = self.family[closest], self.wind[closest]

        # Sample each face from one chart, so a root joint cannot span unrelated UV islands.
        def uv_at(v, slot):
            near, _, index, _ = self.candidates[slot][0].find_nearest(vertices[v])
            tri = self.candidates[slot][1][index]
            target = [Vector((*self.tex[i], 0)) for i in tri.loops]
            xyz = [self.points[i] for i in tri.vertices]
            mapped = barycentric_transform(near, *xyz, *target)
            return (mapped.x, mapped.y)

        cached = {}
        for poly in output.polygons:
            slots = Counter(dominant[v] for v in poly.vertices)
            slot = slots.most_common(1)[0][0]
            material[poly.index] = slot
            coords = []
            for v in poly.vertices:
                key = (v, slot)
                if key not in cached:
                    cached[key] = uv_at(v, slot)
                coords.append(cached[key])
            coords = np.asarray(coords)
            diff = coords - coords[0]
            diff[:, 0] -= np.rint(diff[:, 0])
            if slot != 0:
                diff[:, 1] -= np.rint(diff[:, 1])
            layout[poly.loop_start:poly.loop_start + poly.loop_total] = coords[0] + diff

        for layer in list(output.uv_layers):
            output.uv_layers.remove(layer)
        uv = output.uv_layers.new(name="SurfaceUV")
        uv.uv.foreach_set("vector", layout.ravel())
        uv.active_render = True
        output.polygons.foreach_set("material_index", material)
        attr = output.color_attributes.get("Wind") or output.color_attributes.new(name="Wind", type="FLOAT_COLOR", domain="POINT")
        attr.data.foreach_set("color", wind.ravel())
        attach_families(output, families)
        output.update()


def materials_in_order(materials):
    return [materials[name] for name in WOOD_SLOTS]


def fuse(axes, families, collection, materials, voxel, name):
    data = BeechMesh()
    for axis in axes:
        sides = 104 if axis.name == "Stem" else 32 if axis.radii[0] > 0.050 else 16
        sweep(data, axis, families[axis.name], sides)
    raw = data.object(name + " Projection", materials_in_order(materials), collection)
    projection = Projection(raw.data)
    model = copy_mesh(raw, name, collection, 1.0)
    modifier = model.modifiers.new("Local union of collars and major forks", "REMESH")
    modifier.mode = "VOXEL"
    modifier.voxel_size = voxel
    modifier.use_smooth_shade = True
    apply(model, modifier)
    soften = model.modifiers.new("Ease grafts and preserve narrow root silhouettes", "SMOOTH")
    soften.factor, soften.iterations = 0.67, 3
    apply(model, soften)
    projection.project(model.data)
    input_mesh = raw.data
    bpy.data.objects.remove(raw, do_unlink=True)
    bpy.data.meshes.remove(input_mesh)
    return model


def wood_relief(obj, fields, strength, name="Birch bark ridges"):
    mesh = obj.data
    n = len(mesh.vertices)
    morph = np.zeros(n, dtype=np.float32)
    weights = np.zeros(n, dtype=np.float32)
    loop_count = len(mesh.loops)
    uv = np.empty(loop_count * 2, dtype=np.float32)
    vertex_indices = np.empty(loop_count, dtype=np.int32)
    sizes = np.empty(len(mesh.polygons), dtype=np.int32)
    slots = np.empty_like(sizes)
    mesh.uv_layers["SurfaceUV"].uv.foreach_get("vector", uv)
    mesh.loops.foreach_get("vertex_index", vertex_indices)
    mesh.polygons.foreach_get("loop_total", sizes)
    mesh.polygons.foreach_get("material_index", slots)
    loop_slots = np.repeat(slots, sizes)
    uv = uv.reshape(-1, 2)
    for style in ("Birch_Stem", "Birch_Cork"):
        matches = loop_slots == WOOD_SLOTS.index(style)
        field = fields[style]
        h, w = field.shape
        x, y = (np.remainder(uv[matches], 1) * np.array((w, h)) - 0.5).T
        ix, iy = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
        fx, fy = x - ix, y - iy
        lo = field[iy % h, ix % w] * (1 - fx) + field[iy % h, (ix + 1) % w] * fx
        hi = field[(iy + 1) % h, ix % w] * (1 - fx) + field[(iy + 1) % h, (ix + 1) % w] * fx
        indices = vertex_indices[matches]
        np.add.at(morph, indices, lo * (1 - fy) + hi * fy)
        np.add.at(weights, indices, 1)
    morph *= strength / np.maximum(weights, 1)
    obj.shape_key_add(name="Basis")
    relief = obj.shape_key_add(name=name)
    vertices = np.empty(n * 3, dtype=np.float32)
    normals = np.empty_like(vertices)
    mesh.vertices.foreach_get("co", vertices)
    mesh.vertices.foreach_get("normal", normals)
    vertices += (normals.reshape(-1, 3) * morph[:, None]).ravel()
    relief.data.foreach_set("co", vertices)
    relief.value = 1.0
    return float(morph.min()), float(morph.max())


def runtime_wood(master, growth, tails, families, materials, lods, fields):
    all_wood = []
    gathered = [*tails, *growth.levels[2], *growth.levels[3], *growth.levels[4]]
    for level, ratio in enumerate((0.25, 0.10, 0.051)):
        print(f"Retopology of birch LOD{level}", flush=True)
        group = lods[level]
        solid = copy_mesh(master, f"Birch_FusedWood_LOD{level}", group, ratio)
        if level == 0:
            wood_relief(solid, fields, 0.016)
            bpy.context.view_layer.objects.active = solid
            bpy.ops.object.shape_key_remove(all=True, apply_mix=True)
        all_wood.append(solid)
        pieces = defaultdict(BeechMesh)
        for axis in gathered:
            if axis.order > (4, 3, 2)[level]:
                continue
            style = 0 if axis.order <= 2 else 1
            key = (style, families[axis.name] % 2 if style == 1 else 0)
            sides = (30, 14, 9, 6, 4)[axis.order]
            sweep(pieces[key], axis, families[axis.name], max(4, sides - 2 * level), level + 1)
        for (style, partition), data in pieces.items():
            label = "Axes" if style == 0 else f"Rameaux_{partition}"
            all_wood.append(data.object(f"Birch_{label}_LOD{level}", materials_in_order(materials), group))
    return all_wood
