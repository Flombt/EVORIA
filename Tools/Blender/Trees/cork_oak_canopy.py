"""Alternating evergreen leaves on real shoots, plus silhouette-preserving game LODs."""

import math
import random

import bpy
from mathutils import Matrix, Quaternion, Vector

from cork_oak_geometry import detailed_shoot, wind
from cork_oak_materials import VARIANTS, blade_uv, blade_width, midrib, tile_uv
from cork_oak_wind import WindMesh
from oak_geometry import Axis, MeshData, UP, frame


def petiole(data, a, b, width, axis, material=0):
    n, m = frame((b - a).normalized())
    start = len(data.vertices)
    for point, radius in ((a, width), (b, width * 0.51)):
        for offset in (n, -0.5 * n + 0.866 * m, -0.5 * n - 0.866 * m):
            data.vertices.append(point + radius * offset)
            data.colors.append(wind(point, axis, 0.16))
    for i in range(3):
        j = (i + 1) % 3
        uv = ((0.76, 0.55), (0.82, 0.55), (0.82, 0.86), (0.76, 0.86))
        data.face((start + i, start + j, start + j + 3, start + i + 3), uv, material)


def blade(data, origin, ahead, across, length, variant, axis, detail=False, dry=False):
    normal = across.cross(ahead).normalized()
    top = 14 if dry else variant
    bottom = 14 if dry else variant + VARIANTS
    rows = [i / 18 for i in range(1, 18)] if detail else (0.28, 0.56, 0.80)
    if dry:
        rows = (0.18, 0.36, 0.59, 0.73, 0.87)
    start = len(data.vertices)
    profile = [(0, 0, 0)]
    width = 3 if detail else 2
    for t in rows:
        center = midrib(t, variant)
        left = center - float(blade_width(t, variant, -1))
        right = center + float(blade_width(t, variant, 1))
        xs = (left, center, right) if detail else (left, right)
        arch = 0.142 * math.sin(math.pi * t) - 0.084 * t**2
        for s in xs:
            raised = arch + 0.045 * math.sin(math.pi * t) * (1 - abs(s - center) / max(0.001, right - center))
            roll = (0.05 + 0.075 * math.sin(6.4 * t + variant)) * s
            profile.append((s, t, raised + roll - 0.45 * s**2))
    profile.append((0, 1, -0.084))
    tip = len(profile) - 1
    faces = [(0, j + 2, j + 1) for j in range(width - 1)]
    for i in range(len(rows) - 1):
        for j in range(width - 1):
            a = 1 + i * width + j
            faces.append((a, a + 1, a + width + 1, a + width))
    faces.extend((tip - width + j, tip - width + j + 1, tip) for j in range(width - 1))

    for side, tile in ((1, top), (-1, bottom)):
        offset = len(data.vertices)
        for s, t, elevation in profile:
            thickness = side * (0.00014 if not dry else 0.00008)
            pos = origin + (across * s + ahead * t + normal * elevation) * length + normal * thickness
            data.vertices.append(pos)
            data.colors.append(wind(pos, axis, 0.28 + 0.72 * t))
        for face in faces:
            ordered = face if side == 1 else face[::-1]
            data.face(tuple(offset + i for i in ordered), tuple(blade_uv(*profile[i][:2], tile) for i in ordered))

    if detail:
        borders = [0, *range(1, tip, width), tip, *reversed(range(width, tip, width))]
        for a, b in zip(borders, borders[1:] + borders[:1]):
            data.face((start + a, start + b, start + b + len(profile), start + a + len(profile)),
                      tuple(blade_uv(*profile[i][:2], bottom) for i in (a, b, b, a)))


