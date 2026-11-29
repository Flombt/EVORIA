"""Assemble the authored high definition source and the skinned FBX meshes."""

import json
import math
from pathlib import Path
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from larch_foliage import SHOOT_LENGTH, cone, foliage_cards, motion, needle_solid, shoot_frame, transform
from larch_growth import LarchMesh, bind, fused_bole, make_rig, radial, sweep
from larch_review import collection, terrain_height
from oak_geometry import Axis, GOLDEN_ANGLE, UP, create_guides, frame


UNITY = "TREE_LARCH_HERO_01"


def skin_mesh(mesh, name, materials, target, rig):
    obj = mesh.object(name, materials, target)
    bind(obj, rig, mesh.skin)
    return obj


def wood(crown, target, materials, relief, lod):
    detail = (
        (0.016, 74, 0.071, 13, 0.12),
        (0.037, 39, 0.22, 9, 0.24),
        (0.063, 23, 0.38, 6, 0.42),
        (0.009, 122, 0.043, 22, 0.063),
    )[lod]
    voxel, sides, spacing, bough_sides, bough_spacing = detail
    solid = fused_bole(crown, target, materials["Bark"], voxel, relief if lod in (0, 3) else None, sides, spacing)
    for i, axis in enumerate(crown.boughs):
        sweep(solid, axis, bough_sides, bough_spacing, int(axis.radii[0] < 0.039), branch=i,
              relief=relief if lod in (0, 3) and axis.radii[0] > 0.058 else None)
    for i, (axis, bough) in enumerate(crown.laterals):
        if lod == 2 and axis.lengths[-1] < 0.58:
            continue
        parent = crown.boughs[bough]
        flex = min(1, max(0.16, (axis.points[0] - parent.points[0]).length / parent.lengths[-1]))
        sweep(solid, axis, (6, 5, 4, 8)[lod], (0.15, 0.23, 0.52, 0.087)[lod], 1, bough, flex)
    return solid


def cones_on_shoot(mesh, shoot, skin, lod, force=False):
    if shoot.cone == 0 or (lod == 1 and shoot.variant == 2) or lod == 2:
        return
    axis = shoot.axis
    fraction = 0.38 if force else 0.26 + axis.phase * 0.36
    base, heading, radius = axis.at(fraction)
    upright = (UP + heading * 0.21).normalized()
    cone(mesh, base + UP * (radius * 0.31), upright, 0.82 + axis.phase * 0.33, axis.phase,
         2, skin, detail=force)
    if force:
        base, heading, radius = axis.at(0.23)
        cone(mesh, base + UP * (radius * 0.33), (UP - heading * 0.34).normalized(), 0.84, axis.phase + 0.05, 2, skin)


def shoot_geometry(mesh, axis, spurs, spin, skin, lod):
    sweep(mesh, axis, 5 if lod == 0 else 4, 0.15 if lod == 0 else 0.30, 1, skin[0], skin[1])
    if lod:
        return
    # The rosettes grow from separate lignified spur shoots; each root lies on the spur's cap.
    for fraction, offset in spurs:
        p, tangent, radius = axis.at(fraction)
        across, up = shoot_frame(tangent, spin)
        end = p + transform(offset, tangent, across, up)
        spur = Axis.make("Spur", 3, [
            (*p, max(0.00085, min(0.00225, radius * 0.92))),
            (*end, 0.00135),
        ], phase=skin[2])
        sweep(mesh, spur, 5, 0.014, 1, skin[0], skin[1])


