"""Palmate leaf units, alternate petioles and editable terminal shoot populations."""

from dataclasses import dataclass
import math

import bpy
from mathutils import Matrix, Vector

from baobab_growth import rng_for, wind
from baobab_materials import leaf_uv, organ_uv
from oak_geometry import MeshData, UP, frame


@dataclass
class Compound:
    attach: Vector
    forward: Vector
    across: Vector
    size: float
    variant: int
    axis: object
    retention: float


def strip_tube(data, points, radii, sides, color, uv, material=0, caps=False):
    offset = len(data.vertices)
    previous = None
    for i, (point, radius) in enumerate(zip(points, radii)):
        direction = points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]
        direction.normalize()
        right = frame(direction)[0] if previous is None else (previous - direction * previous.dot(direction)).normalized()
        face = direction.cross(right)
        previous = right
        for j in range(sides):
            angle = j * math.tau / sides
            data.vertices.append(point + (right * math.cos(angle) + face * math.sin(angle)) * radius)
            data.colors.append(color)
    divisions = len(points) - 1
    for i in range(divisions):
        p = offset + i * sides
        a, b = i / divisions, (i + 1) / divisions
        for j in range(sides):
            k = (j + 1) % sides
            u, v = j / sides, (j + 1) / sides
            data.face((p + j, p + k, p + sides + k, p + sides + j), (uv(u, a), uv(v, a), uv(v, b), uv(u, b)),
                      material)
    if caps:
        for row, reverse in ((0, True), (divisions, False)):
            on = range(sides - 1, -1, -1) if reverse else range(sides)
            data.face(tuple(offset + row * sides + j for j in on),
                      tuple(uv(0.5 + 0.44 * math.cos(math.tau * j / sides),
                               0.5 + 0.44 * math.sin(math.tau * j / sides)) for j in on), material)


def leaflet(data, p, forward, across, length, width, variation, cell, detail, point_color):
    up = forward.cross(across).normalized()
    origin = len(data.vertices)
    rows, cols = ((7, 4), (5, 3), (4, 3), (25, 9))[detail]
    uv = []
    for i in range(rows):
        t = i / (rows - 1)
        width_profile = max(0.004, math.sin(math.pi * t**1.22))**0.82
        width_profile *= (1 - 0.43 * max(0, (t - 0.76) / 0.24))
        width_profile *= min(1.0, 0.017 + t * 10, 0.025 + (1 - t) * 12)
        twirl = math.sin(t * 4.6 + variation) * 0.18
        bend = (0.087 * math.sin(math.pi * t) - 0.15 * t**2.85 * (0.74 + 0.20 * math.sin(variation)))
        bend += 0.017 * math.sin(t * 15 + variation) * t
        samples = (0.5,) if i in (0, rows - 1) else tuple(j / (cols - 1) for j in range(cols))
        for u in samples:
            x = 2 * u - 1
            w = width * width_profile * (1 + 0.04 * x * math.sin(t * 8 + variation))
            rim = 0.020 * math.sin(t * 33 + variation + x * 2) * abs(x)**2.8 * width_profile
            height = bend - abs(x)**1.5 * width_profile * 0.065 + twirl * x * width_profile + rim
            data.vertices.append(p + forward * (t * length) + across * (x * w) + up * (height * length))
            data.colors.append(point_color(t))
            uv.append(leaf_uv(u, t, cell))
    for i in range(rows - 3):
        for j in range(cols - 1):
            a = 1 + i * cols + j
            quad = (a, a + cols, a + cols + 1, a + 1)
            data.face(tuple(origin + k for k in quad), tuple(uv[k] for k in quad))
    tip = 1 + (rows - 2) * cols
    for j in range(cols - 1):
        for triangle in ((0, 1 + j, 2 + j), (tip - cols + j, tip, tip - cols + j + 1)):
            data.face(tuple(origin + k for k in triangle), tuple(uv[k] for k in triangle))


