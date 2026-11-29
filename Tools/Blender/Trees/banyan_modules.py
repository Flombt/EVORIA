"""Editable Geometry Nodes arrangement of the five sculpted blade prototypes."""

import math

import bpy
import numpy as np
from mathutils import Euler


def source_shoot(collection):
    existing = bpy.data.objects.get("Module_Alternate_Shoot")
    if existing:
        return existing
    prototypes = bpy.data.collections.new("Banyan blade prototypes for Geometry Nodes")
    for i in range(5):
        prototypes.objects.link(bpy.data.objects[f"Module_Leaf_{i + 1:02d}"])

    point_mesh = bpy.data.meshes.new("Alterable leaf attachment points")
    leaf_positions, scale, rotations, variants = [], [], [], []
    for i in range(9):
        station = i / 8
        phase = i * 2.3999632
        leaf_positions.append((.017 * math.sin(station * 7), station * .46, .062 * math.sin(station * math.pi * .8)))
        scale.append((1.07 - .20 * station, 1.07 - .20 * station, 1.07 - .20 * station))
        rotations.append(Euler((.14 + .38 * math.sin(phase), .34 * math.cos(phase), .96 * math.sin(phase)), "XYZ"))
        variants.append(i % 5)
    point_mesh.from_pydata(leaf_positions, [], [])
    for name, values in (("LeafScale", scale), ("LeafEuler", rotations)):
        attribute = point_mesh.attributes.new(name=name, type="FLOAT_VECTOR", domain="POINT")
        attribute.data.foreach_set("vector", np.asarray(values, dtype=np.float32).ravel())
    attribute = point_mesh.attributes.new(name="BladeVariant", type="INT", domain="POINT")
    attribute.data.foreach_set("value", variants)
    obj = bpy.data.objects.new("Module_Alternate_Shoot", point_mesh)
    obj.location.x = .51
    collection.objects.link(obj)

    graph = bpy.data.node_groups.new("Banyan • Alternate leaf module", "GeometryNodeTree")
    graph.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    graph.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    nodes = graph.nodes
    connect = graph.links.new
    incoming = nodes.new("NodeGroupInput")
    incoming.location = (-570, 245)
    out = nodes.new("NodeGroupOutput")
    out.location = (470, 245)
    source = nodes.new("GeometryNodeCollectionInfo")
    source.inputs["Collection"].default_value = prototypes
    source.inputs["Separate Children"].default_value = True
    source.inputs["Reset Children"].default_value = True
    source.location = (-575, 45)
    instances = nodes.new("GeometryNodeInstanceOnPoints")
    instances.inputs["Pick Instance"].default_value = True
    instances.location = (25, 245)
    convert = nodes.new("FunctionNodeEulerToRotation")
    convert.location = (-191, -173)

    def field(name, kind, y):
        data = nodes.new("GeometryNodeInputNamedAttribute")
        data.data_type = kind
        data.inputs["Name"].default_value = name
        data.label = name
        data.location = (-560, y)
        return data.outputs["Attribute"]

    connect(incoming.outputs["Geometry"], instances.inputs["Points"])
    connect(source.outputs[0], instances.inputs["Instance"])
    connect(field("BladeVariant", "INT", -91), instances.inputs["Instance Index"])
    connect(field("LeafEuler", "FLOAT_VECTOR", -267), convert.inputs["Euler"])
    connect(convert.outputs["Rotation"], instances.inputs["Rotation"])
    connect(field("LeafScale", "FLOAT_VECTOR", -434), instances.inputs["Scale"])
    realized = nodes.new("GeometryNodeRealizeInstances")
    realized.location = (250, 245)
    connect(instances.outputs["Instances"], realized.inputs["Geometry"])
    connect(realized.outputs["Geometry"], out.inputs["Geometry"])
    obj.modifiers.new("Editable arrangement of alternate leaves", "NODES").node_group = graph

    previous = collection.hide_viewport
    collection.hide_viewport = False
    bpy.context.view_layer.update()
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    faces = len(evaluated.data.polygons)
    collection.hide_viewport = previous
    if faces < 1000:
        raise ValueError(f"Geometry Nodes module is incomplete: {faces} evaluated faces")
    obj["verified_faces"] = faces
    print(f"Banyan Geometry Nodes: {len(variants)} instances, {faces} evaluated faces", flush=True)
    return obj