def levels(crown, templates, project, materials, relief, rig):
    wood_mats = [materials[name] for name in ("Bark", "Shoot", "Cone")]
    lods = []
    close = crown.close_shoot.axis.points[-1]
    for lod in range(3):
        group = collection(f"LOD{lod}", project)
        foliage = collection(f"Needles LOD{lod}", group)
        solid = wood(crown, group, materials, relief, lod)
        cards = LarchMesh()
        blades = [LarchMesh() for _ in range(4)]
        twigs = [LarchMesh(), LarchMesh()] if lod == 0 else [solid]
        detailed = 0
        for i, shoot in enumerate(crown.shoots):
            axis = shoot.axis
            if lod == 2 and i % 3 == 1:
                continue
            flex, phase = motion(crown, shoot)
            skin = (shoot.bough, flex, phase)
            # Near the observer use real needles. On the rest of the crown retain two oblique
            # projections of the same shoot; their wood remains present in winter.
            distance = (axis.points[-1] - close).length
            macro = lod == 0 and (axis.points[-1].z < 4.10 or distance < 0.73)
            spurs, leaves = templates[shoot.variant]
            wood_group = twigs[shoot.bough % len(twigs)]
            if lod == 0 or (lod == 1 and i % 5 < 3) or (lod == 2 and i % 5 == 0):
                shoot_geometry(wood_group, axis, spurs, shoot.spin, skin, 0 if macro else 1)
            cones_on_shoot(wood_group, shoot, skin, lod, shoot is crown.close_shoot)
            if macro:
                for needle in leaves:
                    needle_solid(blades[detailed % len(blades)], needle, axis, shoot.variant, shoot.spin, skin)
                detailed += 1
            else:
                foliage_cards(cards, shoot, skin, 2 if lod < 2 or i % 6 == 0 else 1)
        objects = [skin_mesh(solid, f"Larch_Wood_LOD{lod}", wood_mats, group, rig)]
        if lod == 0:
            objects.extend(skin_mesh(twig, f"Larch_Twigs_{idx}_LOD0", wood_mats, group, rig)
                           for idx, twig in enumerate(twigs))
        objects.append(skin_mesh(cards, f"Larch_Sprays_LOD{lod}", [materials["Needles"]], foliage, rig))
        for index, blade in enumerate(blades):
            if blade.faces:
                objects.append(skin_mesh(blade, f"Larch_Needles_{index}_LOD{lod}", [materials["Needles"]], foliage, rig))
        if lod:
            group.hide_render = True
            group.hide_viewport = True
        lods.extend(objects)
        print(f"LOD{lod}: {len(solid.faces):,} wood faces, {len(cards.faces):,} card faces, {detailed} macro shoots", flush=True)
    high = collection("HIGH_POLY")
    high.hide_render = True
    surface = wood(crown, high, materials, relief, 3).object("Larch HD fused bole and tapering branches", wood_mats, high)
    surface["method"] = "9 mm local root fusion, matched rim, swept axes and macro height field"
    high.hide_viewport = True
    return lods


def locator(name, coord, target):
    item = bpy.data.objects.new(name, None)
    target.objects.link(item)
    item.location = coord
    item.empty_display_size = 0.10
    return item


def anchors(crown, target):
    root = crown.roots[0].at(0.33)[0]
    fork = crown.boughs[5].at(0.34)[0]
    close, tangent, _ = crown.close_shoot.axis.at(0.46)
    cone_base, _, _ = crown.close_shoot.axis.at(0.38)
    side, _ = shoot_frame(tangent, 0)
    return [
        locator("Anchor_Ground", (0, 0, 0), target),
        locator("Anchor_LarchRoot", root, target),
        locator("Anchor_Fork", fork, target),
        locator("Anchor_Perch", crown.boughs[8].at(0.77)[0], target),
        locator("Anchor_BarkShelter", (-0.40, -0.14, 0.22), target),
        locator("Anchor_Duff", (-1.45, -0.23, 0.0), target),
        locator("Anchor_ShootStudy", close, target),
        locator("Anchor_ShootSide", close + 0.2 * side, target),
        locator("Anchor_ConeStudy", cone_base + 0.019 * UP, target),
        *(locator(f"Contact_Root_{j}_{k}", axis.at(fraction)[0], target)
          for j, axis in enumerate(crown.roots[:5]) for k, fraction in enumerate((0.13, 0.37, 0.57))),
        *(locator(f"Contact_Bole_{j}", (x, y, z), target) for j, (x, y, z, _) in
          enumerate(crown.trunk.guides) if 0 <= z <= 10.5),
    ]


