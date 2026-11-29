"""Alternate leaves and progressively reduced foliage on real birch branchlets."""

from dataclasses import dataclass
import math
import random

import bpy
from mathutils import Matrix, Vector

from beech_growth import BeechMesh
from birch_surfaces import LEAF_COLUMNS, LEAF_VARIANTS, leaf_uv, leaf_width
from oak_geometry import UP


@dataclass
class LeafPose:
    root: Vector
    along: Vector
    across: Vector
    length: float
    petiole: float
    twist: float
    roll: float
    variant: int
    phase: float

    @property
    def normal(self):
        return self.across.cross(self.along).normalized()


def sample_leaves(axis, seed):
    rng = random.Random(f"{seed}:{axis.name}")
    leaves = []
    count = min(13, max(4, round(axis.lengths[-1] / rng.uniform(0.028, 0.046))))
    flip = rng.choice((-1, 1))
    for i in range(count):
        t = (i + rng.uniform(0.38, 0.88)) / count
        point, local, _ = axis.at(0.14 + 0.81 * t)
        azimuth = Vector((local.x, local.y, 0))
        if azimuth.length < 0.1:
            azimuth = Vector((math.cos(axis.phase * math.tau), math.sin(axis.phase * math.tau), 0))
        azimuth.normalize()
        side = UP.cross(azimuth)
        flip *= -1
        angle = rng.uniform(0.54, 1.47) * flip
        forward = (azimuth * math.cos(angle) + side * math.sin(angle) + UP * rng.uniform(-0.68, 0.11)).normalized()
        across = forward.cross(UP).normalized()
        across.rotate(Matrix.Rotation(rng.uniform(-0.62, 0.58), 3, forward))
        length = rng.uniform(0.042, 0.073) * (1.08 - 0.23 * t) * (1.01 - 0.09 * min(1, point.z / 20))
        leaves.append(LeafPose(point, forward, across, length,
                               rng.uniform(0.010, 0.019), rng.uniform(-0.14, 0.2), rng.uniform(0.05, 0.20),
                               rng.randrange(LEAF_VARIANTS), rng.random()))
    return leaves


SECTION_RANKS = {
    "study": [0.045, 0.088, *[0.115 + i * 0.0205 for i in range(42)], 0.988],
    "detail": [0.057, 0.091, 0.139, 0.178, 0.218, 0.25, 0.288, 0.319, 0.345, 0.377, 0.408,
               0.441, 0.478, 0.51, 0.545, 0.59, 0.627, 0.667, 0.703, 0.744, 0.789, 0.839, 0.89, 0.935, 0.976],
    "hero": [0.061, 0.113, 0.17, 0.231, 0.298, 0.355, 0.419, 0.488, 0.55, 0.616, 0.681, 0.747, 0.814, 0.891, 0.958],
    "medium": [0.108, 0.258, 0.415, 0.616, 0.775, 0.924],
}

EDGE_SAMPLES = {
    (quality, variant): [(t, float(leaf_width(t, variant, -1, quality != "medium")),
                          float(leaf_width(t, variant, 1, quality != "medium"))) for t in ranks]
    for quality, ranks in SECTION_RANKS.items() for variant in range(LEAF_VARIANTS)
}


