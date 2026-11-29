"""Bind all LODs of the olive to common branch pivots."""

import bpy
from mathutils import Vector

from oak_geometry import UP


def build_rig(limbs, parent, owner):
    armature = bpy.data.armatures.new("OliveWindStructure")
    rig = bpy.data.objects.new("OliveWindStructure", armature)
    rig.display_type = "WIRE"
    owner.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")

    def add(name, head, tail, support=None):
        bone = armature.edit_bones.new(name)
        bone.head, bone.tail, bone.parent = head, tail, support
        return bone

    stable = add("Wind_Anchored", Vector((0, 0, 0)), UP * 1.6)
    start, _, _ = parent.axis.at(0.43)
    tree = add("Wind_Stem", start, start + UP * 1.2, stable)
    pivots = {0: (tree.name, start, stable.name, None, None, None)}
    stems = {"Trunk": tree}
    for limb in limbs:
        axis = limb.axis
        head, tail = axis.points[0], axis.at(0.28)[0]
        support = stems[limb.parent]
        bone = stems[axis.name] = add("Wind_Bough_" + axis.name, head, tail, support)
        start, direction, _ = axis.at(0.53)
        spray = add("Wind_Spray_" + axis.name, start, start + direction * 0.55, bone)
        flutter = add("Wind_Leaf_" + axis.name, start, start + direction * 0.24, spray)
        pivots[limb.family] = (bone.name, head, support.name, spray.name, start, flutter.name)
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    rig["wind_units"] = "m/s"
    return rig, pivots