def build_compound(blades, supports, compound, detail, rescale=1.0):
    p = compound.attach
    d, side = compound.forward, compound.across
    size = compound.size * rescale
    cell = compound.variant
    n = (5, 7, 6, 5)[cell]
    normal = d.cross(side).normalized()
    petiole = size * (0.061, 0.092, 0.073, 0.083)[cell]
    center = p + d * petiole + normal * (0.22 * petiole)
    base_color = wind(p, compound.axis, 0.14) if compound.axis else (0, 0, 0, 0)
    strip_tube(supports, [p, p.lerp(center, 0.54) + normal * petiole * 0.10, center],
               [size * 0.00158, size * 0.00132, size * 0.00114], 5 if detail in (0, 3) else 4,
               base_color, lambda u, v: organ_uv(u, v, 3))
    for i in range(n):
        across = 2 * i / (n - 1) - 1
        angle = across * (1.67, 1.95, 1.83, 1.67)[cell] + 0.058 * math.sin(i * 4.7 + cell)
        length = size * ((0.122, 0.141, 0.115, 0.096)[cell] - 0.061 * abs(across)**1.26)
        width = length * ((0.186, 0.197, 0.220, 0.196)[cell] + 0.017 * math.cos(1.1 * i + cell))
        direction = (d * math.cos(angle) + side * math.sin(angle)
                     - normal * (0.07 + 0.14 * abs(across))).normalized()
        transverse = normal.cross(direction).normalized()
        start = center + direction * (size * 0.0011)
        leaflet(blades, start, direction, transverse, length, width, cell * 1.33 + i * 1.10, cell, detail,
                lambda t: wind(start, compound.axis, 0.24 + 0.71 * t) if compound.axis else (0, 0, 0, t))


def placements(profile, structural, levels):
    leaves = []
    for axis in structural + levels[3] + levels[4] + levels[5]:
        rng = rng_for(profile["seed"], axis.name + "CompoundLeaves")
        if axis.order <= 3:
            count, minimum = rng.randint(3, 6), 0.83
        elif axis.order == 4:
            if rng.random() < 0.25:
                continue
            count, minimum = rng.randint(3, 6), 0.59
        else:
            if rng.random() < 0.53:
                continue
            count, minimum = rng.randint(4, 6), 0.31
        angle = rng.uniform(0, math.tau)
        for i in range(count):
            f = minimum + (0.995 - minimum) * (i + rng.uniform(0.19, 0.81)) / count
            p, d, r = axis.at(f)
            u, v = frame(d)
            step = angle + math.pi * i + rng.uniform(-0.49, 0.50)
            side = u * math.cos(step) + v * math.sin(step)
            radial = Vector((p.x, p.y, 0)).normalized()
            direction = (d * rng.uniform(0.08, 0.50) + side * 0.73 + radial * 0.20
                         + UP * rng.uniform(-0.42, 0.26)).normalized()
            tilt = (UP * 0.74 + side * 0.34 + v * rng.uniform(-0.27, 0.27)).normalized()
            across = tilt.cross(direction).normalized()
            base = p + side * min(r * 0.91, 0.075)
            size = rng.uniform(0.70, 1.10) * (0.93 + 0.16 * f)
            variant = rng.choices((0, 1, 2, 3), (39, 19, 28, 14))[0]
            leaves.append(Compound(base, direction, across, size, variant, axis, rng.random()))
    return leaves


def make_canopy(leaves, materials, groups, rig):
    for lod, (threshold, rescale, sectors) in enumerate(((1.0, 1.0, 6), (0.79, 1.065, 3), (0.57, 1.19, 2))):
        blades, supports = [MeshData() for _ in range(sectors)], [MeshData() for _ in range(sectors)]
        axes = [([], []) for _ in range(sectors)]
        for leaf in leaves:
            if leaf.retention > threshold or (lod == 2 and leaf.axis.order == 5 and leaf.axis.phase > 0.60):
                continue
            angle = math.atan2(leaf.attach.y, leaf.attach.x) % math.tau
            i = min(sectors - 1, int(angle * sectors / math.tau))
            a, b = len(blades[i].vertices), len(supports[i].vertices)
            build_compound(blades[i], supports[i], leaf, lod, rescale)
            axes[i][0].extend([leaf.axis.name] * (len(blades[i].vertices) - a))
            axes[i][1].extend([leaf.axis.name] * (len(supports[i].vertices) - b))
        for i in range(sectors):
            for data, names, part, surface in ((blades[i], axes[i][0], "Foliage", "leaf"),
                                               (supports[i], axes[i][1], "Petioles", "organs")):
                if data.vertices:
                    obj = data.object(f"Baobab_{part}_{i}_LOD{lod}", [materials[surface]], groups[lod])
                    rig.bind(obj, iter(names))