def habitats(collar, target, material):
    rng = random.Random(7914)
    tree = BVHTree.FromPolygons([vertex.co for vertex in collar.data.vertices],
                               [tuple(face.vertices) for face in collar.data.polygons])
    moss = LarchMesh()
    for patch in range(11):
        theta = rng.uniform(-math.pi, 0.3)
        base = 0.11 + (patch % 5) ** 1.42 * 0.074
        angle_width = rng.uniform(0.085, 0.31)
        vertical = rng.uniform(0.029, 0.20)
        for _ in range(rng.randrange(25, 59)):
            angle = theta + rng.gauss(0, angle_width)
            z = base + rng.gauss(0, vertical * 0.53)
            direction = radial(angle)
            point, normal, _, _ = tree.ray_cast(direction * 0.98 + UP * z, -direction, 0.92)
            if point is None or z < terrain_height(point.x, point.y) or rng.random() < 0.19:
                continue
            u, v = frame(normal)
            length = rng.uniform(0.0021, 0.0102)
            height = rng.uniform(0.0014, 0.0050) if z < 0.43 else rng.uniform(0.0006, 0.0020)
            point += normal * 0.00075
            offset = len(moss.vertices)
            moss.point(point + normal * height)
            turn = rng.uniform(0, math.tau)
            for s in range(5):
                phi = s * math.tau / 5 + turn
                size = length * rng.uniform(0.47, 1.22)
                moss.point(point + (u * math.cos(phi) + v * math.sin(phi)) * size)
            for s in range(5):
                phi = (s + 1) * math.tau / 5
                next_phi = (s + 2) * math.tau / 5
                moss.face((offset, offset + 1 + s, offset + 1 + (s + 1) % 5),
                          ((0.5, 0.5), (0.5 + 0.34 * math.cos(phi), 0.5 + 0.34 * math.sin(phi)),
                           (0.5 + 0.34 * math.cos(next_phi), 0.5 + 0.34 * math.sin(next_phi))))
    return moss.object("Larch_Microhabitat", [material], target)


def modules(crown, templates, materials):
    study = collection("FOLIAGE_MODULES")
    assets = collection("ACCESSORIES")
    export = []
    unit = (Vector((0, 0, 0)), Vector((SHOOT_LENGTH, 0, 0)))
    for i, (spurs, leaves) in enumerate(templates):
        ledge = Axis.make(f"StudyShoot_{i}", 3, [(*unit[0], 0.0028), (*unit[1], 0.00088)])
        axis, blade = LarchMesh(), LarchMesh()
        shoot_geometry(axis, ledge, spurs, 0, (-2, 0, 0), 0)
        for needle in leaves:
            needle_solid(blade, needle, ledge, i, 0, (-2, 0, 0))
        support = axis.object(f"Larch twig and spur module {i + 1}", [materials["Bark"], materials["Shoot"]], study)
        support.location.y = i * 0.18
        leaves_obj = blade.object(f"Larch needle module {i + 1}", [materials["Needles"]], study)
        leaves_obj.parent = support
        for item in (support, leaves_obj):
            item.asset_mark()
    stem = crown.close_shoot.axis
    for name, material, immature, fallen in (
        ("Larch_Cone_Persistent", "Cone", False, False),
        ("Larch_Cone_Immature", "SpringCone", True, False),
        ("Larch_Cone_Fallen", "Cone", False, True),
    ):
        cones = LarchMesh()
        cone(cones, Vector((0, 0, 0.0135 if fallen else 0)), Vector((0.97, 0.02, 0.18)).normalized() if fallen else UP,
             1.0, stem.phase, 0, immature=immature)
        obj = cones.object(name, [materials[material]], assets)
        obj.asset_mark()
        export.append(obj)
    rng = random.Random(3812)
    for name, litter in (("Larch_Duff_Cluster", True), ("Larch_Fallen_Twig", False)):
        debris = LarchMesh()
        if litter:
            for i in range(714):
                direction = radial(i * GOLDEN_ANGLE)
                p = radial(rng.uniform(0, math.tau)) * (rng.random() ** 0.64 * 0.34)
                p.z = rng.uniform(0.001, 0.008)
                sweep(debris, Axis.make("Dry-needle", 4, [(*p, 0.00045), (*(p + 0.024 * direction), 0.00013)]),
                      3, 0.029)
        else:
            axis = Axis.make("Fallen", 3, [(0, 0, 0.017, 0.014),
                (0.13, 0.035, 0.015, 0.010), (0.28, 0.045, 0.034, 0.004), (0.47, 0.093, 0.047, 0.003)])
            sweep(debris, axis, 9, 0.033)
            for i in range(4):
                p, heading, r = axis.at(0.28 + 0.18 * i)
                end = p + (heading + Vector((0, (-1) ** i, 0.18))) * rng.uniform(0.035, 0.087)
                sweep(debris, Axis.make("Broken", 3, [(*p, r * 0.45), (*end, 0.00099)]), 6, 0.02)
        obj = debris.object(name, [materials["Cone" if litter else "Shoot"]], assets)
        obj.asset_mark()
        export.append(obj)
    for group in (assets, study):
        group.hide_render = True
        group.hide_viewport = True
    return export


