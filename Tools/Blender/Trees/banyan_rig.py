"""Two-weight skinning for the branch hierarchy and unattached aerial roots."""

import math
from collections import defaultdict

import bpy
import numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree

from oak_geometry import MeshData


FIXED = "Bind_Collet"


class BoundMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.bindings = []

    def bind_to(self, weights):
        self.bindings.extend([weights] * (len(self.vertices) - len(self.bindings)))


class Rig:
    def __init__(self, profile, nodes, levels):
        self.nodes = nodes
        self.bones = {FIXED: ("", Vector((0, 0, 0)), Vector((0, 0, 1)))}
        self.by_axis = {"Trunk": FIXED}
        self.hinges = {}
        for node in levels[1]:
            axis = node.axis
            if node.kind == "stem":
                continue
            stations = [item[1] for item in profile["pillars"] if item[0] == axis.name]
            hinge = max(stations) + .055 if stations else .25
            self.hinges[axis.name] = hinge
            p, direction, _ = axis.at(hinge)
            self.by_axis[axis.name] = self.add("Limb", axis.name, self.parent_bone(node), p, direction)
        for order in (2, 3, 4, 5):
            for index, node in enumerate(levels[order]):
                base = self.parent_bone(node)
                if order == 2 or order == 3 and (index % 9 == 0 or node.parent == "SouthArch_01"):
                    p, tangent, _ = node.axis.at(0.)
                    self.by_axis[node.axis.name] = self.add("Branch" if order == 2 else "Twig", node.axis.name, base, p, tangent)
                else:
                    self.by_axis[node.axis.name] = base
        for node in nodes.values():
            if node.kind != "aerial":
                continue
            group = node.axis.name.split("_")[1]
            name = "Wind_Root_" + group
            if name not in self.bones:
                p, tangent, _ = node.axis.at(0.)
                self.add("Root", group, self.parent_bone(node), p, tangent)
            self.by_axis[node.axis.name] = name

    def add(self, tier, key, parent, origin, tangent):
        name = f"Wind_{tier}_{key}"
        self.bones[name] = (parent, origin, origin + tangent.normalized() * .48)
        return name

    def parent_bone(self, node):
        if node.parent in self.hinges and node.station < self.hinges[node.parent] + .044:
            return FIXED
        return self.by_axis.get(node.parent, FIXED)

    def weight(self, node, t):
        name = node.axis.name
        bone = self.by_axis.get(name, FIXED)
        if bone == FIXED:
            return ((bone, 1.),)
        parent = self.bones[bone][0]
        if name in self.hinges:
            amount = (t - self.hinges[name]) / .054
        elif node.kind == "aerial":
            amount = (t / .78)**1.13
        elif node.axis.order == 2 or bone == "Wind_Twig_" + name:
            amount = t / .16
        else:
            amount = 1.
        if amount >= 1:
            return ((bone, 1.),)
        if amount <= 0:
            return ((parent, 1.),)
        weight = amount * amount * (3 - 2 * amount)
        return ((parent, 1 - weight), (bone, weight))

    def instantiate(self, collection):
        armature = bpy.data.armatures.new("Banyan Wind Skeleton")
        rig = bpy.data.objects.new("BanyanRig", armature)
        collection.objects.link(rig)
        bpy.context.view_layer.objects.active = rig
        rig.select_set(True)
        bpy.ops.object.mode_set(mode="EDIT")
        for name, (parent, head, tail) in self.bones.items():
            bone = armature.edit_bones.new(name)
            bone.head, bone.tail = head, tail
            if parent:
                bone.parent = armature.edit_bones[parent]
        bpy.ops.object.mode_set(mode="OBJECT")
        rig.hide_set(True)
        return rig


def skin(obj, bindings, rig):
    if len(bindings) != len(obj.data.vertices):
        raise ValueError(f"Binding mismatch on {obj.name}")
    if all(weights == ((FIXED, 1.),) for weights in bindings):
        return
    by_bone = defaultdict(list)
    for index, weights in enumerate(bindings):
        for name, weight in weights:
            if weight > 0:
                by_bone[name].append((index, weight))
    for name, entries in by_bone.items():
        group = obj.vertex_groups.new(name=name)
        solid = [index for index, weight in entries if weight == 1.]
        if solid:
            group.add(solid, 1., "REPLACE")
        for index, weight in entries:
            if weight < 1.:
                group.add([index], weight, "REPLACE")
    modifier = obj.modifiers.new("Inherited branch and root deformation", "ARMATURE")
    modifier.object = rig


def project_bindings(src, dst, bindings):
    # The fusion only moves the outer surface by the voxel size and a local smoothing pass.
    tree = KDTree(len(src.data.vertices))
    for v in src.data.vertices:
        tree.insert(v.co, v.index)
    tree.balance()
    return [bindings[tree.find(v.co)[1]] for v in dst.data.vertices]


def check_weight_sums(obj, epsilon=.0001):
    if len(obj.vertex_groups) == 0:
        return 0
    totals = np.fromiter((sum(g.weight for g in v.groups) for v in obj.data.vertices), dtype=np.float32)
    return int(np.count_nonzero(np.abs(totals - 1) > epsilon))


def phase_for(name):
    return sum((index + 13) * ord(letter) for index, letter in enumerate(name)) * .382 % math.tau