def leaf_modules(owner, materials):
    unit = Compound(Vector((0, 0, 0)), Vector((0, 1, 0)), Vector((-1, 0, 0)), 1.0, 0, None, 1.0)
    modules = []
    for variant, name in enumerate(("FiveElliptic", "SevenExtended", "SixBroad", "FiveCompact")):
        unit.variant = variant
        leaves, stalk = MeshData(), MeshData()
        build_compound(leaves, stalk, unit, 3)
        # One reusable object per compound leaf, including its attachment stalk.
        offset = len(leaves.vertices)
        leaves.vertices.extend(stalk.vertices)
        leaves.colors.extend(stalk.colors)
        leaves.faces.extend(tuple(i + offset for i in face) for face in stalk.faces)
        leaves.uvs.extend(stalk.uvs)
        leaves.materials.extend([1] * len(stalk.faces))
        obj = leaves.object("Leaf_" + name, [materials["leaf"], materials["organs"]], owner)
        obj.asset_mark()
        obj.asset_data.description = "Adansonia digitata · palmate leaf, origin at the base of the petiole"
        modules.append(obj)
    return modules


def editable_canopy(leaves, modules, guides):
    for i, module in enumerate(modules):
        selected = [leaf for leaf in leaves if leaf.variant == i]
        data = bpy.data.meshes.new("Leaf attachment points")
        data.from_pydata([leaf.attach for leaf in selected], [], [])
        rotations = data.attributes.new("ShootRotation", "FLOAT_VECTOR", "POINT")
        angles = []
        for leaf in selected:
            normal = leaf.forward.cross(leaf.across).normalized()
            angles.extend(Matrix((-leaf.across, leaf.forward, normal)).transposed().to_euler())
        rotations.data.foreach_set("vector", angles)
        scales = data.attributes.new("LeafScale", "FLOAT_VECTOR", "POINT")
        scales.data.foreach_set("vector", [leaf.size for leaf in selected for _ in range(3)])
        obj = bpy.data.objects.new("LeafDistribution_" + module.name.removeprefix("Leaf_"), data)
        guides.objects.link(obj)
        graph = bpy.data.node_groups.new(obj.name, "GeometryNodeTree")
        graph.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
        graph.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
        nodes = graph.nodes
        source = nodes.new("NodeGroupInput")
        source.location = (-510, 250)
        target = nodes.new("NodeGroupOutput")
        target.location = (440, 210)
        info = nodes.new("GeometryNodeObjectInfo")
        info.location = (-510, 20)
        info.inputs["Object"].default_value = module
        info.inputs["As Instance"].default_value = True
        rotation = nodes.new("GeometryNodeInputNamedAttribute")
        rotation.location = (-510, -235)
        rotation.data_type = "FLOAT_VECTOR"
        rotation.inputs["Name"].default_value = "ShootRotation"
        scale = nodes.new("GeometryNodeInputNamedAttribute")
        scale.location = (-510, -450)
        scale.data_type = "FLOAT_VECTOR"
        scale.inputs["Name"].default_value = "LeafScale"
        euler = nodes.new("FunctionNodeEulerToRotation")
        euler.location = (-210, -205)
        instance = nodes.new("GeometryNodeInstanceOnPoints")
        instance.location = (170, 210)
        graph.links.new(source.outputs["Geometry"], instance.inputs["Points"])
        graph.links.new(info.outputs["Geometry"], instance.inputs["Instance"])
        graph.links.new(rotation.outputs["Attribute"], euler.inputs["Euler"])
        graph.links.new(euler.outputs["Rotation"], instance.inputs["Rotation"])
        graph.links.new(scale.outputs["Attribute"], instance.inputs["Scale"])
        graph.links.new(instance.outputs["Instances"], target.inputs["Geometry"])
        obj.modifiers.new("Editable compound leaf instances", "NODES").node_group = graph
