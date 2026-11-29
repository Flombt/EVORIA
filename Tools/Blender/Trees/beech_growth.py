"""Fagus-specific architecture, bark shell and deformation rig."""

import math
import random

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform

from oak_geometry import Axis, MeshData, UP, apply, copy_mesh, frame


def root_station(profile, name):
    style = profile["root_stations"].get(name, {})
    axes = []
    for key, guides in profile["roots"].items():
        points = []
        for x, y, z, radius in guides:
            distance = math.hypot(x, y)
            away = min(1.0, max(0.0, (distance - 0.65) / 1.6))
            x *= 1 + (style.get("lateral_scale", 1) - 1) * away
            y *= 1 + (style.get("lateral_scale", 1) - 1) * away
            z = z * (1 + (style.get("vertical_scale", 1) - 1) * away)
            z += away * (style.get("offset_m", 0) + x * style.get("slope_x", 0) + y * style.get("slope_y", 0))
            if key == "Rill" and "rock_center_m" in style:
                cx, cy = style["rock_center_m"]
                bend = math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * style["rock_radius_m"] ** 2))
                y -= 0.72 * away * bend
                x += 0.14 * away * bend
            points.append((x, y, z, radius))
        axes.append(Axis.make("Root_" + key, 1, points, (0, 0, 0), root=True))
    return axes


def grow(profile, station):
    rng = random.Random(profile["seed"])
    leader = Axis.make("Leader", 0, profile["trunk"], (0, 0, 0))
    scaffolds = [leader]
    for index, (name, points) in enumerate(profile["limbs"].items(), start=1):
        scaffolds.append(Axis.make(name, 1, points, phase=(index * 0.61803) % 1))
    roots = root_station(profile, station)
    heights = (2, 3, 4, 5)
    layers = {index: [] for index in heights}
    parents = scaffolds
    for order in heights:
        for parent in parents:
            if parent.radii[0] < (0.012, 0.004, 0.0014, 0.0005)[order - 2]:
                continue
            limits = ((8, 13), (4, 7), (4, 6), (4, 6))[order - 2]
            count = rng.randint(*limits)
            side_seed = rng.choice((-1, 1))
            start = 0.56 if parent.order == 0 else (0.13, 0.21, 0.24, 0.24)[order - 2]
            for index in range(count):
                fraction = start + (1 - start) * ((index + rng.uniform(0.15, 0.89)) / count) ** 0.91
                origin, tangent, radius = parent.at(fraction)
                horizontal = Vector((tangent.x, tangent.y, 0))
                if horizontal.length < 0.08:
                    angle = index * 2.39996 + parent.phase * math.tau
                    horizontal = Vector((math.cos(angle), math.sin(angle), 0))
                horizontal.normalize()
                local_side = horizontal.cross(UP) * side_seed * (-1 if index % 2 else 1)
                if parent.order == 0:
                    angle = index * 2.39996 + 0.29
                    horizontal = Vector((math.cos(angle), math.sin(angle), 0))
                    local_side = horizontal.cross(UP)
                spread = rng.uniform(0.58, 1.12) if order < 4 else rng.uniform(0.42, 0.91)
                climb = 0.58 * tangent.z + rng.uniform(-0.22, 0.64)
                if origin.z < 10.25:
                    climb = rng.uniform(-0.49, 0.36)
                if parent.order == 0:
                    climb = rng.uniform(0.45, 1.0)
                direction = (horizontal * rng.uniform(0.45, 0.86) + spread * local_side + UP * climb).normalized()
                length = rng.uniform(*((1.9, 4.16), (0.94, 2.08), (0.53, 1.12), (0.25, 0.52))[order - 2])
                length *= 1.08 - 0.32 * fraction
                if order == 2 and parent.order == 1 and index in (1, 3) and origin.z > 9:
                    length *= rng.uniform(1.30, 1.65)
                    direction = (direction + UP * rng.uniform(0.24, 0.72)).normalized()
                tip = origin + direction * length
                cap = profile["target_height_m"] - 0.25 - 0.018 * ((tip.x - 1.0) ** 2 + (tip.y - 0.8) ** 2)
                if tip.z > cap:
                    tip.z = cap + (tip.z - cap) * 0.08
                crown_limit = 10.7 + 1.12 * math.sin(origin.z * 0.27)
                radial = Vector((tip.x - 0.8, tip.y - 0.45, 0))
                if radial.length > crown_limit:
                    inward = radial.normalized() * (radial.length - crown_limit) * 0.54
                    tip -= inward
                size = radius * rng.uniform(0.27, 0.48)
                curve = local_side * length * rng.uniform(-0.19, 0.18)
                add_rise = UP * length * rng.uniform(-0.16, 0.08) * (1 if order < 4 else 0.38)
                root = origin - tangent * (0.12 * radius)
                guides = [(*root, size), (*(origin.lerp(tip, 0.28) + curve + add_rise), size * 0.71),
                          (*(origin.lerp(tip, 0.66) - curve * 0.32 + add_rise * 0.74), size * 0.39),
                          (*tip, max(0.00051, size * 0.071))]
                code = f"{parent.name}.{index:02d}"
                phase = (parent.phase * 0.88 + rng.random() * 0.12) % 1
                layers[order].append(Axis.make(code, order, guides, parent.base, phase))
        parents = layers[order]
    return scaffolds, roots, layers


