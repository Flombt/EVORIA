"""Photograph-free geometry and layered materials for the Larix HD master."""

import math

import bpy
import numpy as np
from mathutils import Vector

from oak_geometry import frame


# Azimuth, height, half-width along the bark, half-height, recess depth (m).
SCARS = ((4.20, 1.62, 0.052, 0.081, 0.021),
         (0.52, 2.67, 0.045, 0.069, 0.016),
         (2.31, 0.89, 0.032, 0.059, 0.012))


def smooth(lo, hi, values):
    t = np.clip((values - lo) / (hi - lo), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def noise_hash(x, y, seed):
    sample = np.sin(x * 127.1 + y * 311.7 + seed * 74.7) * 43758.5453
    return sample - np.floor(sample)


def value_noise(u, v, period, seed):
    x, y = np.floor(u), np.floor(v)
    a, b = smooth(0, 1, u - x), smooth(0, 1, v - y)
    left, right = x % period, (x + 1) % period
    lower = (1 - a) * noise_hash(left, y, seed) + a * noise_hash(right, y, seed)
    upper = (1 - a) * noise_hash(left, y + 1, seed) + a * noise_hash(right, y + 1, seed)
    return (1 - b) * lower + b * upper


def fracture(u, v, period, seed):
    """Distance to a warped split between unequal neighboring plates."""
    gx, gy = np.floor(u), np.floor(v)
    nearest = np.full(u.shape, np.inf)
    second = nearest.copy()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            x, y = gx + dx, gy + dy
            jx = 0.1 + 0.8 * noise_hash(x % period, y, seed)
            jy = 0.1 + 0.8 * noise_hash(x % period, y, seed + 17)
            distance = (x + jx - u) ** 2 + (y + jy - v) ** 2
            second = np.minimum(second, np.maximum(nearest, distance))
            nearest = np.minimum(nearest, distance)
    return np.sqrt(second) - np.sqrt(nearest)


def bark_patterns(angle, height, age, seed):
    tau = math.tau
    u = angle * (33 / tau)
    v = height / 0.205
    displacement = np.zeros_like(height)
    inner = displacement.copy()
    for alpha, z, width, tall, depth in SCARS:
        across = np.arctan2(np.sin(angle - alpha), np.cos(angle - alpha)) * 0.40
        axial = (height - z) / tall
        x = across / width + 0.16 * axial
        edge = value_noise(angle * 54 / tau, height * 28, 54, seed + 63)
        distance = np.hypot(x + 0.12 * np.sin(axial * 5 + alpha), axial) + 0.22 * (edge - 0.5)
        asymmetry = 0.78 + 0.17 * np.sin(angle * 39 + height * 53) + 0.15 * edge
        wound = np.exp(-(distance / 0.76) ** 4) * asymmetry
        shoulder = np.exp(-((distance - 0.99) / 0.37) ** 2) * asymmetry
        displacement += depth * (-wound + 0.55 * shoulder)
        inner = np.maximum(inner, wound * 0.88)
        u += np.tanh(x * 1.8) * 0.58 * np.exp(-distance**2 * 0.59)

    broad = value_noise(u * 7 / 33, v * 0.39, 7, seed + 4)
    warp = value_noise(u, v * 0.79, 33, seed + 2)
    chips = value_noise(u * 3, v * 2.7, 99, seed + 6)
    uu = u + (broad - 0.5) * 1.48 + (warp - 0.5) * 0.66 + (chips - 0.5) * 0.43
    vv = v + 0.51 * np.sin(3.0 * angle + 0.62 * v) + (warp - 0.5) * 0.92
    split = fracture(uu, vv, 33, seed)
    plate_edges = 1 - smooth(0.013, 0.135 + 0.045 * warp, split)
    local = value_noise(u * 2, v * 1.47, 66, seed + 21)
    continuity = 0.13 + 0.87 * smooth(0.23, 0.76, local)
    run = angle * (22 / tau)
    drift = value_noise(run, height * 1.62, 22, seed + 42)
    bends = value_noise(run * 2, height * 6.7, 44, seed + 73)
    fissure_u = run + (drift - 0.5) * 0.86 + (bends - 0.5) * 0.37
    seam = np.abs(fissure_u - np.round(fissure_u))
    interrupted = smooth(0.28, 0.75, value_noise(run, height * 1.57, 22, seed + 40))
    major_split = (1 - smooth(0.014, 0.068 + 0.043 * drift, seam)) * interrupted
    shoulder = np.exp(-((fissure_u - np.round(fissure_u) - 0.107) / 0.131) ** 2)
    strength = age * (0.40 + 0.60 * smooth(0.10, 0.83, broad))
    # Incise discontinuous cell edges under a stronger, one-sided longitudinal grain.
    primary = strength * (0.0092 * (warp - 0.47) + 0.0058 * shoulder * interrupted)
    primary -= strength * ((0.006 + 0.009 * warp) * plate_edges * continuity +
                           (0.009 + 0.018 * broad) * major_split)
    primary *= 1 - 0.85 * inner
    primary += displacement
    thin = fracture(uu * 3.0 - 0.28, vv * 3.6 + chips * 0.90, 99, seed + 41)
    flakes = (1 - smooth(0.025, 0.29, thin)) * smooth(0.17, 0.85, chips)
    secondary = strength * (0.0083 * (chips - 0.46) - 0.0089 * flakes + 0.003 * (local - 0.5))
    fissure = np.maximum(0.92 * major_split, 0.82 * plate_edges * continuity)
    fissure = np.maximum(fissure, 0.58 * flakes) * (0.41 + 0.59 * strength)
    return primary, secondary, fissure, inner


def set_attribute(mesh, name, values, kind="FLOAT"):
    attr = mesh.attributes.get(name)
    if attr is None:
        attr = mesh.attributes.new(name=name, type=kind, domain="POINT")
    member = "vector" if kind == "FLOAT_VECTOR" else "value"
    dtype = np.int32 if kind == "INT" else np.float32
    attr.data.foreach_set(member, np.asarray(values, dtype=dtype).ravel())


def coordinates(mesh):
    points = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", points)
    return points.reshape(-1, 3)


def axis_coordinates(points, axis):
    """Metric fibre coordinates centered on a local branch or root."""
    tangent = (axis.points[-1] - axis.points[0]).normalized()
    right, up = frame(tangent)
    a = np.array(axis.points[0])
    basis = np.array((right, up, tangent)).T
    return (points - a) @ basis


def curved_axis_coordinates(points, axis):
    closest = np.full(len(points), np.inf)
    coords = np.zeros_like(points)
    radius = np.zeros(len(points))
    for i, (start, end) in enumerate(zip(axis.points, axis.points[1:])):
        delta = np.array(end - start)
        relative = points - np.array(start)
        t = np.clip(np.einsum("ij,j->i", relative, delta) / (delta @ delta), 0.0, 1.0)
        radial = relative - t[:, None] * delta
        distance = np.einsum("ij,ij->i", radial, radial)
        use = distance < closest
        if not np.any(use):
            continue
        right, up = frame((end - start).normalized())
        coords[use, :2] = np.einsum("ij,kj->ik", radial[use], np.array((right, up)))
        coords[use, 2] = axis.lengths[i] + t[use] * (axis.lengths[i + 1] - axis.lengths[i])
        radius[use] = axis.radii[i] + t[use] * (axis.radii[i + 1] - axis.radii[i])
        closest[use] = distance[use]
    return coords, radius


def bole_relief(obj, crown, collars, seed):
    mesh = obj.data
    xyz = coordinates(mesh)
    x, y, z = xyz.T
    controls = np.array(crown.trunk.guides)
    dx = x - np.interp(z, controls[:, 2], controls[:, 0])
    dy = y - np.interp(z, controls[:, 2], controls[:, 1])
    age = 0.13 + 0.87 * (1 - smooth(2.0, 23.8, z))
    radial = np.interp(z, controls[:, 2], controls[:, 3])
    age *= smooth(0.42, 0.88, np.hypot(dx, dy) / np.maximum(0.014, radial))
    angle = np.arctan2(dy, dx)
    primary, secondary, fissure, inner = bark_patterns(angle, z, age, seed)
    fibres = np.column_stack((dx, dy, z + 0.064 * np.sin(angle * 6 + z)))
    # Transfer the flow onto root and collar axes gradually across each union.
    height_order = np.argsort(z)
    sorted_height = z[height_order]
    for index, axis in enumerate([*crown.roots, *collars]):
        bounds = np.array(axis.points)
        margin = max(axis.radii) * 1.36 + 0.032
        low, high = bounds.min(axis=0) - margin, bounds.max(axis=0) + margin
        start, end = sorted_height.searchsorted([low[2], high[2]])
        slab = height_order[start:end]
        across = xyz[slab, :2]
        near = slab[np.all((across >= low[:2]) & (across <= high[:2]), axis=1)]
        if not len(near):
            continue
        coords, radius = curved_axis_coordinates(xyz[near], axis)
        u, v, along = coords.T
        proximity = 1 - smooth(1.13, 1.53, np.hypot(u, v) / np.maximum(0.009, radius))
        along_weight = smooth(0.035, max(0.19, min(0.58, max(axis.radii) * 2.9)), along)
        weight = proximity * along_weight
        texture = coords + np.array(axis.points[0])
        fibres[near] += weight[:, None] * (texture - fibres[near])
        ring = 8 if axis.root else 6
        rotary = np.arctan2(v, u) * ring / math.tau
        distance = along / (0.129 if axis.root else 0.085)
        ruffle = value_noise(rotary, distance * 0.60, ring, seed + index)
        rough = value_noise(rotary * 3, distance * 1.4, ring * 3, seed + index + 29)
        flow = rotary + (ruffle - 0.5) * 0.86 + (rough - 0.5) * 0.31
        groove = (1 - smooth(0.012, 0.164, np.abs(flow - np.round(flow)))) * smooth(0.28, 0.74, ruffle)
        edge = fracture(flow * 2, distance * 0.88 + 0.67 * rough, ring * 2, seed + index)
        chips = (1 - smooth(0.023, 0.16, edge)) * smooth(0.17, 0.86, rough)
        strength = np.minimum(0.012 if axis.root else 0.0046, radius * 0.15)
        relief = strength * (0.63 * (rough - 0.48) - groove - 0.54 * chips)
        primary[near] += weight * (relief - primary[near])
        secondary[near] *= 1 - 0.62 * weight
        darkness = np.maximum(groove, 0.54 * chips) * np.minimum(0.86, 0.20 + radius * 4.1)
        fissure[near] += weight * (darkness - fissure[near])
        if not axis.root:
            age[near] *= 1 - 0.45 * weight
        if axis.dead:
            old_end = np.linalg.norm(xyz[near] - np.array(axis.points[-1]), axis=1)
            inner[near] = np.maximum(inner[near], 0.66 * (1 - smooth(0.010, 0.048, old_end)))
    exposed = smooth(-0.15, 0.14, z)
    primary *= exposed
    secondary *= exposed
    for name, values in (("larch_primary_m", primary), ("larch_secondary_m", secondary),
                         ("larch_age", age), ("larch_fissure", fissure), ("larch_inner", inner)):
        set_attribute(mesh, name, values)
    set_attribute(mesh, "larch_fibre_m", fibres, "FLOAT_VECTOR")
    obj["relief_min_m"] = float(np.min(primary + secondary))
    obj["relief_max_m"] = float(np.max(primary + secondary))
    obj["kernel_seed"] = seed
    modifier = obj.modifiers.new("Bark relief · metres", "NODES")
    modifier.node_group = relief_nodes()


def relief_nodes(*, attribute_prefix="larch"):
    tree = bpy.data.node_groups.new("EVORIA · Bark relief in metres", "GeometryNodeTree")
    for direction in ("INPUT", "OUTPUT"):
        tree.interface.new_socket(name="Geometry", in_out=direction, socket_type="NodeSocketGeometry")
    for name in ("Fissures and plates", "Secondary scales"):
        socket = tree.interface.new_socket(name=name, in_out="INPUT", socket_type="NodeSocketFloat")
        socket.default_value = 1.0
        socket.min_value, socket.max_value = 0.0, 1.4
    src = node(tree, "NodeGroupInput", (-640, 210))
    target = node(tree, "NodeGroupOutput", (380, 210))
    add = node(tree, "ShaderNodeMath", (-80, -45), "Total signed distance")
    add.operation = "ADD"
    for channel, field in enumerate(("primary_m", "secondary_m")):
        attr = node(tree, "GeometryNodeInputNamedAttribute", (-650, -55 - channel * 180))
        attr.data_type = "FLOAT"
        attr.inputs["Name"].default_value = f"{attribute_prefix}_{field}"
        weight = node(tree, "ShaderNodeMath", (-355, -55 - channel * 172))
        weight.operation = "MULTIPLY"
        tree.links.new(attr.outputs["Attribute"], weight.inputs[0])
        tree.links.new(src.outputs[channel + 1], weight.inputs[1])
        tree.links.new(weight.outputs[0], add.inputs[channel])
    normal = node(tree, "GeometryNodeInputNormal", (-80, -225))
    offset = node(tree, "ShaderNodeVectorMath", (110, -55))
    offset.operation = "SCALE"
    tree.links.new(normal.outputs["Normal"], offset.inputs[0])
    tree.links.new(add.outputs[0], offset.inputs["Scale"])
    place = node(tree, "GeometryNodeSetPosition", (140, 210))
    tree.links.new(src.outputs["Geometry"], place.inputs["Geometry"])
    tree.links.new(offset.outputs["Vector"], place.inputs["Offset"])
    tree.links.new(place.outputs["Geometry"], target.inputs["Geometry"])
    return tree


def node(tree, kind, location, label=None):
    item = tree.nodes.new(kind)
    item.location = location
    if label:
        item.label = label
    return item


def linear_color(hex_value):
    def linear(channel):
        v = channel / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (*(linear(int(hex_value[i:i+2], 16)) for i in (0, 2, 4)), 1.0)


def assign(tree, socket, value):
    if isinstance(value, bpy.types.NodeSocket):
        tree.links.new(value, socket)
    else:
        socket.default_value = value


def scalar(tree, operation, a, b, xy, label=None):
    item = node(tree, "ShaderNodeMath", xy, label)
    item.operation = operation
    assign(tree, item.inputs[0], a)
    assign(tree, item.inputs[1], b)
    return item.outputs[0]


def texture(tree, vector, stretch, scale, detail, location, label):
    mapping = node(tree, "ShaderNodeVectorMath", location, label)
    mapping.operation = "MULTIPLY"
    assign(tree, mapping.inputs[0], vector)
    mapping.inputs[1].default_value = stretch
    item = node(tree, "ShaderNodeTexNoise", (location[0] + 190, location[1]), label)
    tree.links.new(mapping.outputs["Vector"], item.inputs["Vector"])
    item.inputs["Scale"].default_value = scale
    item.inputs["Detail"].default_value = detail
    item.inputs["Roughness"].default_value = 0.61
    return item.outputs["Fac"]


def ramp(tree, value, swatches, location, label):
    item = node(tree, "ShaderNodeValToRGB", location, label)
    line = item.color_ramp
    line.interpolation = "EASE"
    for index, (position, tint) in enumerate(swatches):
        handle = line.elements[index] if index < 2 else line.elements.new(position)
        handle.position = position
        handle.color = linear_color(tint)
    assign(tree, item.inputs["Fac"], value)
    return item.outputs["Color"]


def mix(tree, factor, a, b, location, label):
    item = node(tree, "ShaderNodeMixRGB", location, label)
    for index, value in enumerate((factor, a, b)):
        assign(tree, item.inputs[index], value)
    return item.outputs[0]


def bark_material():
    material = bpy.data.materials.new("Larix · Bark and cambium")
    material.diffuse_color = linear_color("786554")
    material.use_nodes = True
    outer = material.node_tree
    outer.nodes.clear()
    tree = bpy.data.node_groups.new("EVORIA · Larix bark layers", "ShaderNodeTree")
    wet = tree.interface.new_socket(name="Moisture", in_out="INPUT", socket_type="NodeSocketFloat")
    wet.default_value = 0.11
    wet.min_value, wet.max_value = 0.0, 1.0
    tree.interface.new_socket(name="Surface", in_out="OUTPUT", socket_type="NodeSocketShader")
    tree.interface.new_socket(name="Displacement", in_out="OUTPUT", socket_type="NodeSocketVector")
    src = node(tree, "NodeGroupInput", (-1190, -650))
    output = node(tree, "NodeGroupOutput", (1710, 220))
    fields = {}
    for i, key in enumerate(("fibre_m", "age", "fissure", "inner")):
        attr = node(tree, "ShaderNodeAttribute", (-1330, 510 - i * 230), key)
        attr.attribute_name = "larch_" + key
        fields[key] = attr.outputs["Vector" if key == "fibre_m" else "Fac"]
    broad = texture(tree, fields["fibre_m"], (1, 1, 0.27), 8.5, 3.0, (-1060, 560), "Age and exposure mottling")
    grain = texture(tree, fields["fibre_m"], (1, 1, 0.24), 46, 3.3, (-1060, 240), "Axial ridges")
    micro = texture(tree, fields["fibre_m"], (1, 1, 0.50), 355, 2.4, (-1060, -66), "Fibres and pores")
    mottling = texture(tree, fields["fibre_m"], (1, 1, 0.81), 16, 2, (-1060, -390), "Sheltered patina")
    mature = ramp(tree, broad, ((0.22, "4c4139"), (0.44, "75685a"), (0.62, "949488"), (0.82, "b2aca3")),
                  (-615, 550), "Old bark · earth, taupe and mineral gray")
    young = ramp(tree, grain, ((0.20, "53443a"), (0.51, "78614b"), (0.84, "998064")),
                 (-615, 260), "Younger periderm")
    bark = mix(tree, fields["age"], young, mature, (-290, 430), "Growth stage")
    patina_mask = scalar(tree, "SUBTRACT", mottling, 0.46, (-565, -420), "Intermittent patches")
    patina_mask = scalar(tree, "MAXIMUM", patina_mask, 0.0, (-355, -465))
    patina_mask = scalar(tree, "MULTIPLY", patina_mask, fields["age"], (-154, -520))
    patina_mask = scalar(tree, "MULTIPLY", patina_mask, 2.2, (49, -643))
    patina = ramp(tree, micro, ((0.20, "5f5951"), (0.55, "818578"), (0.81, "afafa2")),
                  (-615, -128), "Fine weathered flakes")
    bark = mix(tree, patina_mask, bark, patina, (-60, 440), "Mineral and gray-green patina")
    recess = ramp(tree, grain, ((0.22, "392f29"), (0.50, "503b33"), (0.78, "805740")),
                   (-382, 70), "Brown and muted russet fissures")
    bark = mix(tree, fields["fissure"], bark, recess, (170, 440), "Inner fissure colour")
    inner = ramp(tree, grain, ((0.19, "3d2c25"), (0.55, "7e5138"), (0.83, "9d7551")),
                 (-375, -150), "Oxidised wood")
    bark = mix(tree, fields["inner"], bark, inner, (380, 440), "Old injuries")
    retention = scalar(tree, "MULTIPLY", fields["fissure"], src.outputs["Moisture"], (80, -420), "Moisture in crevices")
    bark = mix(tree, retention, bark, linear_color("483b33"), (610, 440), "Local wetting")
    rough = scalar(tree, "MULTIPLY_ADD", grain, 0.23, (-244, -160), "Dry roughness range")
    rough.node.inputs[2].default_value = 0.68
    retention = scalar(tree, "MULTIPLY", retention, 0.36, (327, -390))
    rough = scalar(tree, "SUBTRACT", rough, retention, (625, 42), "Wet roughness")
    detail = scalar(tree, "MULTIPLY_ADD", grain, 0.67, (188, -150), "Axial grain")
    detail.node.inputs[2].default_value = 0.02
    powder = scalar(tree, "MULTIPLY", micro, 0.61, (180, -632))
    height = scalar(tree, "ADD", detail, powder, (440, -170), "Grain and fine particles")
    bump = node(tree, "ShaderNodeBump", (840, -90), "Microrelief · under 1 mm")
    bump.inputs["Strength"].default_value = 0.79
    bump.inputs["Distance"].default_value = 0.00225
    assign(tree, bump.inputs["Height"], height)
    displacement = node(tree, "ShaderNodeDisplacement", (1200, -205), "Shader mesorelief")
    displacement.inputs["Scale"].default_value = 0.0019
    assign(tree, displacement.inputs["Height"], grain)
    bsdf = node(tree, "ShaderNodeBsdfPrincipled", (1120, 478), "Dry dielectric bark")
    assign(tree, bsdf.inputs["Base Color"], bark)
    assign(tree, bsdf.inputs["Roughness"], rough)
    assign(tree, bsdf.inputs["Normal"], bump.outputs["Normal"])
    tree.links.new(bsdf.outputs[0], output.inputs["Surface"])
    tree.links.new(displacement.outputs[0], output.inputs["Displacement"])
    layer = node(outer, "ShaderNodeGroup", (0, 0))
    layer.node_tree = tree
    end = node(outer, "ShaderNodeOutputMaterial", (315, 0))
    outer.links.new(layer.outputs["Surface"], end.inputs["Surface"])
    outer.links.new(layer.outputs["Displacement"], end.inputs["Displacement"])
    if hasattr(material, "displacement_method"):
        material.displacement_method = "BOTH"
    return material


def organ_material(name, dark, light, roughness, translucent=0.0):
    material = bpy.data.materials.new(name)
    material.diffuse_color = linear_color(light)
    material.use_nodes = True
    tree = material.node_tree
    tree.nodes.clear()
    position = node(tree, "ShaderNodeTexCoord", (-750, 230))
    signal = texture(tree, position.outputs["Object"], (0.55, 1, 1), 65, 2.6, (-550, 170), "Pigment variation")
    source = node(tree, "ShaderNodeObjectInfo", (-355, 520))
    scatter = scalar(tree, "MULTIPLY", source.outputs["Random"], 0.25, (-120, 415), "Spray variation")
    fac = scalar(tree, "ADD", signal, scatter, (60, 320))
    if translucent:
        uv = node(tree, "ShaderNodeSeparateXYZ", (-550, -190))
        assign(tree, uv.inputs[0], position.outputs["UV"])
        bands = node(tree, "ShaderNodeMath", (-330, -240), "Pale underside")
        bands.operation = "GREATER_THAN"
        assign(tree, bands.inputs[0], uv.outputs["Y"])
        bands.inputs[1].default_value = 0.064
        underside = scalar(tree, "MULTIPLY", bands.outputs[0], 0.13, (-130, -240))
        fac = scalar(tree, "ADD", fac, underside, (260, 310))
    tint = ramp(tree, fac, ((0.19, dark), (0.84, light)), (460, 310), "Intrinsic colour")
    shader = node(tree, "ShaderNodeBsdfPrincipled", (750, 310))
    assign(tree, shader.inputs["Base Color"], tint)
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Specular IOR Level"].default_value = 0.29
    output = node(tree, "ShaderNodeOutputMaterial", (1210, 310))
    surface = shader.outputs[0]
    if translucent:
        transmitted = node(tree, "ShaderNodeBsdfTranslucent", (750, -210), "Needle transmission")
        assign(tree, transmitted.inputs["Color"], tint)
        blend = node(tree, "ShaderNodeMixShader", (1000, 285))
        blend.inputs[0].default_value = translucent
        assign(tree, blend.inputs[1], surface)
        assign(tree, blend.inputs[2], transmitted.outputs[0])
        surface = blend.outputs[0]
    tree.links.new(surface, output.inputs["Surface"])
    return material
