"""Wood meshes and their common bind pose. Tubes follow the species guides in metres."""

from bisect import bisect_right
import math

import bpy
import numpy as np
from mathutils import Vector

from beech_growth import project_axial
from oak_geometry import MeshData, UP, apply, frame


def smoothstep(low, high, value):
    t = max(0.0, min(1.0, (value - low) / (high - low)))
    return t * t * (3.0 - 2.0 * t)


class AlderMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.families = []

    def vertex(self, point, axis, family, flutter=0.0):
        self.vertices.append(point)
        self.families.append(family)
        if axis.root:
            self.colors.append((0.0, 0.0, 0.0, 0.0))
        else:
            flex = smoothstep(1.2, 17.9, point.z)
            self.colors.append((flex, min(1.0, axis.order / 5), axis.phase, flutter))


def section(axis, distance):
    row = max(0, min(len(axis.points) - 2, bisect_right(axis.lengths, distance) - 1))
    fraction = (distance - axis.lengths[row]) / (axis.lengths[row + 1] - axis.lengths[row])
    return (axis.points[row].lerp(axis.points[row + 1], fraction),
            axis.radii[row] + (axis.radii[row + 1] - axis.radii[row]) * fraction)


def tube(data, axis, family, sides, spacing, tile, start=0.0, stop=None):
    end = axis.lengths[-1] if stop is None else stop
    segments = max(2, math.ceil((end - start) / spacing))
    segments = min(1250, segments)
    offset = len(data.vertices)
    turns = max(1, round(math.tau * axis.radii[0] / tile))
    uv_offset = axis.phase * 0.79
    prior = None
    distances = [start + (end - start) * i / segments for i in range(segments + 1)]
    caps = []
    for row, distance in enumerate(distances):
        p, r = section(axis, distance)
        if start > 0:
            r *= 0.82 + 0.18 * smoothstep(start, start + 0.29, distance)
        before, _ = section(axis, max(0, distance - spacing * 0.30))
        after, _ = section(axis, min(axis.lengths[-1], distance + spacing * 0.30))
        tangent = (after - before).normalized()
        right = frame(tangent)[0] if prior is None else (prior - tangent * prior.dot(tangent)).normalized()
        up = tangent.cross(right)
        prior = right
        if row in (0, segments):
            caps.append(p)
        for j in range(sides):
            angle = math.tau * j / sides + 0.065 * math.sin(distance * 0.9 + axis.phase * 5)
            growth = 0.045 * math.sin(3 * angle + axis.phase * 4 + distance * 0.54)
            growth += 0.028 * math.sin(5 * angle - axis.phase * 3 - distance * 0.43)
            if axis.order == 0:
                growth += 0.081 * math.cos(7 * angle + p.z * 1.2) * math.exp(-max(p.z, 0.0) * 1.5)
                for height, direction, width in ((1.88, -2.08, 0.22), (3.43, 0.22, 0.16), (5.42, 2.45, 0.16)):
                    azimuth = math.atan2(math.sin(angle - direction), math.cos(angle - direction)) / width
                    radius = azimuth**2 + ((p.z - height - 0.047 * azimuth) / (0.64 * width))**2
                    growth += 0.10 * math.exp(-0.65 * radius) - 0.048 * math.exp(-((radius - 1.0) / 0.33)**2)
            if axis.root:
                growth += 0.041 * math.cos(4 * angle + 0.8 * distance)
            flatten = 0.72 + 0.10 * math.sin(distance * 1.8 + axis.phase) if axis.root else 1.0
            radial = right * math.cos(angle) + up * math.sin(angle) * flatten
            data.vertex(p + radial * r * (1.0 + growth), axis, family)

    for row, (a, b) in enumerate(zip(distances, distances[1:])):
        low, high = a / tile + uv_offset, b / tile + uv_offset
        ring = offset + row * sides
        for j in range(sides):
            k = (j + 1) % sides
            u0 = uv_offset + j * turns / sides
            u1 = uv_offset + (j + 1) * turns / sides
            data.face((ring + j, ring + k, ring + sides + k, ring + sides + j),
                      ((u0, low), (u1, low), (u1, high), (u0, high)))
    for i, point in enumerate(caps):
        center = len(data.vertices)
        data.vertex(point, axis, family)
        ring = offset + segments * sides * i
        for j in range(sides):
            k = (j + 1) % sides
            a, b = (j, k) if i else (k, j)
            uv_a, uv_b = [(0.5 + 0.45 * math.cos(math.tau * k / sides), 0.5 + 0.45 * math.sin(math.tau * k / sides)) for k in (a, b)]
            data.face((center, ring + a, ring + b), ((0.5, 0.5), uv_a, uv_b))


def structural_limits(guides):
    limits = {}
    for name, record in guides.items():
        axis = record.axis
        if not (axis.root or axis.order <= 1 and axis.radii[0] >= 0.043):
            continue
        radius = 0.025 if axis.root else 0.038
        last = max((d for d, r in zip(axis.lengths, axis.radii) if r >= radius), default=0.0)
        if last > 0.12:
            limits[name] = last
    return limits


