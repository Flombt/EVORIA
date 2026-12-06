"""Instanced larch sprays with solid needles and persistent woody organs."""

from dataclasses import replace
import math
import random

import bpy
import numpy as np
from mathutils import Matrix, Vector

from larch_foliage import cone, needle_solid, shoot_frame, templates, transform
from larch_growth import LarchMesh, Shoot, sweep
from oak_geometry import Axis, UP


def spray_nodes(name="EVORIA · Larix spray instancing"):
    tree = bpy.data.node_groups.new(name, "GeometryNodeTree")
    tree.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    tree.interface.new_socket(name="Spray", in_out="INPUT", socket_type="NodeSocketObject")
    tree.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    src = tree.nodes.new("NodeGroupInput")
    src.location = (-640, 210)
    target = tree.nodes.new("NodeGroupOutput")
    target.location = (420, 210)
    proto = tree.nodes.new("GeometryNodeObjectInfo")
    proto.location = (-400, 40)
    proto.transform_space = "ORIGINAL"
    proto.inputs["As Instance"].default_value = True
    tree.links.new(src.outputs["Spray"], proto.inputs["Object"])
    build = tree.nodes.new("GeometryNodeInstanceOnPoints")
    build.location = (190, 210)
    tree.links.new(src.outputs["Geometry"], build.inputs["Points"])
    tree.links.new(proto.outputs["Geometry"], build.inputs["Instance"])
    for i, key in enumerate(("Rotation", "Scale")):
        attr = tree.nodes.new("GeometryNodeInputNamedAttribute")
        attr.location = (-400, -205 - 170 * i)
        attr.data_type = "FLOAT_VECTOR"
        attr.inputs["Name"].default_value = "spray_" + key.lower()
        socket = attr.outputs["Attribute"]
        if key == "Rotation":
            euler = tree.nodes.new("FunctionNodeEulerToRotation")
            euler.location = (-135, -205)
            tree.links.new(socket, euler.inputs[0])
            socket = euler.outputs[0]
        tree.links.new(socket, build.inputs[key])
    tree.links.new(build.outputs["Instances"], target.inputs["Geometry"])
    return tree


def prototype(index, study, collection, materials):
    spurs, leaves = study[index % len(study)]
    length = 0.252 if index < 4 else 0.354
    sag = 0.009 if index % 2 else 0.014
    meander = (index % 4 - 1.6) * 0.0040
    axis = Axis.make("Spray", 3, (
        (0.0, 0.0, 0.0, 0.00160), (length * 0.48, meander, sag, 0.00112),
        (length * 0.76, meander * 0.65, sag * 0.49, 0.00072), (length, -meander * 0.32, -sag * 0.29, 0.00023)))
    twig = LarchMesh()
    sweep(twig, axis, 6, 0.036, 1)
    keep = {f for j, (f, _) in enumerate(spurs) if index >= 4 or (index + j) % 4 != 2}
    for f, offset in spurs:
        if f not in keep:
            continue
        p, tangent, radius = axis.at(f)
        across, above = shoot_frame(tangent, 0.0)
        end = p + transform(offset, tangent, across, above)
        spur = Axis.make("Spur", 3, ((*p, radius * 0.82), (*end, 0.00127)))
        sweep(twig, spur, 6, 0.009, 1)
    seats = dict(spurs)
    needles = []
    for needle in leaves:
        if needle.rosette and needle.fraction not in keep:
            continue
        if needle.rosette:
            seat = seats[needle.fraction]
            root = seat + (needle.offset - seat) * 0.55 - seat.normalized() * 0.00058
        else:
            _, _, local_radius = axis.at(needle.fraction)
            root = needle.offset.normalized() * local_radius * 0.67
        green = replace(needle, offset=root, length=min(0.040, needle.length * 1.10),
                        width=needle.width * 1.24, bend=needle.bend * 1.42)
        needle_solid(twig, green, axis, index % len(study), 0.0, (-2, 0.0, 0.0))
        needles.append(green)
    obj = twig.object(f"Spray {index + 1:02} · 3D needles", materials, collection)
    obj["spray_length_m"] = length
    obj["rosettes"] = len(keep)
    obj["needles"] = len(needles)
    obj["rosette_needle_counts"] = [sum(n.rosette and n.fraction == f for n in needles) for f in sorted(keep)]
    obj["needle_length_mm"] = [round(min(n.length for n in needles) * 1000, 2),
                               round(max(n.length for n in needles) * 1000, 2)]
    obj["needle_width_mm"] = [round(min(n.width for n in needles) * 1000, 2),
                              round(max(n.width for n in needles) * 1000, 2)]
    return obj, axis


