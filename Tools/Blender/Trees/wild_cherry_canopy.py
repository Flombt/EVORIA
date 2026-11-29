"""Alternate cherry shoots, serrated leaves and a linked Blender instance library."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Matrix, Vector

from oak_geometry import UP, frame
from wild_cherry_growth import CherryMesh
from wild_cherry_materials import LEAF_SHAPES, leaf_uv, leaf_width


@dataclass
class Leaf:
    anchor: Vector
    neck: Vector
    base: Vector
    forward: Vector
    right: Vector
    normal: Vector
    length: float
    variant: int
    skin: tuple
    phase: float
    selection: float
    bend: float = 1.0


def leaves_on_shoots(profile, levels):
    rng = random.Random(profile['seed'] + 6731)
    foliage = profile['foliage']
    for branch in [*levels[4], *levels[5]]:
        axis = branch.axis
        shoot_length = axis.lengths[-1]
        radial = math.hypot(axis.points[-1].x, axis.points[-1].y)
        light = min(1.0, 0.46 + radial * 0.12 + (axis.points[-1].z - 10) * 0.020)
        density = foliage['selected_shoot_density'] * (0.73 + light * 0.36 + 0.09 * math.sin(axis.phase * 16.5))
        if rng.random() > density:
            continue
        count = rng.randint(*foliage['leaves_per_shoot']) if axis.order == 5 else rng.randint(4, 7)
        count = min(count, max(4, int(shoot_length / 0.016)))
        twist = rng.uniform(0.0, math.tau)
        for n in range(count):
            f = (0.065 if axis.order == 5 else 0.47) + (0.90 if axis.order == 5 else 0.47) * (n + rng.uniform(0.20, 0.85)) / count
            joint, tangent, radius = axis.at(f)
            x, y = frame(tangent)
            angle = twist + n * 2.41 + rng.uniform(-0.32, 0.32)
            sideways = x * math.cos(angle) + y * math.sin(angle)
            outward = (0.92 * sideways + tangent * rng.uniform(0.10, 0.72) + UP * 0.11).normalized()
            neck = joint + outward * rng.uniform(*foliage['petiole_length']) * rng.uniform(0.85, 1.15)
            anchor = joint + sideways * radius * 0.52
            direction = (outward * 0.79 + tangent * rng.uniform(0.21, 0.58) - UP * rng.uniform(-0.33, 0.72)).normalized()
            right = frame(direction)[0]
            normal = right.cross(direction)
            if normal.z < 0:
                right, normal = -right, -normal
            roll = rng.uniform(-0.73, 0.73)
            right = right * math.cos(roll) + normal * math.sin(roll)
            normal = right.cross(direction)
            length = rng.uniform(*foliage['blade_length']) * (1.10 - 0.20 * f) * rng.uniform(0.92, 1.04)
            yield Leaf(anchor, neck, neck, direction, right, normal, length, rng.randrange(len(LEAF_SHAPES)),
                       branch.skin(f * shoot_length), axis.phase, rng.random(), rng.uniform(0.66, 1.38))


def specimen_leaf(base, variant, length=0.112, forward=(0, 1, 0), normal=(0, 0, 1)):
    base, forward, normal = Vector(base), Vector(forward).normalized(), Vector(normal).normalized()
    right = forward.cross(normal).normalized()
    return Leaf(base - forward * 0.029, base, base, forward, right, right.cross(forward), length,
                variant, (('FixedRoot', 1.0),), 0.0, 0.0)


def lamina(data, leaf, detail='game', scale=1.0, material=0):
    sections = {
        'macro': np.linspace(0, 1, 97), 'game': (0, 0.12, 0.29, 0.49, 0.69, 0.84, 0.95, 1),
        'crown': (0, 0.13, 0.33, 0.57, 0.78, 0.94, 1),
        'medium': (0.0, 0.20, 0.53, 0.84, 1.0), 'far': (0.0, 0.29, 0.72, 1.0),
    }[detail]
    length = leaf.length * scale
    base = leaf.base
    rows = []
    for t in sections:
        width, shift = leaf_width(t, leaf.variant, detail == 'macro')
        if t in (0, 1):
            across = (float(shift),)
        else:
            extent = float(width) * (1.23 if detail != 'macro' else 1.005)
            fractions = (-1, -0.54, 0, 0.54, 1) if detail == 'macro' else (-1, 0, 1) if detail == 'game' else (-1, 1)
            across = tuple(float(shift) + extent * k for k in fractions)
        row = []
        for x in across:
            curve = leaf.bend * (0.041 * math.sin(t * math.pi) - 0.112 * t**2.2 - 0.54 * x**2)
            waviness = x * (0.065 * math.sin(13 * t + leaf.variant) + 0.035 * math.cos(23 * t))
            point = base + length * (leaf.forward * t + leaf.right * x + leaf.normal * (curve + waviness))
            row.append((len(data.vertices), leaf_uv(x, t, leaf.variant)))
            data.vertex(point, leaf.skin, leaf.phase, 0.90, min(1.0, 0.18 + t * 0.80), max(0.2, leaf.normal.z))
        rows.append(row)
    for before, after in zip(rows, rows[1:]):
        if len(before) == 1:
            faces = [(before[0], b, a) for a, b in zip(after, after[1:])]
        elif len(after) == 1:
            faces = [(a, b, after[0]) for a, b in zip(before, before[1:])]
        else:
            faces = [(a, b, d, c) for (a, b), (c, d) in zip(zip(before, before[1:]), zip(after, after[1:]))]
        for face in faces:
            data.face(tuple(point[0] for point in face), tuple(point[1] for point in face), material)


def filament(data, points, radii, skin, phase=0, material=0, sides=5):
    offset = len(data.vertices)
    for index, (point, radius) in enumerate(zip(points, radii)):
        tangent = (points[min(index + 1, len(points) - 1)] - points[max(0, index - 1)]).normalized()
        a, b = frame(tangent)
        for k in range(sides):
            angle = k * math.tau / sides
            data.vertex(point + (a * math.cos(angle) + b * math.sin(angle)) * radius, skin, phase, 0.84)
    for row in range(len(points) - 1):
        start = offset + row * sides
        for k in range(sides):
            n = (k + 1) % sides
            data.face((start + k, start + n, start + sides + n, start + sides + k),
                      ((k / sides, 0), ((k + 1) / sides, 0), ((k + 1) / sides, 1), (k / sides, 1)), material)


def ellipsoid(data, base, sizes, skin, phase=0, material=0, segments=12, rings=7, axes=None, lobes=0, dimple=0):
    right, forward, up = axes or (Vector((1, 0, 0)), Vector((0, 1, 0)), UP)
    offset = len(data.vertices)
    data.vertex(base - up * sizes[2] * (1 - dimple), skin, phase, 0.85)
    for row in range(1, rings):
        t = row / rings
        z, radius = -math.cos(math.pi * t), math.sin(math.pi * t)
        z += dimple * math.exp(-math.pow(t / 0.12, 2))
        radius *= 1 - dimple * z * 0.54
        for i in range(segments):
            angle = i * math.tau / segments
            swell = 1 + lobes * math.sin(3 * angle + t)
            point = base + up * (sizes[2] * z) + swell * radius * (
                math.cos(angle) * sizes[0] * right + math.sin(angle) * sizes[1] * forward)
            data.vertex(point, skin, phase, 0.85)
    end = len(data.vertices)
    data.vertex(base + up * sizes[2], skin, phase, 0.85)
    for row in range(rings):
        for i in range(segments):
            a, b = offset + 1 + (row - 1) * segments + i, offset + 1 + (row - 1) * segments + (i + 1) % segments
            if row == 0:
                face = (offset, b + segments, a + segments)
            elif row == rings - 1:
                face = (a, b, end)
            else:
                face = (a, b, b + segments, a + segments)
            u0, u1 = i / segments, (i + 1) / segments
            v0, v1 = row / rings, (row + 1) / rings
            uv = ((u0, v0), (u1, v0), (u1, v1), (u0, v1)) if len(face) == 4 else ((u0, v0), (u1, v0), (u1, v1))
            data.face(face, uv, material)


def petiole(data, leaf, detail=False):
    delta = leaf.neck - leaf.anchor
    middle = leaf.anchor.lerp(leaf.neck, 0.49) + leaf.normal * 0.10 * delta.length
    radius = (0.00095 if detail else 0.00068) * (leaf.length / 0.104)**0.5
    filament(data, (leaf.anchor, middle, leaf.neck + leaf.forward * 0.0006), (radius, 0.73 * radius, 0.42 * radius),
             leaf.skin, leaf.phase, 1, sides=6 if detail else 3)
    if detail:
        for side, offset in ((-1, 0.0044), (1, 0.0061)):
            position = leaf.neck - leaf.forward * offset + leaf.right * (side * 0.00108)
            ellipsoid(data, position, (0.00094, 0.00149, 0.00075), leaf.skin, leaf.phase, 2, segments=8, rings=5,
                      axes=(leaf.right, leaf.forward, leaf.normal))


def runtime_foliage(leaves, level, owner, materials):
    threshold = (1.0, 0.76, 0.44)[level]
    scale = (1.0, 1.15, 1.46)[level]
    detail = ('game', 'medium', 'far')[level]
    blade, petioles = CherryMesh(), CherryMesh()
    for leaf in leaves:
        if leaf.selection >= threshold:
            continue
        lamina(blade, leaf, 'crown' if level == 0 and leaf.base.z > 9.8 else detail, scale)
        if level != 0:
            continue
        if leaf.base.z < 9.1 or leaf.selection < 0.22:
            petiole(petioles, leaf, detail=leaf.base.z < 8.1 and leaf.selection < 0.18)
        else:
            side = leaf.right * 0.00047
            indices = len(petioles.vertices)
            for point in (leaf.anchor - side, leaf.anchor + side, leaf.neck + side * 0.45, leaf.neck - side * 0.45):
                petioles.vertex(point, leaf.skin, leaf.phase, 0.81)
            petioles.face(tuple(range(indices, indices + 4)), ((0, 0), (1, 0), (1, 1), (0, 1)), 1)
    result = [(blade.object(f'Cherry_LOD{level}_Foliage', [materials['Leaf']], owner), blade.weights)]
    if petioles.vertices:
        result.append((petioles.object(f'Cherry_LOD{level}_Petiole', [materials['Leaf'], materials['Stem'], materials['Gland']], owner), petioles.weights))
    return result


def editable_instances(leaves, owner, library, material):
    for variant in range(len(LEAF_SHAPES)):
        data = CherryMesh()
        lamina(data, specimen_leaf((0, 0, 0), variant, length=1.0), 'macro')
        module = data.object(f'Cherry leaf {variant + 1}', [material], library)
        module.asset_mark()
        module.asset_data.description = 'Prunus avium. Normalized serrated blade with dedicated UV chart.'
    cloud = bpy.data.meshes.new('Branch-attached leaf attachment data')
    cloud.from_pydata([leaf.base for leaf in leaves], [], [])
    rotations = []
    for leaf in leaves:
        rotation = Matrix((leaf.right, leaf.forward, leaf.normal)).transposed().to_euler()
        rotations.extend(rotation)
    attrs = [
        ('LeafVariant', 'INT', 'value', np.asarray([leaf.variant for leaf in leaves], np.int32)),
        ('LeafRotation', 'FLOAT_VECTOR', 'vector', np.asarray(rotations, np.float32)),
        ('LeafScale', 'FLOAT_VECTOR', 'vector', np.asarray([(leaf.length,) * 3 for leaf in leaves], np.float32).ravel()),
    ]
    for name, kind, property_name, values in attrs:
        cloud.attributes.new(name, kind, 'POINT').data.foreach_set(property_name, values)
    source = bpy.data.objects.new('Cherry canopy instance points', cloud)
    owner.objects.link(source)
    tree = bpy.data.node_groups.new('Prunus avium – editable canopy instances', 'GeometryNodeTree')
    for side in ('INPUT', 'OUTPUT'):
        tree.interface.new_socket(name='Geometry', in_out=side, socket_type='NodeSocketGeometry')
    nodes, links = tree.nodes, tree.links
    inp = nodes.new('NodeGroupInput')
    out = nodes.new('NodeGroupOutput')
    inst = nodes.new('GeometryNodeInstanceOnPoints')
    inst.inputs['Pick Instance'].default_value = True
    prototypes = nodes.new('GeometryNodeCollectionInfo')
    prototypes.inputs['Collection'].default_value = library
    prototypes.inputs['Separate Children'].default_value = True
    prototypes.inputs['Reset Children'].default_value = True
    inp.location, out.location, inst.location, prototypes.location = (-430, 260), (300, 180), (70, 210), (-430, 50)
    links.new(inp.outputs['Geometry'], inst.inputs['Points'])
    links.new(prototypes.outputs['Instances'], inst.inputs['Instance'])
    for i, (name, kind, slot) in enumerate((('LeafVariant', 'INT', 'Instance Index'),
                                              ('LeafRotation', 'FLOAT_VECTOR', 'Rotation'),
                                              ('LeafScale', 'FLOAT_VECTOR', 'Scale'))):
        attribute = nodes.new('GeometryNodeInputNamedAttribute')
        attribute.data_type = kind
        attribute.inputs['Name'].default_value = name
        attribute.location = (-430, -140 - i * 146)
        links.new(attribute.outputs['Attribute'], inst.inputs[slot])
    links.new(inst.outputs['Instances'], out.inputs['Geometry'])
    source.modifiers.new('Instance five editable leaves on their shoot attachments', 'NODES').node_group = tree
    return source
