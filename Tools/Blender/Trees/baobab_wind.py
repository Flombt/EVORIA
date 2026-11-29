"""Bind welded wood, shoots, petioles and organs to the same wind hierarchy."""

from collections import defaultdict
from dataclasses import dataclass
import math

import bpy
from mathutils import Vector


@dataclass
class Joint:
    name: str
    parent: str
    pivot: Vector
    tangent: Vector
    width: float
    tier: int
    phase: float


class WindRig:
    def __init__(self, structural, roots, levels, owner, existing=None):
        self.joints = {}
        anchor = Joint("Wind_Anchored", "", Vector((0, 0, 0)), Vector((0, 0, 1)), 1, 0, 0)
        self.joints[anchor.name] = anchor
        self.anchor = anchor.name
        self.names = {}
        axes = structural + roots + [axis for group in levels.values() for axis in group]
        for axis in axes:
            parent = self.names.get(axis.parent_name, anchor.name)
            moves = not axis.root and (axis in structural or (axis.order in (2, 3) and axis.radii[0] > 0.075))
            if not moves:
                self.names[axis.name] = parent
                continue
            is_stem = axis.name == "Stem"
            if is_stem:
                pivot, tangent, radius = axis.at(0.48)
            else:
                pivot, tangent, radius = axis.at(0.02)
            width = max(0.29, radius * 2.15) if not is_stem else 3.7
            name = "Wind_" + axis.name
            self.joints[name] = Joint(name, parent, pivot, tangent, width, axis.order + 1, axis.phase * math.tau)
            self.names[axis.name] = name

        if existing is not None:
            if set(existing.data.bones.keys()) != set(self.joints):
                raise ValueError("The edited rig no longer matches the anatomical profile.")
            self.armature = existing
            return
        armature = bpy.data.armatures.new("Baobab Wind Skeleton")
        obj = bpy.data.objects.new("Baobab_WindRig", armature)
        owner.objects.link(obj)
        obj.show_in_front = True
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.mode_set(mode="EDIT")
        try:
            for joint in self.joints.values():
                bone = armature.edit_bones.new(joint.name)
                bone.head = joint.pivot
                bone.tail = joint.pivot + joint.tangent * max(0.16, joint.width * 0.4)
                if joint.parent:
                    bone.parent = armature.edit_bones[joint.parent]
        finally:
            bpy.ops.object.mode_set(mode="OBJECT")
        for joint in self.joints.values():
            armature.bones[joint.name]["tier"] = joint.tier
            armature.bones[joint.name]["phase"] = joint.phase
        self.armature = obj

    def bind(self, obj, axis_names):
        full = defaultdict(list)
        weighted = defaultdict(list)
        for vertex, axis_name in zip(obj.data.vertices, axis_names, strict=True):
            name = self.names[axis_name]
            joint = self.joints[name]
            if not joint.parent:
                full[name].append(vertex.index)
                continue
            offset = vertex.co - joint.pivot
            length = max(offset.dot(joint.tangent), offset.length - joint.width * 1.65)
            at = (length / joint.width - 0.16) / 0.84
            if at >= 1:
                full[name].append(vertex.index)
            elif at <= 0:
                full[joint.parent].append(vertex.index)
            else:
                weight = at * at * (3 - 2 * at)
                weighted[name].append((vertex.index, weight))
                weighted[joint.parent].append((vertex.index, 1 - weight))
        for name in sorted(full.keys() | weighted.keys()):
            group = obj.vertex_groups.new(name=name)
            if full[name]:
                group.add(full[name], 1.0, "REPLACE")
            for index, weight in weighted[name]:
                group.add([index], weight, "REPLACE")
        obj.parent = self.armature
        action = obj.modifiers.new("Shared branch and leaf deformation", "ARMATURE")
        action.object = self.armature
        action.use_vertex_groups = True
        obj["wind_joints"] = ",".join(sorted(full.keys() | weighted.keys()))
