"""Common willow bind poses, inherited branch motion and environmental UVs."""

import bpy
import numpy as np
from mathutils import Vector

from oak_geometry import UP


def make_rig(scaffolds, collection):
    armature = bpy.data.armatures.new("WillowWindStructure")
    rig = bpy.data.objects.new(armature.name, armature)
    rig.show_in_front = True
    collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")

    def add(name, head, tail, parent=None):
        bone = armature.edit_bones.new(name)
        bone.head, bone.tail = head, tail
        bone.parent = parent
        return bone

    anchored = add("Wind_Anchored", Vector((0, 0, 0)), Vector((0, 0, 2.8)))
    joints, surfaces = {"TrunkBase": anchored}, []
    for index, branch in enumerate(scaffolds):
        if index == 0:
            start, tangent, _ = branch.at(0.144)
            parent = anchored
            mid, outward, _ = branch.at(0.61)
            bone = add("Wind_Stem", start, start + tangent * 2.5, parent)
        else:
            start, tangent, _ = branch.at(0.0)
            parent = joints[branch.parent] if start.z > 3.05 else anchored
            mid, outward, _ = branch.at(0.52)
            bone = add("Wind_Bough_" + branch.name, start, start + tangent * 1.1, parent)
        joints[branch.name] = bone
        spray = add("Wind_Spray_" + branch.name, mid, mid + outward * 0.72, bone)
        tip, terminal, _ = branch.at(0.82)
        flutter = add("Wind_Leaf_" + branch.name, tip, tip + terminal * 0.30, spray)
        surfaces.append((parent.name, bone.name, spray.name, flutter.name, start, mid, outward))
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    return rig, surfaces


def smoothstep(value):
    value = np.clip(value, 0.0, 1.0)
    return value * value * (3.0 - 2.0 * value)


def choose_axis(positions, scaffolds):
    minimum = np.full(len(positions), np.inf, dtype=np.float32)
    families = np.zeros(len(positions), dtype=np.int32)
    for family, item in enumerate(scaffolds):
        points = [np.asarray(item.at(i / 9)[0], dtype=np.float32) for i in range(10)]
        for a, b in zip(points, points[1:]):
            direction = b - a
            offset = positions - a
            t = np.clip(np.einsum("ij,j->i", offset, direction) / direction.dot(direction), 0.0, 1.0)
            offset -= t[:, None] * direction
            dist = np.einsum("ij,ij->i", offset, offset)
            closer = dist < minimum
            minimum[closer] = dist[closer]
            families[closer] = family
    return families


def bind(obj, rig, scaffolds, bones):
    mesh = obj.data
    count = len(mesh.vertices)
    positions = np.empty(count * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", positions)
    positions = positions.reshape(-1, 3)
    families = choose_axis(positions, scaffolds)
    colors = np.zeros(count * 4, dtype=np.float32)
    attribute = mesh.color_attributes.get("Wind")
    if attribute:
        attribute.data.foreach_get("color", colors)
    colors = colors.reshape(-1, 4)
    groups = {}

    def write(name, indices, amounts):
        rounded = np.rint(amounts * 48).astype(np.int32)
        if not rounded.any():
            return
        if name not in groups:
            groups[name] = obj.vertex_groups.new(name=name)
        for group in np.unique(rounded):
            if group:
                groups[name].add(indices[rounded == group].tolist(), group / 48.0, "REPLACE")

    indices = np.arange(count)
    firm = positions[:, 2] < 2.55
    write("Wind_Anchored", indices[firm], np.ones(np.count_nonzero(firm)))
    for family, (parent, bone, spray, flutter, base, middle, outward) in enumerate(bones):
        selected = indices[(~firm) & (families == family)]
        geometry = positions[selected]
        from_origin = np.linalg.norm(geometry - np.asarray(base), axis=1)
        amount = smoothstep((from_origin - 0.36) / 1.28) if family else smoothstep((geometry[:, 2] - base.z) / 2.7)
        after_middle = (geometry - np.asarray(middle)) @ np.asarray(outward)
        finer = amount * smoothstep((after_middle + 0.3) / 2.8) * (0.56 + 0.34 * colors[selected, 1])
        leaf = finer * colors[selected, 3] * 0.34
        write(parent, selected, 1.0 - amount)
        write(bone, selected, amount - finer)
        write(spray, selected, finer - leaf)
        write(flutter, selected, leaf)

    normals = np.empty(count * 3, dtype=np.float32)
    mesh.vertices.foreach_get("normal", normals)
    sky = np.clip(normals.reshape(-1, 3)[:, 2], 0.0, 1.0)
    height = np.clip(positions[:, 2] / 21.0, 0.0, 1.0)
    water_side = np.clip(positions[:, 0] / 3.3, 0.0, 1.0)
    retention = np.clip(0.59 - 0.36 * height + 0.17 * water_side + 0.10 * sky, 0.0, 1.0)
    indices = np.empty(len(mesh.loops), dtype=np.int32)
    mesh.loops.foreach_get("vertex_index", indices)
    weather = mesh.uv_layers.new(name="Environment")
    weather.uv.foreach_set("vector", np.column_stack((retention, sky))[indices].astype(np.float32).ravel())
    mesh.uv_layers.active = mesh.uv_layers["SurfaceUV"]
    obj.parent = rig
    modifier = obj.modifiers.new("Inherit wind along the supporting axes", "ARMATURE")
    modifier.object = rig
    modifier.use_vertex_groups = True
