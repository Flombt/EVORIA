"""Closed wood, local junctions, collision volumes and a native skinned wind rig."""

import math

import bpy
import numpy as np
from mathutils import Vector

from fir_growth import FirMesh, UP, site_height, stem_at, sweep
from oak_geometry import Axis, apply
from oak_materials import raw_image
from produce_oak import collection


STEM_PIVOTS = (5.7, 15.1, 24.7)


def union_core(stem, roots, owner, material, detail):
    pieces = collection("Collar boolean operands")
    wood = FirMesh()
    sweep(wood, stem, 88 if detail else 52, 1 if detail else 2)
    result = wood.object("Fir_Core", [material], owner)
    for a in roots:
        element = FirMesh()
        sweep(element, a, 36 if detail else 22, 1)
        element.object(a.name + "_Operand", [material], pieces)
    modifier = result.modifiers.new("Continuous collar and root bifurcations", "BOOLEAN")
    modifier.operation = "UNION"
    modifier.solver = "EXACT"
    modifier.operand_type = "COLLECTION"
    modifier.collection = pieces
    apply(result, modifier)
    # Degenerate edges left by an exact tangency can make FBX drop adjacent faces.
    import bmesh

    mesh = bmesh.new()
    mesh.from_mesh(result.data)
    bmesh.ops.dissolve_degenerate(mesh, dist=0.000018, edges=list(mesh.edges))
    bmesh.ops.recalc_face_normals(mesh, faces=list(mesh.faces))
    mesh.to_mesh(result.data)
    mesh.free()
    for obj in list(pieces.objects):
        mesh = obj.data
        bpy.data.objects.remove(obj, do_unlink=True)
        bpy.data.meshes.remove(mesh)
    bpy.data.collections.remove(pieces)
    result.data.update()
    return result


def duplicate(obj, name, owner):
    result = obj.copy()
    result.data = obj.data.copy()
    result.name = result.data.name = name
    owner.objects.link(result)
    return result


def relief(core, texture, high):
    """Height is sampled along the same longitudinal UVs used by the material."""
    group_name = "Lower bark age"
    influence = core.vertex_groups.new(name=group_name)
    for z in range(10):
        indices = [v.index for v in core.data.vertices if z <= v.co.z + 1 < z + 1]
        if indices:
            influence.add(indices, max(0.06, 1 - (z / 10)**1.06), "REPLACE")
    splitter = core.modifiers.new("Bark plate resolution", "SUBSURF")
    splitter.subdivision_type = "SIMPLE"
    splitter.levels = splitter.render_levels = 2 if high else 1
    height = bpy.data.textures.get("Fir bark height") or bpy.data.textures.new("Fir bark height", type="IMAGE")
    if height.image is None:
        height.image = raw_image(texture, True)
    displace = core.modifiers.new("Mature scales and fine relief", "DISPLACE")
    displace.texture = height
    displace.texture_coords = "UV"
    displace.uv_layer = "SurfaceUV"
    displace.strength = 0.012 if high else 0.0085
    displace.mid_level = 0.48
    displace.vertex_group = influence.name
    if not high:
        apply(core, splitter)
        apply(core, displace)
        core.vertex_groups.remove(core.vertex_groups[group_name])


def body_geometry(stem, roots, limbs, branches, game, high, materials, source_dir):
    bark, young, end = (materials[key] for key in ("Bark", "YoungBark", "EndGrain"))
    core = union_core(stem, roots, game[0], bark, True)
    high_core = duplicate(core, "Fir_HighDefinition_Core", high)
    height_file = source_dir / "T_Fir_Bark_Height.png"
    relief(high_core, height_file, True)
    relief(core, height_file, False)
    reduce = core.modifiers.new("Game topology after bark sculpt", "DECIMATE")
    reduce.ratio = .30
    apply(core, reduce)
    result = [[(core, None)], [], []]
    for lod in (1, 2):
        simplified = union_core(stem, roots, game[lod], bark, False) if lod == 1 else duplicate(
            result[1][0][0], "Fir_Core", game[lod])
        mod = simplified.modifiers.new("Preserve the closed silhouette", "DECIMATE")
        mod.ratio = .37 if lod == 1 else .38
        apply(simplified, mod)
        result[lod].append((simplified, None))
    lists = [FirMesh() for _ in range(4)]
    for lod, data in enumerate(lists):
        for family, a in enumerate(limbs, start=1):
            if lod == 2 and (a.dead or a.lengths[-1] < .34):
                continue
            sides = (18, 12, 8, 28)[lod] if a.lengths[-1] > 1 else (12, 9, 6, 22)[lod]
            material = 0 if a.dead or a.points[0].z < 14 else 1
            sweep(data, a, sides, (2, 3, 5, 1)[lod], material, family, exposed_end=2 if a.dead else None)
        for i, (a, family, along, _) in enumerate(branches):
            if lod == 2 and (a.lengths[-1] < .44 or (i + family) % 3 == 1):
                continue
            sweep(data, a, (6, 5, 4, 10)[lod], (2, 2, 3, 1)[lod], 1, family, along)
        obj = data.object("Fir_Boughs" if lod != 3 else "Fir_HighDefinition_Boughs", [bark, young, end],
                          game[lod] if lod < 3 else high)
        if lod < 3:
            result[lod].append((obj, data))
    return result