def add_leaf(data, pose, family, quality="hero"):
    """Use curved surfaces; the geometry provides the silhouette even without clipping."""
    origin = pose.root + pose.along * pose.petiole + pose.normal * (pose.petiole * 0.10)
    edge = EDGE_SAMPLES[quality, pose.variant]
    idx = len(data.vertices)
    variant, phase = pose.variant, pose.phase
    normal, along, across = pose.normal, pose.along, pose.across
    uv_by_vertex = []

    def vertex(x, t, location=None):
        if location is None:
            curl = 0.29 * math.sin(t * math.pi) * pose.roll - t**2 * pose.twist + x * t * 0.18 * math.sin(phase * math.tau)
            crimp = abs(x) * (0.19 + 0.09 * math.sin(t * 41 + x * 5 + phase))
            location = origin + pose.length * (along * t + across * (x + 0.040 * math.sin(math.pi * t)) + normal * (curl - crimp))
        data.point(location, family, 5, phase, min(1, t + 0.24))
        uv_by_vertex.append(leaf_uv(x, t, variant))
        return len(data.vertices) - 1

    def face(*corners):
        data.face(corners, [uv_by_vertex[index - idx] for index in corners])

    if pose.petiole > 0:
        # Narrow, folded petiole geometry reaches all the way back to the parent shoot.
        back = vertex(0.0, 0.017, pose.root)
        left = vertex(-0.015, 0.030, origin - across * (pose.length * 0.013))
        right = vertex(0.015, 0.030, origin + across * (pose.length * 0.012))
        crest = vertex(0.0, 0.038, origin + normal * (pose.length * 0.0068))
        face(back, right, crest)
        face(back, crest, left)
    root = vertex(0, 0, origin)
    terminal = vertex(0, 1)
    left, centre, right = [], [], []
    for t, lw, rw in edge:
        left.append(vertex(-lw, t))
        centre.append(vertex(0, t))
        right.append(vertex(rw, t))
    face(root, centre[0], left[0])
    face(root, right[0], centre[0])
    for i in range(len(edge) - 1):
        j = i + 1
        face(left[i], centre[i], centre[j], left[j])
        face(centre[i], right[i], right[j], centre[j])
    face(left[-1], centre[-1], terminal)
    face(centre[-1], right[-1], terminal)


def add_spray(data, axis, leaves, family, variant):
    # Cut the atlas plane into three sections to follow the pendant twig and tighten the clip bounds.
    start = len(data.vertices)
    width = min(0.148, 0.058 + axis.lengths[-1] * 0.29)
    u_left, u_right = (variant + 0.026) / LEAF_COLUMNS, (variant + 0.974) / LEAF_COLUMNS
    levels = ((0.015, 0.13), (0.25, 0.86), (0.68, 1.00), (1.0, 0.72))
    for (t, spread) in levels:
        p, heading, _ = axis.at(t)
        reference = leaves[min(len(leaves) - 1, int(t * len(leaves)))].normal
        across = heading.cross(reference).normalized()
        if across.length_squared < 0.1:
            across = leaves[0].across
        for direction in (-1, 1):
            data.point(p + across * width * spread * direction, family, 5, axis.phase, t)
    for j in range(len(levels) - 1):
        a = start + j * 2
        v0, v1 = levels[j][0], levels[j + 1][0]
        data.face((a, a + 1, a + 3, a + 2),
                  ((u_left, v0), (u_right, v0), (u_right, v1), (u_left, v1)))


def foliage(growth, families, lods, materials, seed):
    partitions = 6
    samples = [[] for _ in range(partitions)]
    leaf_count = [0, 0, 0]
    representative = None
    for branchlet in growth.levels[4]:
        poses = sample_leaves(branchlet, seed)
        branch = families[branchlet.name]
        samples[branch % partitions].append((branchlet, poses, branch))
        if branch == 2 and representative is None and branchlet.lengths[-1] > 0.47:
            representative = (branchlet, poses)
    result = []
    for level, groups in enumerate((6, 3, 2)):
        label = "Spray" if level == 2 else "Blade"
        surface = materials["Birch_" + ("Spray" if level == 2 else "Leaf")]
        for group in range(groups):
            print(f"Foliage LOD{level}, partition {group + 1}/{groups}", flush=True)
            data = BeechMesh()
            for partition in samples[group::groups]:
                for branchlet, poses, branch in partition:
                    if level == 2:
                        add_spray(data, branchlet, poses, branch, branch % LEAF_COLUMNS)
                        leaf_count[2] += 1
                        continue
                    for leaf in poses:
                        if level == 0:
                            add_leaf(data, leaf, branch, "detail" if leaf.root.z < 7.4 else "hero")
                        elif leaf.phase > 0.17:
                            add_leaf(data, leaf, branch, "medium")
                        else:
                            continue
                        leaf_count[level] += 1
            name = f"Birch_{label}_{group:02d}_LOD{level}"
            result.append(data.object(name, [surface], lods[level]))
    if representative is None:
        axis = growth.levels[4][0]
        representative = axis, sample_leaves(axis, seed)
    return result, leaf_count, representative


