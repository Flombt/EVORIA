"""Native armature with immobile roots and inherited branch, shoot and blade movement."""

from dataclasses import dataclass

import bpy
import numpy as np
from mathutils import Vector

from oak_geometry import MeshData, UP


class WindMesh(MeshData):
    def __init__(self, families):
        super().__init__()
        self.families = families
        self.last = []

    def tag(self, axis):
        prefix = "FruitSprig" if axis.name.startswith("Fruitlet") else axis.name.split("_", 1)[0]
        family = self.families.get(prefix, 0) if not axis.root else 0
        self.last.extend([family] * (len(self.vertices) - len(self.last)))

    def object(self, *args, **kwargs):
        obj = super().object(*args, **kwargs)
        if len(self.last) != len(obj.data.vertices):
            raise ValueError(f"Incomplete branch families on {obj.name}")
        set_families(obj.data, self.last)
        return obj


def set_families(mesh, values):
    layer = mesh.attributes.get("WindFamily") or mesh.attributes.new("WindFamily", "INT", "POINT")
    layer.data.foreach_set("value", np.asarray(values, dtype=np.int32))


@dataclass
class Binding:
    parent: str
    main: str
    shoot: str
    blade: str
    pivot: Vector
    shoot_pivot: Vector
    trunk: bool


def rig_structure(main, owner, families):
    skel = bpy.data.armatures.new("CorkOakWindRig")
    rig = bpy.data.objects.new(skel.name, skel)
    owner.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")

    def joint(name, p, target, parent=None):
        bone = skel.edit_bones.new(name)
        bone.head, bone.tail, bone.parent = p, target, parent
        return bone

    fixed = joint("Wind_Fixed", Vector(), UP * 1.2)
    bindings, main_joints = {}, {}
    for axis in main:
        is_trunk = axis.order == 0
        pivot, forward, _ = axis.at(0.264 if is_trunk else 0)
        if axis.name == "WestCrown":
            parent = main_joints["West"]
        else:
            parent = main_joints["Trunk"] if not is_trunk and pivot.z > main[0].at(0.264)[0].z + 0.6 else fixed
        major = joint("Wind_Bough_" + axis.name, pivot, pivot + forward * (2.3 if is_trunk else 0.92), parent)
        point, direction, _ = axis.at(0.70 if is_trunk else 0.61)
        fine = joint("Wind_Shoot_" + axis.name, point, point + direction * 0.76, major)
        blade = joint("Wind_Blade_" + axis.name, point, point + direction * 0.31, fine)
        bindings[families[axis.name]] = Binding(parent.name, major.name, fine.name, blade.name, pivot, point, is_trunk)
        main_joints[axis.name] = major
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    rig.display_type = "WIRE"
    return rig, bindings


def smooth(value):
    value = np.clip(value, 0, 1)
    return value * value * (3 - 2 * value)


def bind(obj, rig, bindings):
    mesh = obj.data
    count = len(mesh.vertices)
    family = np.zeros(count, dtype=np.int32)
    if "WindFamily" in mesh.attributes:
        mesh.attributes["WindFamily"].data.foreach_get("value", family)
    if obj.name.startswith("CorkOak_FruitAndBuds"):
        family[:] = next(index for index, joint in bindings.items() if joint.main == "Wind_Bough_FruitSprig")
    positions = np.empty(count * 3, dtype=np.float32).reshape(-1, 3)
    normal = np.empty_like(positions)
    wind = np.empty(count * 4, dtype=np.float32).reshape(-1, 4)
    mesh.vertices.foreach_get("co", positions.ravel())
    mesh.vertices.foreach_get("normal", normal.ravel())
    mesh.color_attributes["Wind"].data.foreach_get("color", wind.ravel())
    groups = {}

    def write(name, indices, weights):
        group = groups.get(name)
        for quantized in np.unique(weights):
            if quantized <= 0:
                continue
            if group is None:
                group = obj.vertex_groups.new(name=name)
                groups[name] = group
            group.add(indices[weights == quantized].tolist(), float(quantized / 32), "REPLACE")

    fixed = np.flatnonzero(family == 0)
    write("Wind_Fixed", fixed, np.full(len(fixed), 32))
    for number, joint in bindings.items():
        selected = np.flatnonzero(family == number)
        coords = positions[selected]
        if joint.trunk:
            measure = coords[:, 2] - joint.pivot.z
            major = smooth(measure / 2.35)
            start_fine = joint.shoot_pivot.z - joint.pivot.z
        else:
            forward = np.asarray((joint.shoot_pivot - joint.pivot).normalized())
            measure = (coords - np.asarray(joint.pivot)) @ forward
            major = smooth(measure / max(0.17, min(1.5, (joint.shoot_pivot - joint.pivot).length)))
            start_fine = (joint.shoot_pivot - joint.pivot).length
        fine_factor = smooth((measure - start_fine + 0.32) / 1.79) * smooth((wind[selected, 1] - 0.31) / 0.38)
        flutter_factor = smooth((wind[selected, 3] - 0.14) / 0.68) * 0.49
        major_steps = np.rint(major * 32).astype(np.int32)
        fine_steps = np.rint(fine_factor * major_steps).astype(np.int32)
        blade_steps = np.rint(flutter_factor * fine_steps).astype(np.int32)
        write(joint.parent, selected, 32 - major_steps)
        write(joint.main, selected, major_steps - fine_steps)
        write(joint.shoot, selected, fine_steps - blade_steps)
        write(joint.blade, selected, blade_steps)

    corners = np.empty(len(mesh.loops), dtype=np.int32)
    mesh.loops.foreach_get("vertex_index", corners)
    exposure = np.stack((smooth((normal[:, 2] - 0.13) / 0.69),
                         np.clip((1 - normal[:, 2] ** 2) * (0.78 - 0.54 * wind[:, 0]), 0, 1)), axis=-1)
    uv = mesh.uv_layers.new(name="SurfaceState")
    uv.uv.foreach_set("vector", exposure[corners].ravel())
    obj.parent = rig
    armature = obj.modifiers.new("Hierarchical wind", "ARMATURE")
    armature.object = rig


def attach(anchor, rig, bone):
    # Keep the authored resting pose with Blender's bone-tail parenting convention.
    bpy.context.view_layer.update()
    transform = anchor.matrix_world.copy()
    anchor.parent = rig
    anchor.parent_type = "BONE"
    anchor.parent_bone = bone
    anchor.matrix_world = transform