def collision(stem, roots, limbs, owner, material):
    colliders = []
    data = FirMesh()
    cylinder = Axis.make("ColliderStem", 0, stem.guides[:7])
    sweep(data, cylinder, 12, 6)
    colliders.append(data.object("COL_Fir_Stem", [material], owner, smooth=False))
    for a in [r for r in roots if "." not in r.name]:
        data = FirMesh()
        sweep(data, a, 9, 3)
        colliders.append(data.object("COL_Fir_" + a.name, [material], owner, smooth=False))
    a = next(limb for limb in limbs if limb.name == "Stub_00")
    data = FirMesh()
    sweep(data, a, 8, 2)
    colliders.append(data.object("COL_Fir_LowStub", [material], owner, smooth=False))
    return colliders


def build_rig(stem, boughs, owner):
    armature = bpy.data.armatures.new("SilverFirWind")
    rig = bpy.data.objects.new("SilverFirWind", armature)
    owner.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")

    def bone(name, head, tail, parent=None):
        b = armature.edit_bones.new(name)
        b.head, b.tail, b.parent = head, tail, parent
        return b

    base = bone("Wind_Anchored", Vector((0, 0, 0)), UP * 4.2)
    stems = [base]
    for i, z in enumerate(STEM_PIVOTS):
        p, _ = stem_at(stem, z)
        t, _ = stem_at(stem, z + 2)
        stems.append(bone(f"Wind_Stem_{i}", p, t, stems[-1]))
    for family, bough in enumerate(boughs, start=1):
        head, direction, _ = bough.at(0)
        if bough.dead:
            continue
        parent = stems[sum(head.z > value + .20 for value in STEM_PIVOTS)]
        main = bone(f"Wind_Bough_{family:03}", head, head + direction * 0.9, parent)
        split, direction, _ = bough.at(.53)
        bone(f"Wind_Spray_{family:03}", split, split + direction * .54, main)
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    rig.show_in_front = False
    return rig


def smoothstep(x):
    t = np.clip(x, 0, 1)
    return t * t * (3 - 2 * t)


def skin(obj, data, rig, boughs):
    mesh = obj.data
    count = len(mesh.vertices)
    xyz = np.empty(count * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", xyz)
    height = xyz.reshape((-1, 3))[:, 2]
    families = np.asarray(data.families, np.int32) if data else np.zeros(count, dtype=np.int32)
    along = np.asarray(data.along, np.float32) if data else np.zeros(count, dtype=np.float32)
    groups = {}

    def set_weights(name, ids, weights):
        if not len(ids):
            return
        quantized = np.clip(np.rint(weights * 32), 0, 32).astype(np.int32)
        if not np.any(quantized):
            return
        group = groups.get(name)
        if group is None:
            group = obj.vertex_groups.new(name=name)
            groups[name] = group
        for w in np.unique(quantized):
            if w:
                group.add(ids[quantized == w].tolist(), w / 32, "REPLACE")

    spine = ["Wind_Anchored", *(f"Wind_Stem_{i}" for i in range(len(STEM_PIVOTS)))]
    for i, (lo, hi) in enumerate(zip((-100, *STEM_PIVOTS), (*STEM_PIVOTS, 100))):
        ids = np.flatnonzero((families == 0) & (height >= lo) & (height < hi))
        if i == 0:
            set_weights(spine[0], ids, np.ones(len(ids)))
        else:
            amount = np.rint(smoothstep((height[ids] - lo) / 2.85) * 32) / 32
            set_weights(spine[i - 1], ids, 1 - amount)
            set_weights(spine[i], ids, amount)
    for family in np.unique(families[families > 0]):
        idx = np.flatnonzero(families == family)
        bough = boughs[family - 1]
        parent = spine[sum(bough.points[0].z > value + .2 for value in STEM_PIVOTS)]
        if bough.dead:
            set_weights(parent, idx, np.ones(len(idx)))
            continue
        bend = np.rint(smoothstep(along[idx] / 0.32) * 32) / 32
        fine = np.rint(bend * smoothstep((along[idx] - .49) / .43) * 32) / 32
        set_weights(parent, idx, 1 - bend)
        set_weights(f"Wind_Bough_{family:03}", idx, bend - fine)
        set_weights(f"Wind_Spray_{family:03}", idx, fine)
    modifier = obj.modifiers.new("Native hierarchical wind", "ARMATURE")
    modifier.object = rig
    obj.parent = rig


def terrain_contacts(roots, station):
    evidence = []
    for a in roots:
        rows = []
        for idx, (p, radius) in enumerate(zip(a.points, a.radii)):
            depth = p.z - site_height(p.x, p.y, station)
            if idx in (0, len(a.points) // 2, len(a.points) - 1):
                rows.append({"position_m": list(p), "center_relative_ground_m": round(depth, 4),
                             "lower_envelope_m": round(depth - radius * .75, 4),
                             "upper_envelope_m": round(depth + radius * .90, 4)})
        evidence.append({"name": a.name, "samples": rows, "tip_buried": rows[-1]["upper_envelope_m"] < 0})
    return evidence
