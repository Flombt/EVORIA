"""Opposite olive leaves, connected current-year shoots and editable study modules."""

import math
import random

import bpy
from mathutils import Matrix, Vector

from oak_geometry import UP, frame
from olive_growth import OliveMesh
from olive_materials import LEAVES, leaf_uv, leaf_width


def blade(data, origin, tangent, across, length, variant, family, phase, lod=0, litter=False, silver=False, study=False):
    _, _, _, curl, _ = LEAVES[variant]
    normal = tangent.cross(across).normalized()
    thickness = 0.00024
    rows = [(0.00, (0,)), (0.20, (-1, 0, 1)), (0.48, (-1, 0, 1)),
            (0.76, (-1, 0, 1)), (1.00, (0,))]
    if lod == 1:
        rows = [(0.00, (0,)), (0.30, (-1, 0, 1)), (0.64, (-1, 0, 1)), (1.00, (0,))]
    elif lod == 2:
        rows = [(0.00, (0,)), (0.51, (-1, 0, 1)), (1.00, (0,))]
    elif study:
        rows = [(0.0, (0,)), *((step / 10, (-1, -0.5, 0, 0.5, 1)) for step in range(1, 10)), (1.0, (0,))]
    for reverse in ((False, True) if lod == 0 else (False,)):
        texture_cell = 10 if litter else variant + (len(LEAVES) if reverse or silver else 0)
        grid = []
        uvs = {}
        for along, columns in rows:
            row = []
            width = float(leaf_width(along, variant))
            lateral = 0.006 * math.sin(1.37 * math.pi * along + variant * 0.52) * math.sin(math.pi * along)
            spine = origin + tangent * (length * along) + across * (length * lateral)
            spine += normal * (length * (0.029 * math.sin(math.pi * along) - curl * along ** 2.5 * 0.31))
            for column in columns:
                point = spine + across * (length * width * column * (1.0 - column * 0.045))
                recurved = width * (0.16 + curl * 0.44) * abs(column) + curl * along ** 1.6 * width * column
                point -= normal * (length * recurved + thickness * reverse)
                index = len(data.vertices)
                row.append(index)
                uvs[index] = leaf_uv(lateral + width * column, along, texture_cell)
                data.point(point, family, 6, phase, along)
            grid.append(row)
        for a, b in zip(grid, grid[1:]):
            if len(a) == 1:
                faces = [(a[0], left, right) for left, right in zip(b, b[1:])]
            elif len(b) == 1:
                faces = [(left, b[0], right) for left, right in zip(a, a[1:])]
            else:
                faces = [(a[i], b[i], b[i + 1], a[i + 1]) for i in range(len(a) - 1)]
            for vertices in faces:
                # Use the same diagonal on both sides of the curved lamina.
                # Independent quad tessellation lets the two surfaces intersect.
                for i in range(1, len(vertices) - 1):
                    face = (vertices[0], vertices[i], vertices[i + 1])
                    if reverse:
                        face = face[::-1]
                    data.face(face, [uvs[index] for index in face])


def stem(data, a, b, radius, family, phase, material=0, sides=5):
    tangent = (b - a).normalized()
    side, up = frame(tangent)
    first = len(data.vertices)
    for point, taper in ((a, 1.0), (b, 0.58)):
        for index in range(sides):
            angle = index * math.tau / sides
            data.point(point + radius * taper * (side * math.cos(angle) + up * math.sin(angle)), family, 5, phase)
    for index in range(sides):
        following = (index + 1) % sides
        data.face((first + index, first + following, first + sides + following, first + sides + index),
                  ((index / sides, 0), ((index + 1) / sides, 0), ((index + 1) / sides, 1), (index / sides, 1)), material)


def shoot_nodes(shoot, seed):
    axis = shoot.axis
    code = seed + sum((index + 11) * ord(char) for index, char in enumerate(axis.name))
    rng = random.Random(code)
    count = max(4, min(8, round(axis.lengths[-1] / rng.uniform(0.043, 0.057))))
    phase = rng.uniform(0, math.tau)
    pairs = []
    for index in range(count):
        f = 0.17 + 0.81 * (index + rng.uniform(0.18, 0.60)) / count
        point, direction, radius = axis.at(f)
        side, up = frame(direction)
        pair_roll = phase + index * math.pi * 0.49 + rng.uniform(-0.27, 0.27)
        lateral = side * math.cos(pair_roll) + up * math.sin(pair_roll)
        pairs.append((point, direction, lateral, radius, f))
    return pairs, rng