def branch_number(axis, indices):
    return -1 if axis.root else indices[axis.name.split(".", 1)[0]]


def weight_color(point, order, phase, flutter=0.0):
    rise = max(0, min(1, (point.z - 2.1) / 27))
    return (rise**1.4, min(1, order * 0.19), phase, flutter)


class BeechMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.families = []

    def point(self, vertex, family, order, phase, flutter=0.0):
        self.vertices.append(vertex)
        self.families.append(family)
        self.colors.append(weight_color(vertex, order, phase, flutter) if family >= 0 else (0, 0, 0, 0))

    def object(self, name, materials, collection, smooth=True):
        obj = super().object(name, materials, collection, smooth)
        if self.families:
            attach_families(obj.data, np.asarray(self.families, dtype=np.int32))
        return obj


def attach_families(mesh, families):
    layer = mesh.attributes.get("BranchIndex") or mesh.attributes.new("BranchIndex", "INT", "POINT")
    layer.data.foreach_set("value", families)


def sweep(data, axis, sides, family, style=0, step=1):
    """Sweep the thin, lightly fluted bark of a beech axis."""
    selected = list(range(0, len(axis.points) - 1, step)) + [len(axis.points) - 1]
    start = len(data.vertices)
    turns = max(1, round(math.tau * axis.radii[int(len(axis.radii) * 0.30)] / 1.28))
    texture_offset = axis.phase * 0.74
    before = None
    tau = math.tau
    for row in selected:
        p = axis.points[row]
        tangent = (axis.points[min(row + 1, len(axis.points) - 1)] - axis.points[max(0, row - 1)]).normalized()
        right = frame(tangent)[0] if before is None else (before - tangent * before.dot(tangent)).normalized()
        up = tangent.cross(right)
        before = right
        distance = axis.lengths[row]
        for col in range(sides):
            angle = tau * col / sides + 0.095 * math.sin(0.35 * distance + axis.phase * 5 + 0.63)
            waves = 0.032 * math.sin(3 * angle + distance * 0.48) + 0.023 * math.sin(5 * angle - distance * 0.73)
            if axis.order == 0:
                waves += 0.069 * math.cos(5 * angle + distance * 0.91) * math.exp(-max(0, p.z) * 0.86)
                # Local swelling and a shallow seam left by a closed branch scar.
                for z, direction, wide in ((1.58, 2.81, 0.170), (3.86, 1.18, 0.157), (6.05, -0.72, 0.123)):
                    azimuth = math.atan2(math.sin(angle - direction), math.cos(angle - direction))
                    elevation = p.z - z - 0.16 * azimuth / wide
                    radial = (azimuth / wide)**2 + (elevation / (wide * 0.92))**2
                    waves += 0.071 * math.exp(-0.47 * radial) - 0.026 * math.exp(-((radial - 0.60) / 0.28)**2)
            if axis.root:
                waves += 0.050 * math.cos(4 * angle + 0.9 * distance)
            sill = 0.76 + 0.11 * math.sin(distance * 1.22) if axis.root else 1.0
            normal = right * math.cos(angle) + up * (sill * math.sin(angle))
            point = p + normal * axis.radii[row] * (1.0 + waves)
            data.point(point, family, axis.order, axis.phase)

    for index, (lo, hi) in enumerate(zip(selected, selected[1:])):
        lower, upper = axis.lengths[lo] / 1.28, axis.lengths[hi] / 1.28
        for col in range(sides):
            a = start + sides * index
            next_col = (col + 1) % sides
            u0, u1 = texture_offset + col * turns / sides, texture_offset + (col + 1) * turns / sides
            data.face((a + col, a + next_col, a + sides + next_col, a + sides + col),
                      ((u0, lower), (u1, lower), (u1, upper), (u0, upper)), style)

    for end in (False, True):
        point = axis.points[-1 if end else 0]
        center = len(data.vertices)
        data.point(point, family, axis.order, axis.phase)
        offset = start + sides * (len(selected) - 1) if end else start
        for col in range(sides):
            next_col = (col + 1) % sides
            angles = (col, next_col) if end else (next_col, col)
            tex = [(0.5 + 0.48 * math.cos(tau * k / sides), 0.5 + 0.48 * math.sin(tau * k / sides)) for k in angles]
            data.face((center, offset + angles[0], offset + angles[1]), ((0.5, 0.5), *tex), style)


