"""Fused wood, anchored deformation and simple anatomical collision pieces."""

import math

import bpy
import numpy as np
from mathutils import Vector

from beech_growth import bind, project_axial
from mangrove_growth import MangroveMesh, ground_height, sweep
from oak_geometry import Axis, UP, apply, copy_mesh
from oak_materials import raw_image


WOOD_MATERIALS = ("bark", "root", "tide0", "tide1", "tide2")


def fuse(scaffold, roots, source, owner, mats):
    builder = MangroveMesh()
    for family, axis in enumerate(scaffold):
        sweep(builder, axis, 64 if family == 0 else 34, family)
    for axis in roots:
        sides = 38 if axis.radii[0] > 0.058 else 24 if axis.radii[0] > 0.022 else 15
        sweep(builder, axis, sides, -2)
    skin = builder.object("AxialProjection", [mats["bark"]], source)
    merged = copy_mesh(skin, "MangroveWood_Fused", owner, 1)
    remesh = merged.modifiers.new("Fuse fork and rhizophore connections", "REMESH")
    remesh.mode = "VOXEL"
    remesh.voxel_size = 0.015
    remesh.use_smooth_shade = True
    apply(merged, remesh)
    smooth = merged.modifiers.new("Relax voxel steps at joined forks", "SMOOTH")
    smooth.factor = 0.68
    smooth.iterations = 2
    apply(merged, smooth)
    project_axial(skin.data, merged.data, builder.families)
    for item in WOOD_MATERIALS[1:]:
        merged.data.materials.append(mats[item])
    family = np.empty(len(merged.data.vertices), np.int32)
    merged.data.attributes["BranchIndex"].data.foreach_get("value", family)
    indices = np.zeros(len(merged.data.polygons), dtype=np.int32)
    for face in merged.data.polygons:
        is_root = sum(family[i] == -2 for i in face.vertices) > len(face.vertices) * 0.5
        if is_root:
            z = face.center.z + 0.063 * math.sin(2.1 * face.center.x - 1.39 * face.center.y)
            indices[face.index] = 2 if z < 0.19 else 3 if z < 0.49 else 4 if z < 0.90 else 1
    merged.data.polygons.foreach_set("material_index", indices)
    print(f"Fused structural skin: {len(merged.data.vertices)} vertices, {len(merged.data.polygons)} faces", flush=True)
    return merged


def high_wood(merged, collection, source):
    high = copy_mesh(merged, "MangroveWood_Sculpt_High", collection, 1)
    subdivision = high.modifiers.new("Fine plate relief support", "SUBSURF")
    subdivision.subdivision_type = "SIMPLE"
    subdivision.levels = 1
    subdivision.render_levels = 1
    texture = bpy.data.textures.new("Mangrove measured-scale plate relief", type="IMAGE")
    texture.image = raw_image(source / "T_Mangrove_Bark_Height.png", True)
    displacement = high.modifiers.new("Bark plates and lenticels (metres)", "DISPLACE")
    displacement.texture = texture
    displacement.texture_coords = "UV"
    displacement.uv_layer = "SurfaceUV"
    displacement.strength = 0.016
    displacement.mid_level = 0.49
    return high


def game_wood(merged, destinations):
    objects = []
    for level, (owner, ratio) in enumerate(zip(destinations, (0.23, 0.36, 0.38))):
        source = objects[-1] if objects else merged
        item = copy_mesh(source, f"MangroveWood_LOD{level}", owner, ratio)
        objects.append(item)
        print(f"Wood LOD{level}: {len(item.data.polygons)} faces", flush=True)
    return objects


def fine_rhizophores(roots, destinations, mats):
    parts = []
    for level, owner in enumerate(destinations):
        builder = MangroveMesh()
        for axis in roots:
            if level > 0 and axis.radii[0] < 0.013:
                continue
            sweep(builder, axis, 12 if level == 0 else 7 if level == 1 else 5, -2, step=level + 1)
        parts.append(builder.object(f"MangroveWood_FineRoots_LOD{level}", [mats["root"]], owner))
    return parts


