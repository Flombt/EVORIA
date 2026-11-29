"""Alternating alder leaves, point instances, and shared positions across mesh LODs."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Matrix, Vector

from alder_materials import LEAVES, atlas_uv, blade_tip, blade_uv, blade_width
from alder_wood import AlderMesh
from oak_geometry import MeshData, UP, frame


@dataclass(frozen=True)
class Leaf:
    variant: int
    base: Vector
    origin: Vector
    rotation: object
    length: float


def basis(forward, hint):
    across = forward.cross(hint)
    if across.length_squared < 0.002:
        across = frame(forward)[0]
    else:
        across.normalize()
    return Matrix((across, forward, across.cross(forward))).transposed().to_quaternion()


def build_shoots(guides, seed):
    rng = random.Random(seed ^ 0x4A39)
    shoots = {}
    for name, record in guides.items():
        axis = record.axis
        if axis.root or axis.order not in (3, 4, 5):
            continue
        near = axis.points[0].z < 4.3
        choose = {3: 0.18, 4: 0.232, 5: 0.087}[axis.order] * (1.38 if near else 1.0)
        if rng.random() > choose:
            continue
        leaves = []
        count = rng.randint(5, 9) if axis.order < 5 else rng.randint(5, 7)
        side = -1 if rng.random() < 0.5 else 1
        for j in range(count):
            t = 0.19 + 0.76 * (j + rng.uniform(0.14, 0.76)) / count
            point, tangent, _ = axis.at(t)
            lateral = tangent.cross(UP)
            lateral = lateral.normalized() if lateral.length > 0.07 else frame(tangent)[0]
            sign = (-1 if j % 2 else 1) * side
            shoulder = 0.96 if j != count - 1 else 0.39
            forward = (tangent * rng.uniform(0.34, 0.93) + lateral * rng.uniform(0.54, 1.1) * sign * shoulder
                       + UP * rng.uniform(-0.52, 0.21)).normalized()
            hint = UP + lateral * rng.uniform(-0.85, 0.85) + tangent * rng.uniform(-0.43, 0.33)
            length = rng.uniform(0.051, 0.099) * (1.06 - 0.29 * t) * (1.13 if near else 1.0)
            variant = rng.randrange(LEAVES) if t < 0.77 else rng.choice((1, 2, 3, 4, 4))
            petiole = (forward * 0.93 + UP * rng.uniform(0.04, 0.34)).normalized() * length * rng.uniform(0.20, 0.36)
            leaves.append(Leaf(variant, point, point + petiole, basis(forward, hint), length))
        shoots[name] = leaves
    return shoots


def template(variant, quality, cell=None):
    rows = {
        0: (0.055, 0.13, 0.225, 0.33, 0.44, 0.55, 0.655, 0.75, 0.84, 0.92, 0.97),
        1: (0.095, 0.255, 0.475, 0.69, 0.84, 0.945),
        2: (0.18, 0.47, 0.74, 0.925),
    }[quality]
    midrib = lambda t: math.sin(t * 6.5 + variant * 0.72) * t * (1 - t) * 0.041
    positions, uv, faces = [Vector((0, 0, 0))], [blade_uv(0, 0, variant if cell is None else cell)], []
    cell = variant if cell is None else cell
    for row, t in enumerate(rows):
        width = float(blade_width(t, variant))
        for edge in (-1, 0, 1):
            s = edge * width * 1.08 + midrib(t)
            tip = float(blade_tip(s, t, variant))
            fold = 0.076 * math.sin(t * math.pi) - 0.16 * t**3 - 0.093 * abs(s) * math.sin(t * 2.55)
            fold += 0.041 * s * math.sin(t * 6.2 + 1.2 * variant)
            if quality == 0:
                fold += 0.018 * math.sin(t * 36 + s * 12) * abs(s)
            positions.append(Vector((s, tip, fold)))
            uv.append(blade_uv(s, t, cell))
        start = 1 + 3 * row
        if row == 0:
            faces.extend(((0, start + 1, start), (0, start + 2, start + 1)))
        else:
            faces.extend(((start - 3, start - 2, start + 1, start), (start - 2, start - 1, start + 2, start + 1)))
    positions.append(Vector((0.0, float(blade_tip(0.0, 1.0, variant)), -0.13)))
    uv.append(blade_uv(0, 1, cell))
    i = len(positions) - 4
    faces.extend(((i, i + 1, i + 3), (i + 1, i + 2, i + 3)))
    return positions, uv, faces


def leaf_geometry(mesh, axis, family, leaf, geometry):
    offset = len(mesh.vertices)
    coords, uv, faces = geometry
    for point in coords:
        mesh.vertex(leaf.origin + leaf.rotation @ (point * leaf.length), axis, family, 0.63 + 0.36 * point.y)
    for face in faces:
        mesh.face(tuple(offset + i for i in face), tuple(uv[i] for i in face))


def petiole_geometry(mesh, axis, family, a, b, width, sides=4):
    direction = (b - a).normalized()
    e, f = frame(direction)
    offset = len(mesh.vertices)
    for point, taper in ((a, 1), (a.lerp(b, 0.52) + UP * width * 1.6, 0.75), (b, 0.42)):
        for i in range(sides):
            theta = math.tau * i / sides
            mesh.vertex(point + (e * math.cos(theta) + f * math.sin(theta)) * width * taper, axis, family, 0.11)
    for row in (0, 1):
        ring = offset + row * sides
        for j in range(sides):
            k = (j + 1) % sides
            mesh.face((ring + j, ring + k, ring + k + sides, ring + j + sides),
                      ((j / sides, row * 0.1), ((j + 1) / sides, row * 0.1), ((j + 1) / sides, (row + 1) * 0.1), (j / sides, (row + 1) * 0.1)))


def spray_geometry(mesh, axis, family, leaves, variant):
    start, _, _ = axis.at(0.05)
    tip, _, _ = axis.at(0.99)
    forward = (tip - start).normalized()
    twist = leaves[len(leaves) // 2].rotation @ UP
    orientation = basis(forward, (UP * 1.62 + twist).normalized())
    wide = orientation @ Vector((1, 0, 0))
    normal = orientation @ UP
    scale = min(0.56, max(0.19, (tip - start).length + 0.105))
    offset = len(mesh.vertices)
    coords = [(0.27, 0.12), (0.50, 0.073), (0.70, 0.12),
              (0.19, 0.52), (0.50, 0.52), (0.81, 0.52),
              (0.30, 0.87), (0.51, 0.98), (0.70, 0.91)]
    for u, v in coords:
        warp = -0.12 * abs(u - 0.50) + (0.075 + 0.015 * variant) * (v - 0.46)**2
        phase = math.sin(variant * 2.1 + axis.phase * 6.28)
        point = start + forward * (v - 0.10) * scale + wide * (u - 0.50) * scale * 0.89
        point += normal * (warp + 0.09 * phase * (u - 0.50)) * scale
        mesh.vertex(point, axis, family, 0.60 + (v - 0.08) * 0.34)
    for a in (0, 1, 3, 4):
        face = (a, a + 1, a + 4, a + 3)
        mesh.face(tuple(offset + i for i in face), tuple(atlas_uv(*coords[i], 8 + variant) for i in face))


def bake_canopy(guides, shoots, families, lod_collections, materials):
    geometry = {(n, q): template(n, q) for n in range(LEAVES) for q in range(3)}
    close = [AlderMesh() for _ in range(4)]
    middle = [AlderMesh() for _ in range(3)]
    far, petioles = AlderMesh(), AlderMesh()
    for index, (name, leaves) in enumerate(shoots.items()):
        axis, family = guides[name].axis, families[name]
        tier = min(3, max(0, int((axis.points[-1].z - 3.3) / 3.85)))
        for leaf in leaves:
            leaf_geometry(close[tier], axis, family, leaf, geometry[leaf.variant, 0 if tier == 0 else 1])
            leaf_geometry(middle[min(tier, 2)], axis, family, leaf, geometry[leaf.variant, 2])
            if tier == 0:
                petiole_geometry(petioles, axis, family, leaf.base, leaf.origin, 0.0010, 4)
        spray_geometry(far, axis, family, leaves, index % 6)

    entries = []
    for lod, batches in enumerate((close, middle, (far,))):
        for i, batch in enumerate(batches):
            name = f"Alder_Foliage_{i}_LOD{lod}"
            material = materials["AlderSpray" if lod == 2 else "AlderLeaf"]
            entries.append((batch.object(name, [material], lod_collections[lod]), batch.families))
    petiole = petioles.object("Alder_Petioles_LOD0", [materials["AlderTwigs"]], lod_collections[0])
    return [*entries, (petiole, petioles.families)]


def leaf_library(guides, shoots, materials, templates, source):
    node_group = bpy.data.node_groups.new("Alder leaves on anatomical points", "GeometryNodeTree")
    interface = node_group.interface
    interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    interface.new_socket(name="Instances", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    nodes, links = node_group.nodes, node_group.links
    group_in, group_out = nodes.new("NodeGroupInput"), nodes.new("NodeGroupOutput")
    point_inst = nodes.new("GeometryNodeInstanceOnPoints")
    info = nodes.new("GeometryNodeObjectInfo")
    info.inputs["As Instance"].default_value = True
    euler = nodes.new("GeometryNodeInputNamedAttribute")
    euler.data_type = "FLOAT_VECTOR"
    euler.inputs["Name"].default_value = "BladeEuler"
    rotation = nodes.new("FunctionNodeEulerToRotation")
    scale = nodes.new("GeometryNodeInputNamedAttribute")
    scale.data_type = "FLOAT_VECTOR"
    scale.inputs["Name"].default_value = "BladeScale"
    links.new(group_in.outputs["Geometry"], point_inst.inputs["Points"])
    links.new(info.outputs["Geometry"], point_inst.inputs["Instance"])
    links.new(euler.outputs["Attribute"], rotation.inputs["Euler"])
    links.new(rotation.outputs["Rotation"], point_inst.inputs["Rotation"])
    links.new(scale.outputs["Attribute"], point_inst.inputs["Scale"])
    links.new(point_inst.outputs["Instances"], group_out.inputs["Instances"])
    for node, location in ((group_in, (-670, 220)), (euler, (-670, -70)), (scale, (-388, -249)),
                           (info, (-419, 102)), (rotation, (-379, -54)),
                           (point_inst, (-100, 190)), (group_out, (158, 190))):
        node.location = location

    for variant in range(LEAVES):
        geometry = template(variant, 0)
        sample = AlderMesh()
        axis = guides["Leader"].axis
        plain = Leaf(variant, Vector((0, -0.02, 0)), Vector(), Matrix.Identity(3).to_quaternion(), 1.0)
        leaf_geometry(sample, axis, 0, plain, geometry)
        model = sample.object(f"Limb_Alnus_{variant + 1:02}", [materials["AlderLeaf"]], templates)
        model.asset_mark()
        model.asset_data.description = "Editable black alder blade, unit length, blade base at origin."
        selected = [leaf for leaves in shoots.values() for leaf in leaves if leaf.variant == variant]
        points = bpy.data.meshes.new(f"Leaf positions {variant + 1}")
        points.from_pydata([leaf.origin for leaf in selected], [], [])
        values = (("BladeEuler", [tuple(leaf.rotation.to_euler()) for leaf in selected]),
                  ("BladeScale", [(leaf.length,) * 3 for leaf in selected]))
        for key, field in values:
            attribute = points.attributes.new(key, "FLOAT_VECTOR", "POINT")
            attribute.data.foreach_set("vector", np.asarray(field, dtype=np.float32).ravel())
        obj = bpy.data.objects.new(f"Leaves_{variant + 1:02}_Points", points)
        source.objects.link(obj)
        modifier = obj.modifiers.new("Instance leaf assets", "NODES")
        group = node_group if variant == LEAVES - 1 else node_group.copy()
        group.name = f"Alder instancing · limb {variant + 1:02}"
        group.nodes[info.name].inputs["Object"].default_value = model
        modifier.node_group = group
