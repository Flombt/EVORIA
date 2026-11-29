"""Paired leaf placement, shoot cards and editable Geometry Nodes leaf bank."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.geometry import tessellate_polygon

from beech_growth import BeechMesh
from oak_geometry import UP, frame
from sycamore_growth import family
from sycamore_materials import CENTER, atlas_uv, blade_outline


@dataclass
class Leaf:
    origin: Vector
    forward: Vector
    across: Vector
    size: float
    variant: int
    family: int
    phase: float
    curl: float


def ribbon_height(x, y, curl):
    return curl * (0.088 * y - 0.22 * y * y + 0.155 * abs(x)) + 0.054 * x * y + 0.022 * math.sin(10 * y - 4 * x) * abs(x)


def blade(data, leaf, detail=0, material=0):
    # All models share the same lamina UVs. The close polygon follows the lobes.
    if detail == 1:
        footprint = [(-0.60, -0.102), (0.60, -0.102), (0.60, 0.43), (0.60, 1.106), (-0.60, 1.106), (-0.60, 0.43)]
    else:
        footprint = blade_outline(leaf.variant, detail == 2)
        if detail == 0:
            kept = {0, 1, 2, 4, 6, 8, 9, 10, 12, 14, 16, 18, 20, 22, 23, 24, 26, 28, 30, 31}
            footprint = [point for i, point in enumerate(footprint) if i in kept]
            footprint = [(CENTER[0] + 1.08 * (x - CENTER[0]), CENTER[1] + 1.07 * (y - CENTER[1])) for x, y in footprint]
    outline = [Vector((x, y, 0)) for x, y in footprint]
    first = len(data.vertices)
    normal = leaf.across.cross(leaf.forward)
    for x, y in footprint:
        point = leaf.origin + leaf.size * (leaf.across * x + leaf.forward * y + normal * ribbon_height(x, y, leaf.curl))
        data.point(point, leaf.family, 5, leaf.phase, 0.15 + 0.67 * max(0, y))
    if detail == 1:
        faces = ((0, 1, 2, 5), (5, 2, 3, 4))
    elif detail == 0:
        center_x, center_y = CENTER
        point = leaf.origin + leaf.size * (leaf.across * center_x + leaf.forward * center_y
                                          + normal * ribbon_height(center_x, center_y, leaf.curl))
        data.point(point, leaf.family, 5, leaf.phase, 0.49)
        center = len(footprint)
        # Prepare a triangulation that respects the concave sinuses, then refine one
        # interior facet to include the flexible lamina's raised central fold.
        faces = list(tessellate_polygon([outline]))
        containing = next((i for i, face in enumerate(faces) if in_triangle(CENTER, [footprint[j] for j in face])), None)
        if containing is None:
            data.vertices.pop()
            data.colors.pop()
            data.families.pop()
        else:
            a, b, c = faces.pop(containing)
            faces.extend(((a, b, center), (b, c, center), (c, a, center)))
            footprint.append(CENTER)
    else:
        faces = tessellate_polygon([outline])
    for face in faces:
        data.face(tuple(first + i for i in face), tuple(atlas_uv(*footprint[i], leaf.variant) for i in face), material)


def in_triangle(point, corners):
    x, y = point
    turns = [(bx - ax) * (y - ay) - (by - ay) * (x - ax)
             for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1])]
    return min(turns) >= 0 or max(turns) <= 0


def tube(data, points, radii, sides, branch, phase, order, material=0):
    first = len(data.vertices)
    distance = 0.0
    coords = []
    for row, (point, radius) in enumerate(zip(points, radii)):
        if row:
            distance += (point - points[row - 1]).length
        coords.append(distance / 0.4)
        direction = (points[min(row + 1, len(points) - 1)] - points[max(0, row - 1)]).normalized()
        right, up = frame(direction)
        for i in range(sides):
            theta = i * math.tau / sides
            data.point(point + radius * (right * math.cos(theta) + up * math.sin(theta)), branch, order, phase)
    for row, (a, b) in enumerate(zip(coords, coords[1:])):
        base = first + row * sides
        for i in range(sides):
            j = (i + 1) % sides
            u, v = i / sides, (i + 1) / sides
            data.face((base + i, base + j, base + j + sides, base + i + sides),
                      ((u, a), (v, a), (v, b), (u, b)), material)


def shoot_leaves(axis, branch, rng):
    span = axis.lengths[-1]
    pairs = 5 if span > 0.42 else 4 if span > 0.26 else 3
    group = rng.uniform(-0.26, 0.26)
    for pair in range(pairs):
        fraction = 0.22 + 0.72 * (pair + rng.uniform(0.04, 0.40)) / pairs
        node, heading, radius = axis.at(fraction)
        across, side_axis = frame(heading)
        turn = group + (math.pi / 2 + rng.uniform(-0.095, 0.095)) * pair
        offset = across * math.cos(turn) + side_axis * math.sin(turn)
        for sign in (-1, 1):
            ray = (offset * (sign * 0.96) + heading * rng.uniform(0.14, 0.39)).normalized()
            size = rng.uniform(0.117, 0.190) * (1.11 - 0.25 * fraction)
            if node.z < 14 and rng.random() < 0.41:
                size *= 1.15
            petiole = size * rng.uniform(0.52, 0.97)
            end = node + ray * petiole + UP * petiole * rng.uniform(-0.34, 0.24)
            bend = node.lerp(end, 0.52) + UP * petiole * 0.106
            outward = (ray * 0.66 + heading * 0.45 + UP * rng.uniform(-0.41, 0.38)).normalized()
            across_leaf = outward.cross(UP)
            if across_leaf.length < 0.002:
                across_leaf = across.copy()
            across_leaf.normalize()
            across_leaf.rotate(Matrix.Rotation(rng.uniform(-0.78, 0.79), 3, outward))
            variant = rng.choices(range(4), (4, 2, 4, 1))[0]
            yield Leaf(end, outward, across_leaf, size, variant, branch, axis.phase,
                       rng.uniform(0.63, 1.32)), (node + ray * min(radius * 0.55, 0.0014), bend, end)


def shoot_card(data, axis, branch, variant, rng):
    root, end = axis.points[0], axis.points[-1]
    heading = (end - root).normalized()
    x_axis = frame(heading)[0]
    x_axis.rotate(Matrix.Rotation(rng.uniform(-0.98, 0.98), 3, heading))
    normal = x_axis.cross(heading)
    length = max(0.27, (end - root).length * 1.11)
    width = max(0.34, length * 0.88)
    rows = [(0.12, 0.35), (0.36, 0.58), (0.59, 0.56), (0.81, 0.51), (1.20, 0.32)]
    first = len(data.vertices)
    for y, x in rows:
        for u in (-x, x):
            point = root + heading * (length * y) + x_axis * (width * u) + normal * (length * 0.10 * math.sin(y * 2.55) + width * u * y * 0.18)
            data.point(point, branch, 5, axis.phase, 0.22 + y * 0.61)
    for i, ((a, x), (b, u)) in enumerate(zip(rows, rows[1:])):
        row = first + i * 2
        data.face((row, row + 1, row + 3, row + 2),
                  (atlas_uv(-x, a, variant), atlas_uv(x, a, variant), atlas_uv(u, b, variant), atlas_uv(-u, b, variant)))


def canopy(layers, primaries, lods, materials, seed):
    rng = random.Random(seed + 620)
    far_rng = random.Random(seed + 111)
    indices = {axis.name: i for i, axis in enumerate(primaries)}
    points = []
    counts = {}
    output = []
    for axis_index, parent in enumerate(primaries):
        wide, medium, far, petioles = [BeechMesh() for _ in range(4)]
        leaves = [axis for axis in layers[4] if family(axis, indices) == axis_index]
        for twig in leaves:
            for leaf, petiole in shoot_leaves(twig, axis_index, rng):
                # The inspection zone retains geometric lobes and petioles. In the
                # upper canopy the same foliage uses the curved cutout lamina.
                high = leaf.origin.z < 13.8 or (leaf.origin.z < 18.2 and twig.phase > 0.53)
                blade(wide, leaf, detail=0 if high else 1)
                blade(medium, leaf, detail=1)
                thick = max(0.00073, leaf.size * 0.0089)
                if high:
                    tube(petioles, petiole, (thick, 0.78 * thick, 0.56 * thick), 3, axis_index, twig.phase, 4)
                points.append(leaf)
            shoot_card(far, twig, axis_index, 4 + far_rng.randrange(4), far_rng)
        for lod, data in enumerate((wide, medium, far)):
            if data.faces:
                output.append(data.object(f"Maple_{'Spray' if lod == 2 else 'Blade'}_{parent.name}_LOD{lod}",
                                          [materials["MapleLeaf"]], lods[lod]))
        if petioles.faces:
            output.append(petioles.object(f"Maple_Petiole_{parent.name}_LOD0", [materials["MaplePetiole"]], lods[0]))
        counts[parent.name] = len(leaves)
    return output, points, counts


def leaf_bank(owner, leaf_points, material):
    library = bpy.data.collections.new("Sycamore lamina assets")
    library.use_fake_user = True
    for index in range(4):
        data = BeechMesh()
        leaf = Leaf(Vector((0, 0, 0)), Vector((0, 1, 0)), Vector((1, 0, 0)), 1.0, index, 0, 0, 0.91 + index * 0.07)
        blade(data, leaf, detail=2)
        obj = data.object(f"Sycamore_Lamina_{index + 1:02d}", [material], library)
        obj.asset_mark()
        obj.asset_data.description = "Acer pseudoplatanus | 1 m nominal lamina scaled by shoot points."
    mesh = bpy.data.meshes.new("Lamina insertion points")
    mesh.from_pydata([leaf.origin for leaf in leaf_points], [], [])
    mesh.attributes.new("LeafVariant", "INT", "POINT").data.foreach_set("value", np.array([p.variant for p in leaf_points], dtype=np.int32))
    mesh.attributes.new("LeafSize", "FLOAT", "POINT").data.foreach_set("value", np.array([p.size for p in leaf_points], dtype=np.float32))
    rotations = [Matrix((p.across, p.forward, p.across.cross(p.forward))).transposed().to_euler() for p in leaf_points]
    mesh.attributes.new("LeafRotation", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", np.asarray(rotations, dtype=np.float32).ravel())
    obj = bpy.data.objects.new("Editable canopy points", mesh)
    owner.objects.link(obj)
    graph = bpy.data.node_groups.new("Sycamore lamina instances", "GeometryNodeTree")
    graph.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    graph.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    start, end = graph.nodes.new("NodeGroupInput"), graph.nodes.new("NodeGroupOutput")
    source = graph.nodes.new("GeometryNodeCollectionInfo")
    source.inputs["Collection"].default_value = library
    source.inputs["Separate Children"].default_value = True
    source.inputs["Reset Children"].default_value = True
    copies = graph.nodes.new("GeometryNodeInstanceOnPoints")
    copies.inputs["Pick Instance"].default_value = True
    euler = graph.nodes.new("FunctionNodeEulerToRotation")
    graph.links.new(start.outputs["Geometry"], copies.inputs["Points"])
    graph.links.new(source.outputs[0], copies.inputs["Instance"])
    graph.links.new(euler.outputs["Rotation"], copies.inputs["Rotation"])
    graph.links.new(copies.outputs["Instances"], end.inputs["Geometry"])
    start.location, source.location, copies.location, end.location = (-640, 260), (-640, 80), (180, 180), (430, 180)
    euler.location = (-62, -255)
    for i, (name, kind, socket) in enumerate((("LeafVariant", "INT", copies.inputs["Instance Index"]),
                                               ("LeafSize", "FLOAT", copies.inputs["Scale"]),
                                               ("LeafRotation", "FLOAT_VECTOR", euler.inputs["Euler"]))):
        attribute = graph.nodes.new("GeometryNodeInputNamedAttribute")
        attribute.data_type = kind
        attribute.inputs["Name"].default_value = name
        attribute.location = (-640 + 210 * i, -170 - 80 * i)
        graph.links.new(attribute.outputs["Attribute"], socket)
    modifier = obj.modifiers.new("Instantiate four edited lamina meshes", "NODES")
    modifier.node_group = graph
    return obj, library