def review_ground_modules(accessories, target):
    rng = random.Random(67102)
    models = {obj.name: obj for obj in accessories}
    for i in range(83):
        direction = radial(i * GOLDEN_ANGLE)
        x, y, _ = direction * (0.56 + rng.random() ** 0.66 * 3.28)
        if rng.random() < 0.53 and x * y > 1.05:
            continue
        art = ["Larch_Duff_Cluster"] * 6 + ["Larch_Fallen_Twig", "Larch_Cone_Fallen"]
        original = models[art[(i + 7) % len(art)]]
        obj = bpy.data.objects.new(f"Duff study {i:02}", original.data)
        target.objects.link(obj)
        obj.location = (x, y, terrain_height(x, y) - 0.0009)
        obj.rotation_euler.z = rng.uniform(0, math.tau)
        obj.scale *= rng.uniform(0.51, 1.09)


def profile_guides(crown):
    guide = collection("SOURCE_GUIDES")
    root_guide = collection("ROOT_MODULES", guide)
    create_guides(crown.roots, root_guide)
    create_guides([crown.trunk, *crown.boughs, *(axis for axis, _ in crown.laterals)], guide)
    for item in guide.all_objects:
        axis_name = item["axis"]
        item["parent_axis"] = crown.parents.get(axis_name, "")
        item["tissue"] = "mature wood" if len(axis_name.split("_")) < 3 else "older growth shoot"
    guide.hide_render = True
    guide.hide_viewport = True


def export_model(objects, path):
    states = {owner: owner.hide_viewport for obj in objects for owner in obj.users_collection}
    for owner in states:
        owner.hide_viewport = False
    parent_states = {}
    for owner in bpy.data.collections:
        if any(child in states for child in owner.children):
            parent_states[owner] = owner.hide_viewport
            owner.hide_viewport = False
    bpy.ops.object.select_all(action="DESELECT")
    hidden = {obj: obj.hide_get() for obj in objects}
    try:
        for obj in objects:
            obj.hide_set(False)
            obj.select_set(True)
        bpy.ops.export_scene.fbx(
            filepath=str(path), use_selection=True, object_types={"EMPTY", "MESH", "ARMATURE"},
            global_scale=1.0, apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS",
            axis_forward="-Z", axis_up="Y", add_leaf_bones=False, bake_anim=False,
            use_mesh_modifiers=True, use_triangles=True, mesh_smooth_type="OFF",
            use_custom_props=False, colors_type="LINEAR",
        )
    finally:
        for obj, state in hidden.items():
            obj.hide_set(state)
        for owner, state in (states | parent_states).items():
            owner.hide_viewport = state


def mesh_audit(objects, path):
    data = {}
    for obj in objects:
        if obj.type != "MESH":
            continue
        mesh = obj.data
        mesh.calc_loop_triangles()
        small = sum(triangle.area < 1e-12 for triangle in mesh.loop_triangles)
        if small:
            raise ValueError(f"{obj.name}: {small} near-zero triangles")
        data[obj.name] = {
            "vertices": len(mesh.vertices),
            "triangles": len(mesh.loop_triangles),
            "uv": [item.name for item in mesh.uv_layers],
            "wind": mesh.color_attributes.active_color_name,
            "materials": [item.name for item in mesh.materials],
            "joints": len(obj.vertex_groups),
        }
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def save_source(path):
    # Textures are packed so that the source is portable and can be opened independently.
    bpy.ops.file.pack_all()
    for image in bpy.data.images:
        if image.packed_file and image.filepath:
            image.filepath = "//Textures/" + Path(image.filepath).name
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