def fused_wood(guides, limits, families, material, collection, tile):
    wood = AlderMesh()
    for name, stop in limits.items():
        axis = guides[name].axis
        sides = 56 if axis.order == 0 else 26
        tube(wood, axis, families[name], sides, 0.034, tile, stop=stop)
    raw = wood.object("Bark UV projection source", [material], collection)
    solid = raw.copy()
    solid.data = raw.data.copy()
    solid.name = "BlackAlder_FusedWood"
    collection.objects.link(solid)
    modifier = solid.modifiers.new("Fused collet and main forks", "REMESH")
    modifier.mode = "VOXEL"
    modifier.voxel_size = 0.0205
    modifier.use_smooth_shade = True
    apply(solid, modifier)
    modifier = solid.modifiers.new("Ease the fused collars", "SMOOTH")
    modifier.factor, modifier.iterations = 0.61, 3
    apply(solid, modifier)
    project_axial(raw.data, solid.data, wood.families)
    mesh = raw.data
    bpy.data.objects.remove(raw, do_unlink=True)
    bpy.data.meshes.remove(mesh)
    return solid


def displace(obj, height, strength):
    modifier = obj.modifiers.new("Bark plates and fissure relief", "DISPLACE")
    modifier.texture = height
    modifier.texture_coords = "UV"
    modifier.uv_layer = "SurfaceUV"
    modifier.strength = strength
    modifier.mid_level = 0.56
    return modifier


def build_rig(guides, collection):
    armature = bpy.data.armatures.new("BlackAlderWindRig")
    rig = bpy.data.objects.new("BlackAlderWindRig", armature)
    collection.objects.link(rig)
    rig.show_in_front = True
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bones = {}

    def bone(name, point, tangent, parent, blend):
        joint = armature.edit_bones.new(name)
        joint.head = point
        joint.tail = point + tangent * 0.32
        if parent:
            joint.parent = armature.edit_bones[parent]
        bones[name] = (point.copy(), parent, blend)

    bone("Fixed", Vector((0, 0, 0)), UP, None, 1)
    bone("W0_Stem", Vector((0, 0, 1.35)), UP, "Fixed", 1.8)
    bone("W0_Crown", Vector((-0.27, 0.15, 7.72)), UP, "W0_Stem", 2.25)
    names = list(guides)
    families = {}
    bones_by_axis = []
    for i, name in enumerate(names):
        record = guides[name]
        axis = record.axis
        if axis.root:
            joint = "Fixed"
        elif axis.order == 0:
            joint = "W0_Crown"
        elif axis.order == 1:
            p, direction, _ = axis.at(0.0)
            joint = f"W1_{name}"
            parent = "W0_Stem" if p.z < 9.20 else "W0_Crown"
            bone(joint, p, direction, parent, 0.71 if p.z < 9.2 else 0.59)
        else:
            parent_index = families[record.parent]
            joint = bones_by_axis[parent_index]
            if joint == "W0_Crown" and axis.points[0].z < 9.2:
                joint = "W0_Stem"
            slot = int(name.rsplit(".", 1)[-1])
            flex_lateral = axis.order == 2 and slot % 3 == 1 and axis.lengths[-1] > 0.8
            flex_shoot = axis.order == 4 and axis.points[0].z < 6.6 and i % 7 == 2
            if flex_lateral or flex_shoot:
                p, direction, _ = axis.at(0.0)
                own = f"W{2 if flex_lateral else 3}_{name.replace('.', '_')}"
                bone(own, p, direction, joint, 0.30 if flex_lateral else 0.105)
                joint = own
        families[name] = i
        bones_by_axis.append(joint)
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    return rig, families, bones_by_axis, bones


def bind(obj, rig, families, bone_names, bones):
    if len(families) != len(obj.data.vertices):
        raise ValueError(f"Missing wind bindings on {obj.name}")
    labels = list(bones)
    joint_index = {name: index for index, name in enumerate(labels)}
    assignments = np.asarray([joint_index[name] for name in bone_names], dtype=np.int32)[np.asarray(families, dtype=np.int32)]
    positions = np.empty(len(families) * 3, dtype=np.float32)
    obj.data.vertices.foreach_get("co", positions)
    positions = positions.reshape(-1, 3)
    created = {}
    for index in np.unique(assignments):
        name = labels[index]
        vertices = np.flatnonzero(assignments == index)
        points = positions[vertices]
        remaining = np.full(len(vertices), 16, dtype=np.int8)
        while name and np.any(remaining > 0):
            pivot, parent, blend = bones[name]
            if parent:
                distance = points[:, 2] - pivot.z if name.startswith("W0_") else np.linalg.norm(points - tuple(pivot), axis=1) - 0.10 * blend
                ratio = np.clip(distance / blend, 0, 1)
                share = np.rint(remaining * ratio**2 * (3 - 2 * ratio)).astype(np.int8)
            else:
                share = remaining.copy()
            for value in np.unique(share):
                if value == 0:
                    continue
                if name not in created:
                    created[name] = obj.vertex_groups.new(name=name)
                created[name].add(vertices[share == value].tolist(), float(value) / 16, "REPLACE")
            remaining -= share
            name = parent
    modifier = obj.modifiers.new("Shared wind skeleton", "ARMATURE")
    modifier.object = rig


def bind_fused(obj, rig, bone_names, bones):
    layer = obj.data.attributes["BranchIndex"]
    families = np.empty(len(obj.data.vertices), dtype=np.int32)
    layer.data.foreach_get("value", families)
    bind(obj, rig, families, bone_names, bones)