def spray(data, origin, forward, width, length, variant, family, phase, rng, lod):
    side, up = frame(forward)
    roll = rng.uniform(-1.08, 1.08)
    side = (side * math.cos(roll) + up * math.sin(roll)).normalized()
    normal = forward.cross(side).normalized()
    tile_u, tile_v = variant % 2 * 0.5, variant // 2 * 0.5
    first = len(data.vertices)
    rows = (((0.035, 0.406), (0.29, 0.34), (0.53, 0.055), (0.76, 0.017), (0.975, 0.145)),
            ((0.035, 0.406), (0.24, 0.21), (0.71, 0.017), (0.975, 0.145)),
            ((0.035, 0.406), (0.50, 0.017), (0.975, 0.054)))[lod]
    uv = []
    for v, inset in rows:
        center = origin + forward * (length * (v - 0.035))
        center += normal * (length * 0.10 * math.sin(v * (math.pi + 0.33)))
        for u in (inset, 0.50, 1.0 - inset):
            point = center + width * (u - 0.5) * side - width * (u - 0.5)**2 * normal * 0.31
            data.point(point, family, 5, phase, v * 0.43)
            uv.append((tile_u + 0.5 * u, tile_v + 0.5 * v))
    for row in range(len(rows) - 1):
        for col in (0, 1):
            start = row * 3 + col
            offsets = (start, start + 3, start + 4, start + 1)
            data.face(tuple(first + i for i in offsets), [uv[i] for i in offsets])


def make_canopy(shoots, levels, materials, seed):
    bins = [(OliveMesh(), OliveMesh(), OliveMesh()) for _ in range(3)]
    counts = [0, 0, 0]
    spray_counts = [0, 0, 0]
    supported = [set() for _ in range(3)]
    for shoot in shoots:
        axis = shoot.axis
        pairs, rng = shoot_nodes(shoot, seed)
        # Stable selection keeps the same shoot and blade positions between LODs.
        sample = rng.random()
        cutoff = 0.11 if axis.name.startswith("HighCrown.") else 0.055
        if sample < cutoff:
            continue
        point, heading, _ = axis.at(0.27)
        high = point.z > 3.60
        point_at_tip = axis.at(0.65)[0]
        for index, (_, _, cards) in enumerate(bins):
            chosen = index == 0 and high or index > 0 and sample > (0.07 if index == 1 else 0.42)
            if not chosen:
                continue
            lift = rng.uniform(0.04, 0.27) if index == 0 else rng.uniform(0.10, 0.36)
            sweep = (heading + UP * lift).normalized()
            width = rng.uniform(0.32, 0.46) * (1.11 if index == 2 else 1.0)
            length = rng.uniform(0.46, 0.60) * (1.15 if index == 2 else 1.0)
            spray(cards, point, sweep, width, length, rng.randrange(4), shoot.family, axis.phase, rng, index)
            spray_counts[index] += 1
            if sample > (0.32 if index == 0 else 0.48):
                side, cross = frame(sweep)
                split = (sweep * 0.68 + side * rng.uniform(-0.75, 0.75) + cross * rng.uniform(-0.51, 0.59)).normalized()
                spray(cards, point_at_tip, split, width * 0.88, length * 0.82, rng.randrange(4), shoot.family, axis.phase, rng, index)
                spray_counts[index] += 1
            supported[index].add(axis.name)
        for pair_index, (point, direction, lateral, radius, f) in enumerate(pairs):
            for sign in (-1, 1):
                outward = lateral * sign
                forward = (outward * rng.uniform(0.78, 1.1) + direction * rng.uniform(0.43, 0.89) + UP * rng.uniform(-0.16, 0.31)).normalized()
                ref = UP.lerp(frame(forward)[0], rng.uniform(0.0, 0.43))
                if rng.random() < 0.14:
                    ref.z -= 0.89
                across = ref.cross(forward).normalized()
                variant = 3 if f > 0.83 and rng.random() < 0.53 else rng.randrange(len(LEAVES))
                length = LEAVES[variant][1] * rng.uniform(0.78, 1.24)
                center = point + outward * radius * 0.36
                tip = center + forward * rng.uniform(0.0035, 0.0078)
                far_side = int(sample * 532) % 2
                keep = (not high or sample > 0.31, sample > (0.66 if high else 0.41) and (pair_index % 3 != 1 or sign > 0),
                        sample > 0.66 and pair_index % 2 == far_side and f > 0.43)
                for lod, (leaves, petioles, _) in enumerate(bins):
                    if not keep[lod]:
                        continue
                    blade(leaves, tip if lod == 0 else center, forward, across, length * (1.06 if lod == 2 else 1),
                          variant, shoot.family, axis.phase, lod, silver=lod > 0 and sample > 0.82)
                    if lod == 0:
                        stem(petioles, center, tip + forward * 0.003, 0.00070, shoot.family, axis.phase, sides=3)
                    counts[lod] += 1
                    supported[lod].add(axis.name)

    result = []
    for index, (leaves, petioles, cards) in enumerate(bins):
        leaf_material = materials["OliveLeaf" if index == 0 else "OliveLeafDistant"]
        result.append(leaves.object(f"Olive_Leaves_LOD{index}", [leaf_material], levels[index]))
        result.append(cards.object(f"Olive_Spray_LOD{index}", [materials["OliveSpray"]], levels[index]))
        if index == 0:
            result.append(petioles.object("Olive_Petioles_LOD0", [materials["OliveYoungWood"]], levels[index]))
    return result, counts, spray_counts, supported