def fuse(axes, indices, collection, material, voxel=0.046):
    builder = BeechMesh()
    for axis in axes:
        sides = 84 if axis.order == 0 else 38 if axis.order == 1 else 14
        sweep(builder, axis, sides, branch_number(axis, indices))
    raw = builder.object("SourceStemProjection", [material], collection)
    merged = copy_mesh(raw, "BeechWoodMaster", collection, 1)
    remesh = merged.modifiers.new("Join floor roots and primary forks", "REMESH")
    remesh.mode = "VOXEL"
    remesh.voxel_size = voxel
    remesh.use_smooth_shade = True
    apply(merged, remesh)
    smooth = merged.modifiers.new("Ease the collet and junctions", "SMOOTH")
    smooth.factor = 0.83
    smooth.iterations = 4
    apply(merged, smooth)
    project_axial(raw.data, merged.data, builder.families)
    data = raw.data
    bpy.data.objects.remove(raw, do_unlink=True)
    bpy.data.meshes.remove(data)
    return merged


def project_axial(source, output, family):
    source.calc_loop_triangles()
    source_points = [v.co.copy() for v in source.vertices]
    triangles = [tuple(face.vertices) for face in source.loop_triangles]
    coords = source.uv_layers["SurfaceUV"].data
    texture = [tuple(Vector((*coords[i].uv, 0)) for i in face.loops) for face in source.loop_triangles]
    tree = BVHTree.FromPolygons(source_points, triangles, all_triangles=True)
    uv = np.empty((len(output.vertices), 2), dtype=np.float32)
    branches = np.empty(len(uv), dtype=np.int32)
    source_colors = source.color_attributes["Wind"].data
    colors = np.empty((len(uv), 4), dtype=np.float32)
    for vertex in output.vertices:
        nearest, _, index, _ = tree.find_nearest(vertex.co)
        a, b, c = triangles[index]
        uv[vertex.index] = barycentric_transform(nearest, source_points[a], source_points[b], source_points[c], *texture[index]).xy
        selected = min((a, b, c), key=lambda j: (source_points[j] - nearest).length_squared)
        branches[vertex.index] = family[selected]
        colors[vertex.index] = source_colors[selected].color
    edges = np.empty(len(output.edges) * 2, dtype=np.int32)
    output.edges.foreach_get("vertices", edges)
    a, b = edges.reshape(-1, 2).T
    # Periodic coordinates interpolate along the shorter path across the original seam.
    for _ in range(3):
        delta = uv[b] - uv[a]
        delta -= np.rint(delta)
        weights = np.clip((np.linalg.norm(delta, axis=1) - 0.045) * 5, 0.10, 0.80)
        totals = np.zeros(len(uv), dtype=np.float32)
        movement = np.zeros_like(uv)
        np.add.at(movement, a, delta * weights[:, None])
        np.add.at(movement, b, -delta * weights[:, None])
        np.add.at(totals, a, weights)
        np.add.at(totals, b, weights)
        uv += 0.33 * movement / np.maximum(0.2, totals[:, None])
    uv_data = np.empty((len(output.loops), 2), dtype=np.float32)
    for poly in output.polygons:
        indices = np.asarray(poly.vertices)
        origin = uv[indices[0]]
        change = uv[indices] - origin
        uv_data[poly.loop_start:poly.loop_start + poly.loop_total] = origin + change - np.rint(change)
    for layout in list(output.uv_layers):
        output.uv_layers.remove(layout)
    layout = output.uv_layers.new(name="SurfaceUV")
    layout.uv.foreach_set("vector", uv_data.ravel())
    layout.active_render = True
    wind = output.color_attributes.get("Wind") or output.color_attributes.new(name="Wind", type="FLOAT_COLOR", domain="POINT")
    wind.data.foreach_set("color", colors.ravel())
    attach_families(output, branches)
    output.update()