def arrangement(axis, rng, count):
    for i in range(count):
        t = 0.15 + 0.84 * ((i + rng.uniform(0.17, 0.56)) / count)
        p, forward, _ = axis.at(t)
        side = forward.cross(UP)
        side = side.normalized() if side.length > 0.04 else frame(forward)[0]
        sign = (-1 if i % 2 == 0 else 1)
        lateral = side * sign + UP * rng.uniform(-0.33, 0.32)
        ahead = (forward * rng.uniform(0.23, 0.81) + lateral + UP * rng.uniform(-0.32, 0.22)).normalized()
        across = ahead.cross(UP).normalized()
        across.rotate(Quaternion(ahead, rng.uniform(-0.78, 0.83)))
        end = p + ahead * rng.uniform(0.006, 0.013) + UP * 0.0032
        length = rng.uniform(0.031, 0.067) * (1.05 - 0.11 * t)
        yield p, end, ahead, across, length, rng.randrange(VARIANTS)


def card(data, axis, width, length, tile, roll, offset_along=0.02):
    origin, ahead, _ = axis.at(offset_along)
    if abs(ahead.z) < 0.83:
        across = ahead.cross(UP).normalized()
    else:
        across = frame(ahead)[0]
    across.rotate(Quaternion(ahead, roll))
    normal = across.cross(ahead).normalized()
    offset = len(data.vertices)
    outline = ((0.50, 0.046), (0.97, 0.17), (0.98, 0.68), (0.79, 0.94),
               (0.50, 0.99), (0.19, 0.95), (0.014, 0.66), (0.023, 0.19), (0.50, 0.52))
    for s, t in outline:
        position = (origin + ahead * ((t - 0.078) * length) + across * (width * (s - 0.50))
                    + normal * (0.10 * length * math.sin(math.pi * t) * (1 - 2 * abs(s - 0.5))))
        data.vertices.append(position)
        data.colors.append(wind(position, axis, t))
    for i in range(8):
        j = (i + 1) % 8
        indices = (offset + i, offset + j, offset + 8)
        data.face(indices, (tile_uv(*outline[i], tile), tile_uv(*outline[j], tile), tile_uv(*outline[8], tile)))


def fruit_axes(primary):
    axes = [primary]
    for i, (t, side) in enumerate(((0.43, 1), (0.60, -1), (0.73, 1), (0.86, -1), (0.95, 1))):
        point, f, _ = primary.at(t)
        b = f.cross(UP).normalized() * side
        direction = (f * 0.53 + b * 0.63 + UP * (0.19 - 0.055 * i)).normalized()
        axes.append(Axis.make(f"Fruitlet_{i}", 4, [
            (*point, 0.0025), (*(point + direction * 0.12 + UP * 0.016), 0.0015),
            (*(point + direction * (0.23 - i * 0.012)), 0.00062),
        ], primary.base, primary.phase))
    return axes


def canopy(levels, fruit, materials, lods, seed, families):
    rng = random.Random(seed + 71)
    blade_mesh, stems, leaf_near = (WindMesh(families) for _ in range(3))
    charts = [WindMesh(families) for _ in lods]
    assembly = []
    leaf_count = 0
    for index, axis in enumerate([*levels[5], *fruit]):
        is_detail = axis.name.startswith(("Fruitlet", "FruitSprig"))
        mesh_leaves = detailed_shoot(axis, index)
        count = rng.randint(6, 9) if is_detail else rng.randint(4, 7)
        if mesh_leaves:
            for a, b, ahead, across, length, variant in arrangement(axis, rng, count):
                blade(blade_mesh, b, ahead, across, length, variant, axis, detail=is_detail)
                petiole(stems, a, b, 0.00062 if is_detail else 0.00040, axis)
                if is_detail:
                    assembly.append((b, ahead, across, length, variant))
                    blade(leaf_near, b, ahead, across, length, variant, axis)
                leaf_count += 1
            for mesh in (blade_mesh, stems, leaf_near):
                mesh.tag(axis)
        if is_detail:
            continue
        reach = axis.lengths[-1]
        span = reach * 0.92 + 0.077
        blade_length = reach * 1.27 + 0.072
        tile = 10 + index % 4
        roll = rng.uniform(-0.84, 0.89)
        if not mesh_leaves or axis.points[-1].z > 8:
            card(charts[0], axis, span, blade_length, tile, roll)
        if index % 5 != 1:
            card(charts[1], axis, span * 1.08, blade_length * 1.04, tile, roll)
        if index % 3 == 0:
            card(charts[2], axis, span * 1.30, blade_length * 1.24, tile, roll)
        if index % 3 != 1:
            roll += 0.89 if roll < 0.15 else -0.86
            tile = 10 + (index + 1) % 4
            card(charts[0], axis, span * 0.91, blade_length * 0.82, tile, roll, 0.33)
            if index % 4 != 3:
                card(charts[1], axis, span * 0.96, blade_length * 0.93, tile, roll, 0.31)
            if index % 3 == 2:
                card(charts[2], axis, span * 1.24, blade_length * 1.20, tile, roll, 0.29)
        for chart in charts:
            chart.tag(axis)
    leaves = blade_mesh.object("CorkOak_Leaves_LOD0", [materials["leaf"]], lods[0])
    leaves["limb_count"] = leaf_count
    stems.object("CorkOak_Petioles_LOD0", [materials["twig"]], lods[0])
    leaf_near.object("CorkOak_LeavesNear_LOD1", [materials["leaf"]], lods[1])
    for i, data in enumerate(charts):
        data.object(f"CorkOak_Sprays_LOD{i}", [materials["spray"]], lods[i])
    return assembly