def leaf_library(owner, materials):
    prototypes = bpy.data.collections.new("Olive blade prototypes")
    prototypes.use_fake_user = True
    forward, across = Vector((0, 1, 0)), Vector((-1, 0, 0))
    for variant, (name, length, _, _, _) in enumerate(LEAVES):
        data = OliveMesh()
        blade(data, Vector((0, 0, 0)), forward, across, length, variant, -1, 0.0, study=True)
        leaf = data.object(f"{variant:02}_{name}", [materials["OliveLeaf"]], prototypes)
        leaf.asset_mark()

    # The study shoot uses independent prototype instances. The runtime meshes
    # evaluate the same blade profiles in one draw per tier.
    placer = bpy.data.meshes.new("Decussate leaf landmarks")
    points, rotations, variants = [], [], []
    wood = OliveMesh()
    for index in range(8):
        point = Vector((0.032 * math.sin(index * 0.18), index * 0.039, index * 0.010))
        if index:
            stem(wood, previous, point, 0.0017 * (1 - index * 0.085), -1, 0)
        previous = point
        for sign in (-1, 1):
            twist = index * math.pi * 0.49
            tangent = Vector((sign * 0.86 * math.cos(twist), 0.53, sign * 0.56 * math.sin(twist))).normalized()
            across = UP.cross(tangent).normalized()
            tip = point + tangent * 0.006
            stem(wood, point, tip + tangent * 0.002, 0.0007, -1, 0)
            points.append(tip)
            rotations.append(Matrix((-across, tangent, tangent.cross(across))).transposed().to_euler())
            variants.append((index + (sign == 1) * 2) % len(LEAVES))
    stem_object = wood.object("Study_OppositeShootWood", [materials["OliveYoungWood"]], owner)
    placer.from_pydata(points, [], [])
    placer.attributes.new("LeafProbeRotation", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", [v for r in rotations for v in r])
    placer.attributes.new("LeafProbeVariant", "INT", "POINT").data.foreach_set("value", variants)
    shoot = bpy.data.objects.new("Study_DecussateShoot", placer)
    owner.objects.link(shoot)
    stem_object.parent = shoot
    group = bpy.data.node_groups.new("Olive opposite leaves on editable nodes", "GeometryNodeTree")
    group.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    group.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    nodes, links = group.nodes, group.links
    source = nodes.new("NodeGroupInput")
    source.location = (-540, 140)
    library = nodes.new("GeometryNodeCollectionInfo")
    library.location = (-540, 10)
    library.inputs["Collection"].default_value = prototypes
    library.inputs["Separate Children"].default_value = True
    library.inputs["Reset Children"].default_value = True
    instancing = nodes.new("GeometryNodeInstanceOnPoints")
    instancing.location = (0, 120)
    instancing.inputs["Pick Instance"].default_value = True
    links.new(source.outputs["Geometry"], instancing.inputs["Points"])
    links.new(library.outputs["Instances"], instancing.inputs["Instance"])
    for socket, name, data_type, y in (("Instance Index", "LeafProbeVariant", "INT", -180),
                                       ("Rotation", "LeafProbeRotation", "FLOAT_VECTOR", -360)):
        attribute = nodes.new("GeometryNodeInputNamedAttribute")
        attribute.location = (-270, y)
        attribute.data_type = data_type
        attribute.inputs["Name"].default_value = name
        links.new(attribute.outputs["Attribute"], instancing.inputs[socket])
    output = nodes.new("NodeGroupOutput")
    output.location = (260, 120)
    links.new(instancing.outputs["Instances"], output.inputs["Geometry"])
    modifier = shoot.modifiers.new("Decussate blade variants", "NODES")
    modifier.node_group = group
    return shoot