def sample_pose(root, variant, length=0.064, phase=0.59, angle=0.0, invert=False):
    along = Vector((-math.sin(angle), math.cos(angle), 0))
    across = Vector((math.cos(angle), math.sin(angle), 0)) * (-1 if invert else 1)
    return LeafPose(Vector(root), along, across, length, 0.015, 0.126, 0.21, variant, phase)


def leaf_library(modules, materials):
    objects = []
    for i in range(LEAF_VARIANTS):
        data = BeechMesh()
        pose = sample_pose((0, 0, 0), i, length=1.0)
        pose.petiole = 0.24
        add_leaf(data, pose, -1, "study")
        obj = data.object(f"Birch leaf morphology {i + 1}", [materials["Birch_Leaf"]], modules)
        obj.asset_mark()
        obj.asset_data.description = "Betula pendula lamina prototype. Unit lamina length for Geometry Nodes instancing."
        objects.append(obj)
    return objects


def node_branchlet(name, axis, poses, prototypes, collection):
    """Editable Geometry Nodes equivalent of the high-detail vein and leaf distribution."""
    data = bpy.data.meshes.new(name)
    data.from_pydata([pose.root for pose in poses], [], [])
    orientations = data.attributes.new("LeafOrientation", "FLOAT_VECTOR", "POINT")
    length = data.attributes.new("LeafLength", "FLOAT", "POINT")
    variety = data.attributes.new("LeafMorphology", "INT", "POINT")
    for i, p in enumerate(poses):
        matrix = Matrix((p.across, p.along, p.normal)).transposed()
        orientations.data[i].vector = matrix.to_euler()
        length.data[i].value = p.length
        variety.data[i].value = p.variant
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    modifier = obj.modifiers.new("Instanced birch limbes on editable points", "NODES")
    nodes = bpy.data.node_groups.new("Betula pendula | phyllotaxy and blade variation", "GeometryNodeTree")
    modifier.node_group = nodes
    nodes.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    nodes.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    points = nodes.nodes.new("NodeGroupInput")
    output = nodes.nodes.new("NodeGroupOutput")
    instance = nodes.nodes.new("GeometryNodeInstanceOnPoints")
    choices = nodes.nodes.new("GeometryNodeGeometryToInstance")
    choices.label = "Five silver birch morphologies (unit blade length)"
    points.location, choices.location = (-590, 230), (-250, 0)
    instance.location, output.location = (230, 210), (465, 210)
    for i, prototype in enumerate(prototypes):
        item = nodes.nodes.new("GeometryNodeObjectInfo")
        item.location = (-570, -140 - i * 200)
        item.inputs["Object"].default_value = prototype
        item.inputs["As Instance"].default_value = False
        nodes.links.new(item.outputs["Geometry"], choices.inputs["Geometry"])
    for i, (attribute, datatype, socket) in enumerate((
            ("LeafOrientation", "FLOAT_VECTOR", "Rotation"), ("LeafLength", "FLOAT", "Scale"),
            ("LeafMorphology", "INT", "Instance Index"))):
        source = nodes.nodes.new("GeometryNodeInputNamedAttribute")
        source.location = (-50, -65 - i * 190)
        source.data_type = datatype
        source.inputs["Name"].default_value = attribute
        nodes.links.new(source.outputs["Attribute"], instance.inputs[socket])
    instance.inputs["Pick Instance"].default_value = True
    nodes.links.new(choices.outputs["Instances"], instance.inputs["Instance"])
    nodes.links.new(points.outputs["Geometry"], instance.inputs["Points"])
    nodes.links.new(instance.outputs["Instances"], output.inputs["Geometry"])
    obj["parent_shoot"] = axis.name
    return obj