def make_rig(scaffold, collection):
    rig_data = bpy.data.armatures.new("MangroveFlexion")
    rig = bpy.data.objects.new(rig_data.name, rig_data)
    collection.objects.link(rig)
    rig.display_type = "WIRE"
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")

    def bone(name, a, b, parent=None):
        joint = rig_data.edit_bones.new(name)
        joint.head, joint.tail = a, b
        joint.parent = parent
        return joint

    anchor = bone("Wind_Anchored", Vector((0, 0, 0)), UP * 3.25)
    stem, _, _ = scaffold[0].at(0.486)
    rising = bone("Wind_Stem", stem, stem + UP * 2.8, anchor)
    pivots = {0: (rising.name, stem, anchor.name, None, None, None)}
    for family, branch in enumerate(scaffold[1:], start=1):
        fraction = 0.46 if branch.name == "CreekFan" else 0.24 if branch.name == "Shoal" else 0
        start, direction, _ = branch.at(fraction)
        parent = rising if branch.points[0].z >= stem.z else anchor
        bough = bone("Wind_Bough_" + branch.name, start, start + direction * 0.78, parent)
        fine, axis, _ = branch.at(0.73)
        spray = bone("Wind_Spray_" + branch.name, fine, fine + axis * 0.45, bough)
        lamina = bone("Wind_Leaf_" + branch.name, fine, fine + axis * 0.25, spray)
        pivots[family] = (bough.name, start, parent.name, spray.name, fine, lamina.name)
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    return rig, pivots


def bind_tree(objects, rig, pivots):
    for obj in objects:
        bind(obj, rig, pivots)


def position(point):
    return {"x": round(point.x, 6), "y": round(point.y, 6), "z": round(point.z, 6)}


def marker(name, point, destination, size=0.10):
    obj = bpy.data.objects.new(name, None)
    obj.empty_display_type = "PLAIN_AXES"
    obj.empty_display_size = size
    obj.location = point
    destination.objects.link(obj)
    return obj


def placement(scaffold, roots, profile, collider, anchors, material):
    capsules, checks = [], []
    source = MangroveMesh()
    clad = [axis for axis in roots if axis.radii[0] >= 0.049]
    for axis in [scaffold[0], *clad]:
        count = 11 if axis.order == 0 else max(4, math.ceil(axis.lengths[-1] / 0.89))
        low, high = (0.011, 0.57) if not axis.root else (0.017, 0.94)
        chunks = [axis.at(low + (high-low) * i / count) for i in range(count + 1)]
        for index, (first, second) in enumerate(zip(chunks, chunks[1:])):
            a, _, radius_a = first
            b, _, radius_b = second
            radius = (radius_a + radius_b) * (0.46 if not axis.root else 0.43)
            name = f"COL_{axis.name}_{index+1:02d}"
            capsules.append({"name": name, "a": position(a), "b": position(b), "radius": round(radius, 5)})
            segment = Axis.make(name, 1, [(*a, radius), (*b, radius)], root=axis.root)
            sweep(source, segment, 8)
    source.object("Collision_CapsulePaths", [material], collider)

    for root in roots:
        if root.name == "Root_CreekDrop":
            continue
        end = root.points[-1]
        checks.append({"name": root.name, "point": position(end)})
        marker(f"Anchor_Contact_{root.name}", end, anchors, 0.045)
    marker("Anchor_CrabCrevice", (-0.77, -1.8, 0.08), anchors)
    marker("Anchor_Colonization", (0.578, -2.94, 0.26), anchors)
    marker("Anchor_Detritus", (1.09, 1.19, ground_height(1.09, 1.19, "flat")), anchors)
    marker("Anchor_Fork", scaffold[1].points[3], anchors)
    marker("Anchor_Perch", scaffold[6].at(0.50)[0], anchors)
    marker("Anchor_BasisX", (1, 0, 0), anchors)
    marker("Anchor_BasisY", (0, 1, 0), anchors)
    marker("Anchor_BasisZ", (0, 0, 1), anchors)
    return {"id": profile["id"], "capsules": capsules, "contacts": checks, "tides": profile["water_levels"]}