def build_rig(scaffolds, collection):
    armature = bpy.data.armatures.new("BeechWindStructure")
    rig = bpy.data.objects.new("BeechWindStructure", armature)
    rig.show_in_front = True
    rig.display_type = "WIRE"
    collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")

    def add(name, head, tail, parent=None):
        edit = armature.edit_bones.new(name)
        edit.head, edit.tail = head, tail
        edit.parent = parent
        return edit

    stem = scaffolds[0]
    stable = add("Wind_Anchored", Vector((0, 0, 0)), Vector((0, 0, 3.5)))
    start, _, _ = stem.at(0.252)
    rising = add("Wind_Stem", start, start + UP * 3.7, stable)
    pivots = {0: ("Wind_Stem", start, "Wind_Anchored", None, None, None)}
    for group, branch in enumerate(scaffolds[1:], start=1):
        head, tail = branch.points[0], branch.points[min(len(branch.points) - 1, 13)]
        parent = rising if head.z >= start.z else stable
        bone = add("Wind_Bough_" + branch.name, head, tail, parent)
        split, forward, _ = branch.at(0.65)
        spray = add("Wind_Spray_" + branch.name, split, split + forward * 0.75, bone)
        flutter = add("Wind_Leaf_" + branch.name, split, split + forward * 0.32, spray)
        pivots[group] = (bone.name, head, parent.name, spray.name, split, flutter.name)
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    return rig, pivots


def bind(obj, rig, pivots):
    mesh = obj.data
    count = len(mesh.vertices)
    family = np.empty(count, dtype=np.int32)
    mesh.attributes["BranchIndex"].data.foreach_get("value", family)
    positions = np.empty(count * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", positions)
    positions = positions.reshape(-1, 3)
    rgba = np.empty(count * 4, dtype=np.float32)
    mesh.color_attributes["Wind"].data.foreach_get("color", rgba)
    rgba = rgba.reshape(-1, 4)
    groups = {}

    def write(name, indices, weights):
        if not len(indices):
            return
        g = groups.get(name)
        if g is None:
            g = groups[name] = obj.vertex_groups.new(name=name)
        quantized = np.rint(weights * 24).astype(np.int32)
        for weight in np.unique(quantized):
            if weight:
                g.add(indices[quantized == weight].tolist(), weight / 24, "REPLACE")

    write("Wind_Anchored", np.flatnonzero(family < 0), np.ones(np.count_nonzero(family < 0)))
    for group, (name, origin, parent, fine, fine_origin, flutter) in pivots.items():
        selected = np.flatnonzero(family == group)
        coords = positions[selected]
        if group == 0:
            blend = np.clip((coords[:, 2] - origin.z) / 2.2, 0, 1)
        else:
            distance = np.linalg.norm(coords - np.asarray(origin), axis=1)
            blend = np.clip((distance - 0.24) / 1.68, 0, 1)
        blend = blend * blend * (3 - 2 * blend)
        if fine is None:
            finer = np.zeros_like(blend)
        else:
            spread = np.linalg.norm(np.asarray(fine_origin - origin))
            distance = np.linalg.norm(coords - np.asarray(origin), axis=1)
            finer = np.clip((distance - spread + 0.21) / 1.44, 0, 1) * np.clip((rgba[selected, 1] - 0.37) / 0.28, 0, 1) * blend
            leaf = finer * np.clip((rgba[selected, 3] - 0.15) * 0.62, 0, 0.43)
            write(fine, selected, finer - leaf)
            write(flutter, selected, leaf)
        write(parent, selected, 1 - blend)
        write(name, selected, blend - finer)

    loop_ids = np.empty(len(mesh.loops), dtype=np.int32)
    mesh.loops.foreach_get("vertex_index", loop_ids)
    normalized = np.clip(positions[:, 2] / 20, 0, 1)
    znormal = np.empty(count * 3, dtype=np.float32)
    mesh.vertices.foreach_get("normal", znormal)
    sky = np.clip(znormal.reshape(-1, 3)[:, 2], 0, 1)
    retention = np.clip(0.67 - 0.37 * normalized + 0.16 * sky, 0, 1)
    env = mesh.uv_layers.new(name="Environment")
    env.uv.foreach_set("vector", np.column_stack((retention, sky * (0.54 + normalized * 0.46)))[loop_ids].astype(np.float32).ravel())
    mesh.uv_layers.active = mesh.uv_layers["SurfaceUV"]
    obj.parent = rig
    mod = obj.modifiers.new("Shared support-axis deformation", "ARMATURE")
    mod.object = rig
    mod.use_vertex_groups = True
