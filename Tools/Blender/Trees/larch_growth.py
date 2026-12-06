"""Growth and meshing of the European larch review individual."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from oak_geometry import Axis, GOLDEN_ANGLE, MeshData, UP, apply, frame


BARK_TILE = (0.72, 1.12)


@dataclass
class Shoot:
    axis: Axis
    bough: int
    variant: int
    spin: float
    cone: int


@dataclass
class Crown:
    trunk: Axis
    roots: list
    boughs: list
    laterals: list
    shoots: list
    parents: dict
    close_shoot: Shoot


def radial(angle):
    return Vector((math.cos(angle), math.sin(angle), 0))


def along_trunk(trunk, z):
    index = next(i for i in range(len(trunk.points) - 1) if trunk.points[i + 1].z >= z)
    a, b = trunk.points[index:index + 2]
    t = (z - a.z) / (b.z - a.z)
    return a.lerp(b, t), (1 - t) * trunk.radii[index] + t * trunk.radii[index + 1]


def crown_axes(profile):
    rng = random.Random(profile["seed"])
    trunk = Axis.make("Trunk", 0, profile["trunk"])
    roots = [Axis.make(f"Root_{i:02}", 1, guides, root=True) for i, guides in enumerate(profile["roots"])]
    boughs, laterals, shoots = [], [], []
    parents = {root.name: trunk.name for root in roots}
    for tier, (height, span, count) in enumerate(profile["tiers"]):
        angle = tier * GOLDEN_ANGLE + rng.uniform(-0.64, 0.64)
        for j in range(count):
            azimuth = angle + j * math.tau / count + rng.uniform(-0.49, 0.49)
            direction = radial(azimuth)
            cross = UP.cross(direction)
            z = height + rng.uniform(-0.24, 0.23)
            p, trunk_r = along_trunk(trunk, z)
            length = span * rng.uniform(0.70, 1.13) * (1 + 0.095 * math.cos(azimuth + 1.12))
            drift = rng.uniform(-0.25, 0.25)
            drop = (0.22 if z < 18 else 0.11) * rng.uniform(0.20, 1.60)
            pitched_tip = rng.uniform(-0.21, 0.15) + (0.14 if z > 22 else 0)
            rise = 0.022 + 0.050 * (0.5 + 0.5 * math.cos(azimuth * 1.82 + tier))
            r = min(trunk_r * 0.55, 0.0218 * length + 0.007)
            name = f"Bough_{len(boughs):02}"
            guides = [
                (*(p + direction * (0.43 * trunk_r)), r * 1.21),
                (*(p + direction * (0.14 * length + 0.36 * trunk_r) + UP * (rise * length)), r * 0.83),
                (*(p + (0.43 * direction - 0.16 * drift * cross - 0.36 * drop * UP) * length), r * 0.57),
                (*(p + (0.75 * direction + 0.46 * drift * cross - 0.67 * drop * UP) * length), r * 0.30),
                (*(p + (direction + drift * cross + pitched_tip * UP) * length), max(0.0014, r * 0.045)),
            ]
            bough = Axis.make(name, 1, guides, phase=rng.random())
            branch_index = len(boughs)
            boughs.append(bough)
            parents[name] = trunk.name
            # Short established growth laterals carry sprays in broken, hanging veils.
            lateral_count = min(13, max(3, round(length * 2.6 + rng.uniform(0, 3))))
            for k in range(lateral_count + 1):
                f = 0.17 + 0.80 * (k + rng.uniform(0.12, 0.84)) / (lateral_count + 1)
                q, tangent, radius = bough.at(f)
                side = 1 if k % 2 else -1
                out = (direction * rng.uniform(0.33, 0.86) + cross * side * rng.uniform(0.45, 1.06)).normalized()
                size = min(2.04, length * rng.uniform(0.28, 0.49)) * (1 - 0.62 * f**1.66) + 0.09
                fall = rng.uniform(-0.56, 0.13) * size
                lift = (0.23 if k % 5 == 0 else 0.06) * size * rng.uniform(0.4, 1.7)
                stem_radius = max(0.0023, min(radius * 0.52, 0.020 * size))
                stem_name = f"{name}_{k:02}"
                stem = Axis.make(stem_name, 2, [
                    (*q, stem_radius),
                    (*(q + out * (0.31 * size) + UP * (lift + fall * 0.09)), stem_radius * 0.75),
                    (*(q + out * (0.68 * size) + tangent * (0.07 * size) + UP * (lift + fall * 0.61)), stem_radius * 0.43),
                    (*(q + out * size + tangent * (0.13 * size) + UP * fall), max(0.0009, stem_radius * 0.11)),
                ], phase=bough.phase)
                parents[stem_name] = name
                laterals.append((stem, branch_index))
                spray_count = max(3, round(size * 15 + rng.uniform(-1, 2)))
                for s in range(spray_count):
                    # Stagger the two sides. Some sprays descend, and the terminal one extends the axis.
                    u = 0.16 + 0.84 * (s + rng.uniform(0.24, 0.82)) / spray_count
                    tip, forward, diameter = stem.at(1.0 if s == spray_count - 1 else u)
                    side_dir = forward.cross(UP).normalized()
                    side_dir *= -1 if (s + k) % 2 else 1
                    breadth = 0.20 if s == spray_count - 1 else rng.uniform(0.47, 1.12)
                    heading = (forward * rng.uniform(0.44, 0.86) + side_dir * breadth + UP * rng.uniform(-0.36, 0.25)).normalized()
                    extent = rng.uniform(0.18, 0.46) * min(1.15, 0.62 + size * 0.75)
                    sprig_radius = min(0.0028, diameter * 0.72)
                    end = tip + heading * extent + UP * rng.uniform(-0.10, 0.035) * extent
                    twig = Axis.make(f"{stem_name}_{s:02}", 3, [
                        (*tip, sprig_radius),
                        (*(tip.lerp(end, 0.56) + UP * (extent * 0.044)), 0.63 * sprig_radius),
                        (*end, min(0.00050, 0.25 * sprig_radius)),
                    ], phase=bough.phase)
                    parents[twig.name] = stem_name
                    shoots.append(Shoot(twig, branch_index, rng.randrange(4), rng.uniform(-0.68, 0.68), int(rng.random() < 0.042)))
    # A real lower-crown shoot is used in both engines for microscope-scale review.
    close = min((s for s in shoots if s.axis.lengths[-1] > 0.25),
                key=lambda s: (s.axis.points[-1] - Vector((-2.0, -2.7, 5.3))).length_squared)
    close.cone = 1
    return Crown(trunk, roots, boughs, laterals, shoots, parents, close)


def bark_coordinates(axis, distance, side, count, slope=1.0):
    reference = axis.radii[int(0.19 * (len(axis.radii) - 1))]
    tiles = max(0.10, reference * math.tau / BARK_TILE[0])
    # An integer number of repeats closes the bark seam on the main axis.
    if axis.order == 0:
        tiles = 3
    elif axis.root:
        tiles = max(1, round(tiles))
    phase = sum(map(ord, axis.name)) * 0.05637
    return (side / count * tiles + phase + 0.027 * math.sin(distance * 1.7 + phase),
            distance * slope / BARK_TILE[1] + phase * 1.38)


def collar_weight(z):
    t = min(1.0, max(0.0, (z - 2.8) / 1.45))
    return t * t * (3 - 2 * t)


class LarchMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.skin = []

    def point(self, co, bough=-2, flex=0.0, phase=0.0):
        self.vertices.append(co)
        scale = collar_weight(co.z)
        self.colors.append((scale, 0.0 if bough == -2 else 0.26 + 0.52 * flex, phase, flex))
        self.skin.append((bough, flex, scale))

    def object(self, name, materials, collection, smooth=True):
        obj = super().object(name, materials, collection, smooth)
        obj.data.color_attributes.active_color_name = "Wind"
        return obj


def sweep(data, axis, sides, spacing, material=0, branch=-2, flexibility=0, relief=None,
          start_cap=True, distance_offset=0.0, tip_fracture=0.0):
    """Radius-varying closed tube with transported frames and axially oriented UVs."""
    count = max(2, math.ceil(axis.lengths[-1] / spacing))
    start = len(data.vertices)
    previous = None
    uvs = []
    for row in range(count + 1):
        t = row / count
        p, tangent, radius = axis.at(t)
        right = frame(tangent)[0] if previous is None else (previous - tangent * previous.dot(tangent)).normalized()
        up = tangent.cross(right)
        previous = right
        d = axis.lengths[-1] * t
        weight = flexibility if axis.order != 1 or axis.root else min(1.0, max(0.0, (t - 0.035) * 1.22))
        for j in range(sides + 1):
            angle = math.tau * j / sides
            uv = bark_coordinates(axis, d + distance_offset, j, sides)
            uvs.append(uv)
            if j == sides:
                continue
            wave = 1 + 0.065 * math.sin(3 * angle - 0.66 * d) + 0.039 * math.sin(5 * angle + 0.54 * d)
            if axis.order == 0:
                wave += 0.086 * math.sin(7 * angle + 0.9 * d) * math.exp(-0.72 * abs(p.z))
            du = radius * wave
            if relief is not None:
                h, w = relief.shape
                u, v = uv
                amplitude = min(0.017 if axis.order == 0 else 0.011, radius * 0.15)
                du += (float(relief[int(v * h) % h, int(u * w) % w]) - 0.48) * amplitude
            squash = 0.81 if axis.root else 1.0
            co = p + (right * math.cos(angle) + up * (squash * math.sin(angle))) * du
            if tip_fracture:
                notch = (.57 * math.sin(2 * angle + axis.phase * 4.1) +
                         .30 * math.sin(5 * angle - .51) + .13 * math.cos(8 * angle + .76))
                co += tangent * (tip_fracture * notch * t**11)
            data.point(co, branch, weight, axis.phase)
    for row in range(count):
        a = start + row * sides
        uv_a = row * (sides + 1)
        uv_b = uv_a + sides + 1
        for j in range(sides):
            k = (j + 1) % sides
            data.face((a + j, a + k, a + sides + k, a + sides + j),
                      (uvs[uv_a + j], uvs[uv_a + j + 1], uvs[uv_b + j + 1], uvs[uv_b + j]), material)
    for row in (0, count) if start_cap else (count,):
        center, _, _ = axis.at(row / count)
        hub = len(data.vertices)
        data.point(center, branch, data.skin[start + row * sides][1], axis.phase)
        ring = start + row * sides
        uv = uvs[row * (sides + 1)]
        for j in range(sides):
            k = (j + 1) % sides
            j, k = (j, k) if row else (k, j)
            def cap_uv(side):
                angle = side * math.tau / sides
                return (uv[0] + 0.018 * math.cos(angle), uv[1] + 0.018 * math.sin(angle))
            data.face((hub, ring + j, ring + k), (uv, cap_uv(j), cap_uv(k)), material)
    return list(range(start, start + sides)), uvs[:sides]


def project_bole_uv(surface, envelope, result, cut_z, relief):
    # Attribute the fused vertices to the nearest original axially unwrapped surface.
    tree = BVHTree.FromPolygons(envelope.vertices, envelope.faces)
    offsets = [0]
    for face in envelope.faces:
        offsets.append(offsets[-1] + len(face))
    uvs = []
    for vertex in surface.data.vertices:
        source, _, index, _ = tree.find_nearest(vertex.co)
        original = envelope.faces[index]
        corner = min(range(len(original)), key=lambda j: (envelope.vertices[original[j]] - source).length_squared)
        # Unwrap from the face's own tangent directions, preserving the two sides of seams.
        prefix = offsets[index]
        base = envelope.uvs[prefix + corner]
        previous = (corner - 1) % len(original)
        following = (corner + 1) % len(original)
        p = envelope.vertices[original[corner]]
        e1 = envelope.vertices[original[previous]] - p
        e2 = envelope.vertices[original[following]] - p
        delta = source - p
        dot11, dot12, dot22 = e1.dot(e1), e1.dot(e2), e2.dot(e2)
        determinant = dot11 * dot22 - dot12 * dot12
        a = (delta.dot(e1) * dot22 - delta.dot(e2) * dot12) / max(1e-14, determinant)
        b = (delta.dot(e2) * dot11 - delta.dot(e1) * dot12) / max(1e-14, determinant)
        uv1, uv2 = envelope.uvs[prefix + previous], envelope.uvs[prefix + following]
        u = base[0] + a * (uv1[0] - base[0]) + b * (uv2[0] - base[0])
        v = base[1] + a * (uv1[1] - base[1]) + b * (uv2[1] - base[1])
        uvs.append((u, v))
        co = vertex.co.copy()
        if relief is not None:
            h, w = relief.shape
            hgt = float(relief[int(v * h) % h, int(u * w) % w])
            fade = min(1.0, max(0.0, (cut_z - co.z) * 6))
            co += vertex.normal * (hgt - 0.48) * 0.014 * fade
        result.point(co)
    for poly in surface.data.polygons:
        face = tuple(poly.vertices)
        local_uv = [uvs[i] for i in face]
        # Keep within one wrap at the long seam. Material switch at junctions remains local.
        origin = local_uv[0][0]
        local_uv = tuple((u - round(u - origin), v) for u, v in local_uv)
        result.face(face, local_uv)
    return uvs


def fused_bole(crown, collection, material, voxel, relief, sides, spacing, *,
               cut_index=5, collars=(), bole_sides=36, transfer_uv=True):
    """Fuse roots and optional branch collars, then stitch the swept leader."""
    if relief is not None and not transfer_uv:
        raise ValueError("Mapped relief requires transferred UVs")
    lower = Axis.make("Trunk", 0, crown.trunk.guides[:cut_index + 2])
    cut_z = crown.trunk.guides[cut_index][2]
    envelope = LarchMesh()
    axes = [lower, *crown.roots, *collars]
    for axis in axes:
        sweep(envelope, axis, bole_sides if axis is lower else 24, 0.067)
    surface = envelope.object("CollarFusion", [material], collection)
    bpy.context.view_layer.objects.active = surface
    surface.data.remesh_voxel_size = voxel
    surface.data.use_remesh_fix_poles = True
    bpy.ops.object.voxel_remesh()
    smooth = surface.modifiers.new("Relax local root junctions", "SMOOTH")
    smooth.factor = 0.66
    smooth.iterations = 5
    apply(surface, smooth)
    # Use the actual cut boundary. Nearby interior vertices must not enter the zipper.
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(surface.data)
    plane = Vector((0, 0, cut_z))
    bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], dist=1e-6,
                          plane_co=plane, plane_no=UP, clear_outer=True)
    bm.verts.index_update()
    boundary = {v.index for e in bm.edges if e.is_boundary and all(abs(v.co.z - cut_z) < 1e-5 for v in e.verts)
                for v in e.verts}
    bm.to_mesh(surface.data)
    bm.free()
    center = Vector(crown.trunk.guides[cut_index][:3])
    result = LarchMesh()
    if transfer_uv:
        uvs = project_bole_uv(surface, envelope, result, cut_z, relief)
    else:
        for vertex in surface.data.vertices:
            result.point(vertex.co.copy())
        for polygon in surface.data.polygons:
            result.face(tuple(polygon.vertices), ())

    before, _ = along_trunk(crown.trunk, cut_z - 0.035)
    after, _ = along_trunk(crown.trunk, cut_z + 0.035)
    right, up = frame((after - before).normalized())
    def angle(co):
        delta = co - center
        return math.atan2(delta.dot(up), delta.dot(right)) % math.tau
    rim = sorted(boundary, key=lambda i: angle(surface.data.vertices[i].co))
    if len(rim) < 12:
        raise ValueError("Incomplete collar fusion rim")
    target_z = cut_z + 0.098
    p, r = along_trunk(crown.trunk, target_z)
    upper = Axis.make("Trunk", 0, [(*p, r), *crown.trunk.guides[cut_index + 1:]])
    offset = min(range(len(lower.points)), key=lambda i: abs(lower.points[i].z - cut_z))
    upper_rim, upper_uv = sweep(result, upper, sides, spacing, relief=relief, start_cap=False,
                               distance_offset=lower.lengths[offset] + 0.098)
    # Zip the rims in angular order. Lower and upper share mesh normals along the resulting strip.
    def ordered(indices, texcoords):
        entries = sorted((angle(result.vertices[i]), i, uv) for i, uv in zip(indices, texcoords))
        first = entries[0]
        return [*entries, (first[0] + math.tau, first[1], first[2])]
    lower_entries = ordered(rim, (uvs[i] for i in rim) if transfer_uv else [(0.0, 0.0)] * len(rim))
    upper_entries = ordered(upper_rim, upper_uv)
    a, b = 0, 0
    while a < len(rim) or b < len(upper_rim):
        low, high = lower_entries[a], upper_entries[b]
        if b == len(upper_rim) or (a < len(rim) and lower_entries[a + 1][0] < upper_entries[b + 1][0]):
            a += 1
            entries = (low, lower_entries[a], high)
        else:
            b += 1
            entries = (low, upper_entries[b], high)
        origin = entries[0][2][0]
        result.face(tuple(item[1] for item in entries),
                    tuple((uv[0] - round(uv[0] - origin), uv[1]) for _, _, uv in entries))
    bpy.data.objects.remove(surface, do_unlink=True)
    if not transfer_uv:
        result.uvs.clear()
    return result


def make_rig(crown, collection):
    armature = bpy.data.armatures.new("Larch wind joints")
    rig = bpy.data.objects.new("LarchRig", armature)
    collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    bones = armature.edit_bones

    def add(name, head, tail, parent=None):
        bone = bones.new(name)
        bone.head = head
        bone.tail = tail
        bone.parent = parent
        return bone

    base = add("RootJoint", (0, 0, 0), (0, 0, 0.8))
    head, _ = along_trunk(crown.trunk, 3.65)
    canopy = add("CrownJoint", head, head + UP, base)
    for i, bough in enumerate(crown.boughs):
        pivot, tangent, _ = bough.at(0.025)
        tip, end, _ = bough.at(0.56)
        main = add(f"BoughJoint_{i:02}", pivot, pivot + tangent * 0.42, canopy)
        add(f"SprayJoint_{i:02}", tip, tip + end * 0.24, main)
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.show_in_front = True
    # Avoid drawing the rig in the main viewport while keeping it available in the Outliner.
    rig.hide_set(True)
    return rig


def bind(obj, rig, skin):
    groups = {}
    for index, (branch, flex, scale) in enumerate(skin):
        if branch == -2:
            weights = (("RootJoint", 1 - scale), ("CrownJoint", scale))
        else:
            root = min(1.0, flex * 5.0)
            tip = min(1.0, max(0.0, (flex - 0.42) / 0.58))
            weights = (("CrownJoint", 1 - root), (f"BoughJoint_{branch:02}", root - tip),
                       (f"SprayJoint_{branch:02}", tip))
        for name, weight in weights:
            if weight <= 0.0001:
                continue
            if name not in groups:
                groups[name] = obj.vertex_groups.new(name=name)
            groups[name].add([index], weight, "REPLACE")
    modifier = obj.modifiers.new("Hierarchical wind", "ARMATURE")
    modifier.object = rig
    obj.parent = rig
