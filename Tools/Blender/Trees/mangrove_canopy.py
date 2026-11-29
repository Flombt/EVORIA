"""Apical fans, paired leaves and editable foliage modules."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

from mangrove_growth import MangroveMesh, fit_crown
from mangrove_materials import LEAVES, atlas_uv, blade_width, leaf_uv
from oak_geometry import Axis, UP, frame


@dataclass
class Blade:
    p: Vector
    forward: Vector
    across: Vector
    length: float
    width: float
    variant: int
    curl: float
    phase: float


@dataclass
class Shoot:
    axis: Axis
    family: int
    blades: list
    axil: Vector
    stipule: bool
    card: int


def lateral_axis(parent, fraction, length, azimuth, profile, rng, name, order):
    start, tangent, radius = parent.at(fraction)
    a, b = frame(tangent)
    growth = (math.cos(azimuth) * a + math.sin(azimuth) * b)
    heading = (tangent * rng.uniform(0.60, 0.89) + growth * 0.77 + UP * rng.uniform(0.16, 0.55)).normalized()
    end = fit_crown(start + heading * length, profile)
    drift = growth.cross(tangent) * (length * rng.uniform(-0.18, 0.18))
    elbow = start.lerp(end, 0.49) + drift
    size = min(0.016, radius * rng.uniform(0.35, 0.54))
    guides = [(*start, size), (*elbow, size * 0.63), (*end, max(0.00082, size * 0.27))]
    return Axis.make(name, order, guides, phase=(parent.phase * 0.73 + rng.random() * 0.27) % 1)


def make_blades(axis, rng, pairs):
    leaves = []
    azimuth = rng.uniform(-0.5, 0.5)
    for index in range(pairs):
        f = 0.28 + (0.68 * index + rng.uniform(0.02, 0.21)) / max(1, pairs-1)
        position, tangent, _ = axis.at(f)
        horizontal = tangent.cross(UP).normalized()
        if horizontal.length < 0.0001:
            horizontal = frame(tangent)[0]
        plane_angle = azimuth + index * (math.pi / 2) + rng.uniform(-0.16, 0.16)
        radial = Quaternion(tangent, plane_angle) @ horizontal
        for sign in (-1, 1):
            petiole = (sign * radial + tangent * rng.uniform(0.21, 0.59)).normalized()
            # Most laminas expose the adaxial face upward, with occasional steep young leaves.
            heading = (petiole + UP * rng.uniform(-0.16, 0.59)).normalized()
            if heading.z < -0.68:
                heading = (heading + UP * 0.46).normalized()
            across = heading.cross(UP).normalized()
            across = Quaternion(heading, rng.uniform(-0.55, 0.55)) @ across
            variant = rng.choices(range(5), weights=(36, 23, 23, 13 if index == pairs-1 else 6, 3))[0]
            length, width = LEAVES[variant][1:3]
            length *= rng.uniform(0.82, 1.18)
            width *= rng.uniform(0.88, 1.13)
            base = position + petiole * rng.uniform(0.011, 0.022)
            blade = Blade(base, heading, across, length, width, variant, rng.uniform(-0.20, 0.21), axis.phase)
            leaves.append((position, blade))
    return leaves


def grow_shoots(profile, fans, parents):
    rng = random.Random(profile["seed"] + 41)
    branches, shoots = [], []
    for family, fan in fans:
        count = rng.randint(5, 7)
        phase = rng.uniform(-0.7, 0.7)
        for row in range(count):
            f = 0.20 + (row + rng.uniform(0.16, 0.7)) * (0.76 / count)
            length = rng.uniform(0.37, 0.91) * (0.89 + 0.19 * fan.phase)
            name = f"{fan.name}.{row:02d}"
            tertiary = lateral_axis(fan, f, length, phase + row * math.pi * 0.78, profile, rng, name, 3)
            parents[name] = fan.name
            branches.append((family, tertiary))
            count_shoots = rng.randint(4, 5)
            turn = rng.uniform(0, math.tau)
            for col in range(count_shoots):
                f = 0.30 + 0.69 * (col + rng.uniform(0.19, 0.95)) / count_shoots
                length = rng.uniform(0.177, 0.365)
                name = f"{tertiary.name}.{col:02d}"
                shoot = lateral_axis(tertiary, f, length, turn + col * 2.39, profile, rng, name, 4)
                parents[name] = tertiary.name
                blades = make_blades(shoot, rng, rng.choices((3, 4, 5), (47, 44, 9))[0])
                axil = blades[1][0]
                shoots.append(Shoot(shoot, family, blades, axil, rng.random() < 0.31, rng.randrange(4)))
    return branches, shoots


def blade_shape(data, blade, family, detail):
    if detail == 2:
        rows = (0.0, 0.066, 0.166, 0.295, 0.432, 0.576, 0.719, 0.842, 0.931, 0.977, 1.0)
        across = (-1, -0.53, 0, 0.53, 1)
    elif detail == 1:
        rows = (0.0, 0.143, 0.36, 0.59, 0.80, 0.933, 1.0)
        across = (-1, 0, 1)
    else:
        rows = (0.0, 0.32, 0.70, 1.0)
        across = (-1, 0, 1)
    rail = len(across)
    up = blade.across.cross(blade.forward)
    normal_offset = 0.00020 if detail else 0.00013
    start_column, end_column = [], []
    for lower in (False, True):
        segments = []
        for row, t in enumerate(rows):
            tips = (0,) if row in (0, len(rows)-1) else across
            layer = []
            for s in tips:
                width = float(blade_width(t, blade.variant))
                shift = 0.032 * math.sin(2.6 * t + blade.variant * 1.61) * math.sin(math.pi * t)
                u = s * width + shift
                theta = t * math.pi
                roll = math.sin(theta) * (0.057 * s**2 + 0.027 * s * math.sin(4 * t + blade.phase * 6))
                arch = 0.066 * math.sin(theta * 0.94) + blade.curl * t**2 - roll
                vein = math.sin(theta) * (1 - abs(s)) * 0.009 if detail else 0
                w = (arch + vein) * blade.length + (-normal_offset if lower else normal_offset)
                p = blade.p + blade.forward * (t * blade.length) + blade.across * (u * blade.width * 0.5) + w * up
                index = len(data.vertices)
                data.point(p, family, 5, blade.phase, 0.36 + 0.62 * t)
                layer.append((index, leaf_uv(u, t, blade.variant + (5 if lower else 0))))
            segments.append(layer)
        start_column.append([layer[0] for layer in segments])
        end_column.append([layer[-1] for layer in segments])
        for near, far in zip(segments, segments[1:]):
            for col in range(rail - 1):
                if len(near) == 1:
                    face = (near[0], far[col+1], far[col])
                elif len(far) == 1:
                    face = (near[col], near[col+1], far[0])
                else:
                    face = (near[col], near[col+1], far[col+1], far[col])
                if lower:
                    face = face[::-1]
                data.face(tuple(index for index, _ in face), tuple(uv for _, uv in face))
    if detail == 2:
        for rim in (start_column, end_column):
            for a, b, c, d in zip(rim[0], rim[0][1:], rim[1][1:], rim[1]):
                face = (a, b, c, d) if rim is start_column else (d, c, b, a)
                u, v = a[1]
                # Leave tangent room for the narrow cross-section.
                data.face(tuple(item[0] for item in face),
                          ((u, v), (u, b[1][1]), (u+0.0018, b[1][1]), (u+0.0018, v)))


def organ_tube(data, points, radii, sides, cell, family, phase, order=4):
    """Open-ended sweep. Fittings and neighboring tissues cover the ends."""
    start = len(data.vertices)
    last_right = None
    last = len(points) - 1
    for row, (p, radius) in enumerate(zip(points, radii)):
        tangent = (points[min(row+1, last)] - points[max(row-1, 0)]).normalized()
        right = frame(tangent)[0] if last_right is None else (last_right - tangent * last_right.dot(tangent)).normalized()
        up = tangent.cross(right)
        last_right = right
        for col in range(sides):
            angle = math.tau * col / sides
            scale = (1 + 0.045 * math.cos(angle * 3 + phase * 6 + row * 0.32))
            radial = (right * math.cos(angle) + up * math.sin(angle)) * (radius * scale)
            data.point(p + radial, family, order, phase, 0.28)
    for row in range(last):
        for col in range(sides):
            base = start + row * sides
            b = (col + 1) % sides
            uv = ((col / sides, row / last), ((col + 1) / sides, row / last),
                  ((col + 1) / sides, (row+1) / last), (col / sides, (row+1) / last))
            data.face((base + col, base + b, base + sides + b, base + sides + col),
                      tuple(atlas_uv(uv0, cell, 3) for uv0 in uv))


def wood_tube(data, axis, family, sides, skip=1, cell=0):
    rows = list(range(0, len(axis.points)-1, skip)) + [len(axis.points)-1]
    organ_tube(data, [axis.points[i] for i in rows], [axis.radii[i] for i in rows],
               sides, cell, family, axis.phase, axis.order)


def stipule(data, shoot, sides):
    point, forward, _ = shoot.axis.at(0.99)
    side = frame(forward)[0]
    span = 0.029 + shoot.axis.phase * 0.019
    end = point + (forward + side * 0.18) * span
    middle = point.lerp(end, 0.42) - 0.002 * side
    organ_tube(data, [point, middle, point.lerp(end, 0.78), end], [0.0022, 0.00315, 0.0019, 0.00017],
               sides, 1, shoot.family, shoot.axis.phase)


def spray_card(data, shoot):
    root, forward, _ = shoot.axis.at(0.08)
    distal, tangent, _ = shoot.axis.at(0.99)
    chord = (distal-root).normalized()
    top = root + chord * ((distal-root).length + 0.097)
    roll = (shoot.card - 1.5) * 0.31 + shoot.axis.phase * 0.25
    cross = Quaternion(chord, roll) @ chord.cross(UP).normalized()
    if cross.length < 0.02:
        cross = frame(tangent)[0]
    normal = cross.cross(chord)
    half_width = (0.114 + (distal-root).length * 0.074) * (1 + 0.16 * shoot.axis.phase)
    rows = ((0.09, 0.25), (0.30, 0.88), (0.54, 1), (0.78, 0.96), (0.98, 0.63))
    base = len(data.vertices)
    for t, taper in rows:
        line = root.lerp(top, t) + normal * (0.025 * math.sin(t * math.pi))
        for across in (-taper, 0.0, taper):
            relief = normal * abs(across) * (-0.018 + 0.004 * t)
            data.point(line + cross * (across * half_width) + relief, shoot.family, 5, shoot.axis.phase, t)
    for row, (near, far) in enumerate(zip(rows, rows[1:])):
        for col in (0, 1):
            a = base + row * 3 + col
            u0, u1 = (0, 1) if col == 1 else (-1, 0)
            uv = ((u0 * near[1], near[0]), (u1 * near[1], near[0]),
                  (u1 * far[1], far[0]), (u0 * far[1], far[0]))
            data.face((a, a+1, a+4, a+3), tuple(leaf_uv(x, y, 10 + shoot.card) for x, y in uv))


def build_canopy(fans, branches, shoots, lod_collections, mats, seed):
    rng = random.Random(seed + 77)
    cuts = [rng.random() for _ in shoots]
    parts = []
    for level, destination in enumerate(lod_collections):
        leaves = [MangroveMesh() for _ in range(4 if level == 0 else 2 if level == 1 else 1)]
        twigs = MangroveMesh()
        for family, axis in fans + branches:
            if level == 2 and axis.order == 3 and axis.radii[0] < 0.002:
                continue
            wood_tube(twigs, axis, family, 8 if level == 0 else 6 if level == 1 else 5, skip=1 if not level else 2)
        for index, shoot in enumerate(shoots):
            retain = cuts[index] < (1 if level == 0 else 0.90 if level == 1 else 0.85)
            if not retain:
                continue
            leaf_data = leaves[shoot.family % len(leaves)]
            if level == 2:
                spray_card(leaf_data, shoot)
                continue
            wood_tube(twigs, shoot.axis, shoot.family, 5 if level == 0 else 4, 1 if level == 0 else 2)
            if shoot.stipule and level == 0:
                stipule(twigs, shoot, 6)
            for pair, (seat, blade) in enumerate(shoot.blades):
                detail = 0 if level == 1 else 2 if blade.p.z < 6.76 else 1
                blade_shape(leaf_data, blade, shoot.family, detail)
                if level == 0 and blade.p.z < 7.65:
                    bend = seat.lerp(blade.p, 0.56) - UP * 0.0019
                    organ_tube(twigs, [seat, bend, blade.p], [0.00130, 0.00093, 0.00080],
                               5 if detail == 2 else 4, 0, shoot.family, blade.phase)
                elif level == 0 or (pair % 2 == 0 and blade.p.z < 8.0):
                    organ_tube(twigs, [seat, blade.p], [0.00125, 0.00082], 3, 0, shoot.family, blade.phase)
        parts.append(twigs.object(f"Twigs_LOD{level}", [mats["organ"]], destination))
        for sector, mesh in enumerate(leaves):
            label = "Sprays" if level == 2 else "Blades"
            parts.append(mesh.object(f"{label}_{sector}_LOD{level}", [mats["spray" if level == 2 else "leaf"]], destination))
    return parts


def editable_instances(shoots, owner, material):
    """Store the placement points and five unmerged meshes alongside the evaluated LODs."""
    prototypes = bpy.data.collections.new("INSTANCE_LIMBS")
    owner.children.link(prototypes)
    for i, (label, length, width, _) in enumerate(LEAVES):
        data = MangroveMesh()
        blade_shape(data, Blade(Vector((0, 0, 0)), Vector((0, 1, 0)), Vector((1, 0, 0)), length, width, i, 0.0, 0.3), 0, 2)
        data.object(f"Leaf_{i:02d}_{label}", [material], prototypes)
    positions, rotations, scales, variants = [], [], [], []
    for shoot in shoots:
        for _, blade in shoot.blades:
            positions.append(blade.p)
            basis = Matrix((blade.across, blade.forward, blade.across.cross(blade.forward))).transposed()
            rotations.append(tuple(basis.to_euler()))
            _, length, width, _ = LEAVES[blade.variant]
            scales.append((blade.width / width, blade.length / length, blade.length / length))
            variants.append(blade.variant)
    data = bpy.data.meshes.new("Rhizophora_LeafPlacement")
    data.from_pydata(positions, [], [])
    for name, dtype, values in (("rm_rotation", "FLOAT_VECTOR", rotations),
                                ("rm_scale", "FLOAT_VECTOR", scales), ("rm_variant", "INT", variants)):
        channel = data.attributes.new(name, dtype, "POINT")
        channel.data.foreach_set("value" if dtype == "INT" else "vector", np.asarray(values, dtype=np.int32 if dtype == "INT" else np.float32).ravel())
    cloud = bpy.data.objects.new(data.name, data)
    owner.objects.link(cloud)
    group = bpy.data.node_groups.new("Rhizophora Leaf Instances", "GeometryNodeTree")
    group.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    group.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    geometry = group.nodes.new("NodeGroupInput")
    collection = group.nodes.new("GeometryNodeCollectionInfo")
    collection.inputs["Collection"].default_value = prototypes
    collection.inputs["Separate Children"].default_value = True
    collection.inputs["Reset Children"].default_value = True
    scatter = group.nodes.new("GeometryNodeInstanceOnPoints")
    scatter.inputs["Pick Instance"].default_value = True
    output = group.nodes.new("NodeGroupOutput")
    for node, pos in ((geometry, (-500, 195)), (collection, (-500, 0)), (scatter, (20, 130)), (output, (300, 130))):
        node.location = pos
    group.links.new(geometry.outputs["Geometry"], scatter.inputs["Points"])
    group.links.new(collection.outputs["Instances"], scatter.inputs["Instance"])
    for i, (name, dtype, input_name) in enumerate((("rm_variant", "INT", "Instance Index"),
                                                   ("rm_rotation", "FLOAT_VECTOR", "Rotation"),
                                                   ("rm_scale", "FLOAT_VECTOR", "Scale"))):
        node = group.nodes.new("GeometryNodeInputNamedAttribute")
        node.data_type = dtype
        node.inputs["Name"].default_value = name
        node.location = (-500, -230 - 170*i)
        group.links.new(node.outputs["Attribute"], scatter.inputs[input_name])
    group.links.new(scatter.outputs["Instances"], output.inputs["Geometry"])
    cloud.modifiers.new("Edit point-level foliage", "NODES").node_group = group
    prototypes.hide_render = True
    return cloud