def carrier(name, collection, group, template, points, rotations, scales):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], [])
    for attribute, data in (("spray_rotation", rotations), ("spray_scale", scales)):
        field = mesh.attributes.new(attribute, "FLOAT_VECTOR", "POINT")
        field.data.foreach_set("vector", np.asarray(data, dtype=np.float32).ravel())
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    modifier = obj.modifiers.new("3D sprays on growth axes", "NODES")
    modifier.node_group = group
    interface = next(item for item in group.interface.items_tree if item.name == "Spray")
    getattr(modifier.properties.inputs, interface.identifier).value = template
    obj["instances"] = len(points)
    obj["needle_estimate"] = len(points) * template["needles"]
    return obj


def outer_shoots(crown, seed):
    rng = random.Random(seed + 7114)
    for i, bough in enumerate(crown.boughs):
        count = round(bough.lengths[-1] * (5.0 + 1.4 * bough.phase))
        for j in range(count):
            fraction = 0.31 + 0.68 * (j + rng.uniform(0.14, 0.85)) / count
            point, tangent, radius = bough.at(fraction)
            cross = UP.cross(tangent).normalized()
            cross *= (-1) ** (i + j)
            heading = (tangent * rng.uniform(0.42, 0.92) + cross * rng.uniform(0.4, 1.10) +
                       UP * rng.uniform(-0.49, 0.23)).normalized()
            length = rng.uniform(0.22, 0.42)
            base_radius = min(0.0028, radius * 0.72)
            twig = Axis.make(f"Outer_spray_{i:02}_{j:02}", 3, (
                (*point, base_radius),
                (*(point + heading * length * 0.56 + UP * 0.0105), base_radius * 0.69),
                (*(point + heading * length), base_radius * 0.23)))
            yield Shoot(twig, i, rng.randrange(4), rng.uniform(-math.pi, math.pi), 0)


def foliage(crown, modules, canopy, dry_wood, organs, materials, seed):
    study = templates()
    buds = LarchMesh()
    cones = LarchMesh()
    rng = random.Random(seed + 162)
    geometry_group = spray_nodes()
    prototypes, sprigs = zip(*(prototype(i, study, modules, materials[:2]) for i in range(8)), strict=True)
    bins = [([], [], []) for _ in prototypes]
    cone_count = 0
    for shoot in (*crown.shoots, *outer_shoots(crown, seed)):
        axis = shoot.axis
        base = axis.points[0]
        heading = (axis.points[-1] - base).normalized()
        length = axis.lengths[-1]
        habitat = 0.84 + 0.12 * min(1.0, max(0.0, (base.z - 5.2) / 18))
        habitat += 0.16 * (crown.boughs[shoot.bough].phase - 0.45)
        alive = shoot is crown.close_shoot or rng.random() < habitat
        if alive:
            variant = shoot.variant + (4 if length >= 0.302 else 0)
            template = prototypes[variant]
            points, rotations, scales = bins[variant]
            across, above = shoot_frame(heading, shoot.spin)
            basis = Matrix((heading, across, above)).transposed()
            rotation = basis.to_euler()
            axial = min(1.32, max(0.73, length / template["spray_length_m"]))
            points.append(base)
            rotations.append(rotation)
            scale = Vector((axial, rng.uniform(0.89, 1.12), rng.uniform(0.88, 1.11)))
            scales.append(scale)
            if shoot is crown.close_shoot or (shoot.cone and rng.random() < 0.23):
                local, direction, radius = sprigs[variant].at(0.35 if shoot is crown.close_shoot else 0.30)
                p = base + basis @ Vector(tuple(a * b for a, b in zip(local, scale, strict=True)))
                axis_up = (UP + (basis @ direction) * 0.18).normalized()
                peduncle = Axis.make("Cone peduncle", 3, ((*p, max(0.00065, radius * 0.43)),
                                      (*(p + axis_up * 0.0058), 0.00115)))
                sweep(cones, peduncle, 5, 0.01, 0)
                cone(cones, peduncle.points[-1], axis_up, rng.uniform(0.78, 1.15),
                     rng.random(), 1, detail=True)
                cone_count += 1
        elif rng.random() < 0.41:
            sweep(buds, axis, 5, 0.092, 0)
    for i, (points, rotations, scales) in enumerate(bins):
        if points:
            carrier(f"Canopy · sprays {i + 1:02}", canopy, geometry_group, prototypes[i], points, rotations, scales)
    if buds.faces:
        buds.object("Sparse dormant ramules", [materials[1]], dry_wood)
    if cones.faces:
        cones.object("Persistent seed cones", [materials[1], materials[2]], organs)
    return {
        "sprays": sum(len(points) for points, _, _ in bins),
        "needles": sum(len(points) * proto["needles"] for (points, _, _), proto in zip(bins, prototypes, strict=True)),
        "cones": cone_count,
        "prototypes": len(prototypes),
    }