def leaf_source(owner, review, assembly, materials, reference):
    # This editable group uses an explicit leaf index, position, rotation and length per point.
    for variant in range(VARIANTS):
        data = MeshData()
        blade(data, Vector(), Vector((0, 1, 0)), Vector((1, 0, 0)), 1, variant, reference, detail=True)
        data.object(f"Leaf_{variant + 1:02d}", [materials["leaf"]], owner)
    owner.hide_render = True
    owner.hide_viewport = True
    points = bpy.data.meshes.new("Fruit shoot leaf positions")
    points.from_pydata([a[0] for a in assembly], [], [])
    cloud = bpy.data.objects.new("Fruit shoot · editable leaf instances", points)
    review.objects.link(cloud)
    for name, kind, key in (("LeafIndex", "INT", 4), ("BladeLength", "FLOAT", 3), ("BladeEuler", "FLOAT_VECTOR", None)):
        attribute = points.attributes.new(name, kind, "POINT")
        for i, pose in enumerate(assembly):
            if key is not None:
                attribute.data[i].value = pose[key]
            else:
                _, forward, across, _, _ = pose
                attribute.data[i].vector = Matrix((across, forward, across.cross(forward))).transposed().to_euler()

    tree = bpy.data.node_groups.new("Quercus suber · editable leaf placements", "GeometryNodeTree")
    tree.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    tree.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    nodes, links = tree.nodes, tree.links
    inputs, output = nodes.new("NodeGroupInput"), nodes.new("NodeGroupOutput")
    collection_info = nodes.new("GeometryNodeCollectionInfo")
    collection_info.inputs["Collection"].default_value = owner
    collection_info.inputs["Separate Children"].default_value = True
    collection_info.inputs["Reset Children"].default_value = True
    instance = nodes.new("GeometryNodeInstanceOnPoints")
    instance.inputs["Pick Instance"].default_value = True
    links.new(inputs.outputs["Geometry"], instance.inputs["Points"])
    links.new(collection_info.outputs["Instances"], instance.inputs["Instance"])
    for field, kind, socket in (("LeafIndex", "INT", "Instance Index"), ("BladeLength", "FLOAT", "Scale"),
                                ("BladeEuler", "FLOAT_VECTOR", "Rotation")):
        attr = nodes.new("GeometryNodeInputNamedAttribute")
        attr.data_type = kind
        attr.inputs["Name"].default_value = field
        if field == "BladeEuler":
            convert = nodes.new("FunctionNodeEulerToRotation")
            links.new(attr.outputs["Attribute"], convert.inputs["Euler"])
            links.new(convert.outputs["Rotation"], instance.inputs[socket])
        else:
            links.new(attr.outputs["Attribute"], instance.inputs[socket])
    links.new(instance.outputs["Instances"], output.inputs["Geometry"])
    cloud.modifiers.new("Editable leaf placements", "NODES").node_group = tree
    cloud.hide_render = True
    cloud.hide_set(True)
