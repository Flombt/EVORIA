"""Alternate leaves on chestnut shoots, geometry for three LODs and editable instances."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

from chestnut_growth import ChestnutMesh
from chestnut_materials import edge, leaf_uv, width
from oak_geometry import UP, frame


EDGES = {(variant, sign): tuple(edge(variant, sign)) for variant in range(4) for sign in (-1, 1)}


@dataclass
class Leaf:
    position: Vector
    rotation: Quaternion
    length: float
    variant: int
    family: int
    phase: float
    choice: float


def phyllotaxis(shoots, families, profile):
    rng = random.Random(profile["seed"] + 953)
    leaves = []
    for shoot in shoots:
        family = families[shoot.name][1]
        length = shoot.lengths[-1]
        count = max(5, min(10, round(length / 0.067)))
        fold = rng.choice((-1, 1))
        posture = rng.uniform(-0.60, 0.52)
        shade = rng.random()
        for i in range(count):
            t = 0.17 + 0.807 * (i + rng.uniform(0.17, 0.80)) / count
            point, tangent, _ = shoot.at(t)
            across, over = frame(tangent)
            side = across * fold * (-1)**i
            turn = posture + rng.uniform(-0.43, 0.52)
            heading = (tangent * rng.uniform(0.31, 0.60) + side * math.cos(turn) + over * math.sin(turn)
                       + UP * rng.uniform(-0.42, 0.18)).normalized()
            blade_side = heading.cross(UP)
            if blade_side.length_squared < 0.003:
                blade_side = frame(heading)[0]
            blade_side.normalize()
            blade_side.rotate(Quaternion(heading, rng.uniform(-0.82, 0.83)))
            blade_up = blade_side.cross(heading).normalized()
            orientation = Matrix((blade_side, heading, blade_up)).transposed().to_quaternion()
            if shade > 0.76:
                variant = rng.choice((2, 3, 3))
            else:
                variant = rng.choice((0, 1, 1, 2, 3))
            size = profile["canopy"]["leaf_lengths"][variant] * rng.uniform(0.90, 1.08)
            size *= 0.91 + 0.09 * math.sin(math.pi * (0.16 + 0.72 * (1 - t)))
            leaves.append(Leaf(point, orientation, size, variant, family, shoot.phase, rng.random()))
    return leaves


def blade_position(s, t, ratio, variant):
    crown = 0.014 * math.sin(math.pi * t) + (0.036 + variant * 0.007) * t - (0.11 + variant * 0.017) * t**2
    gutter = -0.075 * abs(s)**1.40 * math.sin(math.pi * t)**0.44
    waves = 0.014 * s * math.sin(t * 19.8 + variant) + 0.005 * s**2 * math.sin(t * 71.2)
    return Vector((s * ratio * 0.5 + 0.020 * t * math.sin(3.3 * t + variant), 0.070 + t, crown + gutter + waves))


def leaf_geometry(data, leaf, ratios, resolution, enlargement=1.0, with_petiole=True):
    variant = leaf.variant
    ratio = ratios[variant]
    coords = {}
    def position(s, t):
        return leaf.position + leaf.rotation @ (blade_position(s, t, ratio, variant) * leaf.length * enlargement)

    def create(s, t):
        index = data.point(position(s, t), leaf.family, 5, leaf.phase, 0.30 + 0.68 * t)
        coords[index] = leaf_uv(s, t, variant)
        return index

    if resolution == 0:
        center_steps = (0, 0.12, 0.23, 0.38, 0.54, 0.69, 0.85, 1)
    elif resolution == 1:
        center_steps = (0, 0.19, 0.45, 0.73, 1)
    else:
        center_steps = (0, 0.41, 1)
    center = [create(0, t) for t in center_steps]
    for side in (-1, 1):
        if resolution == 0:
            band = EDGES[variant, side][1:-1]
        else:
            steps = (0.052, 0.185, 0.34, 0.55, 0.75, 0.90, 0.965) if resolution == 1 else (0.13, 0.44, 0.79, 0.935)
            band = [(t, width(t, variant, side) * 1.16 + 0.087) for t in steps]
        t_edge = (0, *(t for t, _ in band), 1)
        rim = [center[0], *(create(side * w, t) for t, w in band), center[-1]]
        a = b = 0
        while a < len(center) - 1 or b < len(rim) - 1:
            if b + 1 < len(rim) and (a + 1 == len(center) or t_edge[b+1] < center_steps[a+1]):
                tri = (center[a], rim[b], rim[b+1])
                b += 1
            else:
                tri = (center[a], rim[b], center[a+1])
                a += 1
            if len(set(tri)) == 3:
                if side < 0:
                    tri = tri[::-1]
                data.face(tri, [coords[index] for index in tri])

    if with_petiole:
        stem_end = position(0, 0.028)
        radius = leaf.length * 0.0063
        edge_x = leaf.rotation @ Vector((radius, 0, 0))
        edge_z = leaf.rotation @ Vector((0, 0, radius))
        first = len(data.vertices)
        for p in (leaf.position, stem_end):
            for offset in (edge_x, edge_z, -edge_x, -edge_z):
                data.point(p + offset, leaf.family, 5, leaf.phase, 0.18)
        for i in range(4):
            j = (i + 1) % 4
            data.face((first + j, first + i, first + 4 + i, first + 4 + j),
                      [leaf_uv(0.009, 0.065, variant), leaf_uv(0, 0.065, variant),
                       leaf_uv(0, 0.115, variant), leaf_uv(0.009, 0.115, variant)])


def build_canopy(leaves, ratios, groups, material):
    result = []
    grouped = {}
    for leaf in leaves:
        grouped.setdefault(leaf.family, []).append(leaf)
    for level, owner in enumerate(groups):
        batches = grouped.items() if level == 0 else ((0, leaves),)
        limit = (1450, 4300, 7500)[level]
        for family, members in batches:
            # Keep each mesh's upload buffer small, including on the most heavily foliated bough.
            for part, begin in enumerate(range(0, len(members), limit)):
                data = ChestnutMesh()
                for leaf in members[begin:begin + limit]:
                    if level == 0:
                        resolution = 0 if leaf.position.z < 9.6 or leaf.choice < 0.053 else 1 if leaf.choice < 0.49 else 2
                        leaf_geometry(data, leaf, ratios, resolution, with_petiole=leaf.position.z < 11.3 or leaf.choice < 0.10)
                    elif level == 1 and leaf.choice < 0.67:
                        leaf_geometry(data, leaf, ratios, 2, enlargement=1.20, with_petiole=False)
                    elif level == 2 and leaf.choice < 0.31:
                        leaf_geometry(data, leaf, ratios, 2, enlargement=1.61, with_petiole=False)
                if data.faces:
                    result.append(data.object(f"Chestnut_Leaf_{family:02d}_{part}_LOD{level}", [material], owner))
    return result


def source_instances(leaves, ratios, group, material):
    library = bpy.data.collections.new("Chestnut instance prototypes")
    library.use_fake_user = True
    for variant in range(4):
        data = ChestnutMesh()
        sample = Leaf(Vector((0, 0, 0)), Quaternion(), 1.0, variant, -1, 0.0, 0.0)
        leaf_geometry(data, sample, ratios, 0)
        obj = data.object(f"ChestnutBlade_{variant+1:02d}", [material], library)
        obj.asset_mark()

    cloud = bpy.data.meshes.new("Chestnut editable leaf placement")
    cloud.from_pydata([leaf.position for leaf in leaves], [], [])
    eulers = np.asarray([tuple(leaf.rotation.to_euler()) for leaf in leaves], dtype=np.float32)
    variant = np.asarray([leaf.variant for leaf in leaves], dtype=np.int32)
    scales = np.asarray([(leaf.length,) * 3 for leaf in leaves], dtype=np.float32)
    for name, kind, key, values in (("LeafEuler", "FLOAT_VECTOR", "vector", eulers),
                                    ("LeafScale", "FLOAT_VECTOR", "vector", scales),
                                    ("LeafVariant", "INT", "value", variant)):
        attribute = cloud.attributes.new(name, kind, "POINT")
        attribute.data.foreach_set(key, values.ravel())
    obj = bpy.data.objects.new("Chestnut live leaf distribution", cloud)
    group.objects.link(obj)
    tree = bpy.data.node_groups.new("Chestnut botanical leaf instances", "GeometryNodeTree")
    tree.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    tree.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    instance = tree.nodes.new("GeometryNodeInstanceOnPoints")
    instance.inputs["Pick Instance"].default_value = True
    library_node = tree.nodes.new("GeometryNodeCollectionInfo")
    library_node.inputs["Collection"].default_value = library
    library_node.inputs["Separate Children"].default_value = True
    library_node.inputs["Reset Children"].default_value = True
    library_node.location = (-430, 20)
    ingress = tree.nodes.new("NodeGroupInput")
    ingress.location = (-430, 190)
    output = tree.nodes.new("NodeGroupOutput")
    output.location = (265, 40)
    rotation = tree.nodes.new("FunctionNodeEulerToRotation")
    rotation.location = (-190, -130)
    tree.links.new(ingress.outputs["Geometry"], instance.inputs["Points"])
    tree.links.new(library_node.outputs["Instances"], instance.inputs["Instance"])
    tree.links.new(rotation.outputs["Rotation"], instance.inputs["Rotation"])
    tree.links.new(instance.outputs["Instances"], output.inputs["Geometry"])
    for index, (name, kind, socket) in enumerate((("LeafEuler", "FLOAT_VECTOR", rotation.inputs["Euler"]),
                                                   ("LeafScale", "FLOAT_VECTOR", instance.inputs["Scale"]),
                                                   ("LeafVariant", "INT", instance.inputs["Instance Index"]))):
        attribute = tree.nodes.new("GeometryNodeInputNamedAttribute")
        attribute.data_type = kind
        attribute.inputs["Name"].default_value = name
        attribute.location = (-700, -180 - 170 * index)
        tree.links.new(attribute.outputs["Attribute"], socket)
    obj.modifiers.new("Live leaf prototypes", "NODES").node_group = tree
    return library
