"""Metric bark relief and procedural tissue layers for Pinus cembra."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from larch_growth import LarchMesh, along_trunk, radial
from larch_hd_bark import (
    coordinates, curved_axis_coordinates, fracture, linear_color, mix, node, ramp, relief_nodes,
    scalar, set_attribute, smooth, texture, value_noise,
)


SCARS = ((5.21, 1.66, .051, .104, .036), (2.12, 2.30, .047, .073, .022))
PREFIX = "cembra"


@dataclass(frozen=True)
class BarkPalette:
    diffuse: str
    old: tuple[str, str, str, str]
    young: tuple[str, str, str]
    patina: tuple[str, str, str]
    crevice: tuple[str, str, str]
    inner: tuple[str, str, str]
    wet: str


CEMBRA_PALETTE = BarkPalette(
    "786553", ("493d34", "746455", "968b7b", "b2a796"), ("514035", "735d49", "957760"),
    ("706253", "8c8275", "afaa98"), ("2e2722", "4c3a2f", "715143"), ("493224", "7d553d", "a07e62"),
    "363029",
)


def bark_fields(angle, height, maturity, seed):
    """Interrupted axial grooves, squat split plates and occasional scar shoulders."""
    circumference = math.tau
    u = angle * 29 / circumference
    v = height / 0.141
    broad = value_noise(u * 7 / 29, v * .29, 7, seed)
    curl = value_noise(u, v * .67, 29, seed + 8)
    chips = value_noise(u * 3, v * 3.2, 87, seed + 16)
    twist = .39 * np.sin(angle * 4 + height * 3.7)
    a = u + (broad - .5) * 1.19 + (curl - .5) * .81 + (chips - .5) * .63 + twist
    b = v + (curl - .5) * .84 + .31 * np.sin(angle * 7 + v * .58)
    seam = fracture(a, b, 29, seed + 23)
    broken = .24 + .76 * smooth(.18, .77, value_noise(u * 2, v * .88, 58, seed + 38))
    division = (1 - smooth(.016, .18 + .04 * broad, seam)) * broken
    run = angle * 17 / circumference
    wandering = value_noise(run, height * 2.14, 17, seed + 49)
    fine_drift = value_noise(run * 3, height * 10.1, 51, seed + 53)
    centre = run + (wandering - .5) * 1.07 + (fine_drift - .5) * .38
    offset = centre - np.round(centre)
    interruption = smooth(.19, .74, value_noise(run, height * 2.0, 17, seed + 74))
    channel = (1 - smooth(.015, .078 + .062 * curl, np.abs(offset))) * interruption
    shoulder = np.exp(-((offset - .123) / .102) ** 2) * interruption
    scale_seam = fracture(a * 2.45 + .62 * chips, b * 3.19 - .63 * curl, 71, seed + 61)
    # The subsidiary fractures fade before crossing the angular seam.
    seam_weight = smooth(.0, .34, math.pi - np.abs(angle))
    short_splits = (1 - smooth(.018, .27, scale_seam)) * smooth(.16, .86, chips) * seam_weight
    lamellae = value_noise(u * 5 + .31 * np.sin(angle * 7), v * 5.3 + .52 * curl, 145, seed + 75)
    broken_lamella = (1 - smooth(.058, .29, np.abs(lamellae - .48))) * smooth(.44, .83, curl)
    strength = maturity * (.48 + .52 * smooth(.12, .85, broad))
    primary = strength * (
        .013 * (curl - .41) + (.006 + .004 * broad) * shoulder
        - division * (.009 + .013 * curl) - channel * (.015 + .021 * broad)
    )
    secondary = strength * (.0093 * (chips - .46) - .0089 * short_splits - .0058 * broken_lamella)
    recess = np.maximum(.94 * channel, np.maximum(.71 * division, .46 * short_splits))
    recess = np.maximum(recess, .38 * broken_lamella)
    inner = np.zeros_like(height)
    for alpha, z, width, tall, depth in SCARS:
        axial = (height - z) / tall
        lateral = .32 * np.arctan2(np.sin(angle - alpha), np.cos(angle - alpha)) / width + .28 * axial
        distortion = .17 * (chips - .5) + .105 * np.sin(6.6 * axial + alpha)
        distance = np.hypot(lateral + distortion, axial)
        core = np.exp(-(distance / .69) ** 4) * (.79 + .21 * curl)
        rim = np.exp(-((distance - .91) / .32) ** 2) * (.38 + .62 * broad)
        split_tail = np.exp(-(lateral / .15) ** 2 - ((axial + .81) / .59) ** 2) * (1 - core)
        primary *= 1 - .53 * core
        primary += depth * (-core + rim * .43 - split_tail * .28)
        secondary *= 1 - .66 * core
        inner = np.maximum(inner, np.maximum(.86 * core, .48 * split_tail))
    return primary, secondary, recess * (.32 + .68 * maturity), inner


def bole_relief(obj, leader, neighbour_axes, seed, *, prefix=PREFIX, fields=bark_fields,
                maturity_range=(2.15, 11.6), tag_regions=False):
    mesh = obj.data
    xyz = coordinates(mesh)
    x, y, z = xyz.T
    controls = np.array(leader.guides)
    dx = x - np.interp(z, controls[:, 2], controls[:, 0])
    dy = y - np.interp(z, controls[:, 2], controls[:, 1])
    angle = np.arctan2(dy, dx)
    maturity = .14 + .86 * (1 - smooth(*maturity_range, z))
    primary, secondary, fissure, inner = fields(angle, z, maturity, seed)
    fibres = np.column_stack((dx, dy, z + .039 * np.sin(5.1 * z + 6 * angle)))
    heights = np.argsort(z)
    z_sorted = z[heights]
    regions = np.zeros(len(xyz), dtype=np.int32) if tag_regions else None
    for index, axis in enumerate(neighbour_axes):
        bounds = np.array(axis.points)
        margin = max(axis.radii) * 1.35 + .024
        low, high = bounds.min(axis=0) - margin, bounds.max(axis=0) + margin
        a, b = z_sorted.searchsorted([low[2], high[2]])
        slab = heights[a:b]
        frame_xy = xyz[slab, :2]
        around = slab[np.all((frame_xy >= low[:2]) & (frame_xy <= high[:2]), axis=1)]
        if not len(around):
            continue
        frame, radii = curved_axis_coordinates(xyz[around], axis)
        across, slope, length = frame.T
        proximity = 1 - smooth(1.09, 1.52, np.hypot(across, slope) / np.maximum(.006, radii))
        weight = proximity * smooth(.035, min(.49, max(.142, 2.35 * axis.radii[0])), length)
        if regions is not None:
            regions[around[weight > .58]] = -1 if axis.root else axis.order
        ring = 12 if axis.root else 8
        u = np.arctan2(slope, across) * ring / math.tau
        v = length / (.104 if axis.root else .083)
        grain = value_noise(u, v * .69, ring, seed + index)
        wander = u + (grain - .5) * .81 + .16 * np.sin(v * 1.3 + index)
        edge = fracture(wander + .25 * np.sin(v), v, ring, seed + index)
        seam = np.abs(wander - np.round(wander))
        grooves = (1 - smooth(.018, .146, seam)) * smooth(.24, .79, grain)
        scales = (1 - smooth(.019, .19, edge)) * (.34 + .66 * grain)
        depth = np.minimum(.017 if axis.root else .0094, radii * .17)
        local_relief = depth * (.61 * (grain - .46) - grooves - .58 * scales)
        primary[around] += weight * (local_relief - primary[around])
        secondary[around] *= 1 - .61 * weight
        fissure[around] += weight * (np.maximum(.83 * grooves, .49 * scales) - fissure[around])
        fibres[around] += weight[:, None] * (frame + np.array(axis.points[0]) - fibres[around])
        if not axis.root:
            maturity[around] *= 1 - .61 * weight
        if axis.dead:
            distance = np.linalg.norm(xyz[around] - np.array(axis.points[-1]), axis=1)
            inner[around] = np.maximum(inner[around], .84 * (1 - smooth(.019, .055, distance)))
    above_soil = smooth(-.18, .10, z)
    primary *= above_soil
    secondary *= above_soil
    for name, value in (("primary_m", primary), ("secondary_m", secondary),
                        ("age", maturity), ("fissure", fissure), ("inner", inner)):
        set_attribute(mesh, f"{prefix}_{name}", value)
    set_attribute(mesh, f"{prefix}_fibre_m", fibres, "FLOAT_VECTOR")
    if regions is not None:
        set_attribute(mesh, "wood_region", regions, "INT")
    obj["relief_min_m"], obj["relief_max_m"] = (float(np.min(primary + secondary)), float(np.max(primary + secondary)))
    modifier = obj.modifiers.new("Fissures and plates · metres", "NODES")
    modifier.node_group = relief_nodes(attribute_prefix=prefix)
    return modifier.node_group


def bark_material(*, species="Pinus cembra", prefix=PREFIX, palette=CEMBRA_PALETTE, adjustable=False,
                  smoother_inner=False):
    material = bpy.data.materials.new(f"{species} · Weathered bark")
    material.diffuse_color = linear_color(palette.diffuse)
    material.use_nodes = True
    material.displacement_method = "BOTH"
    outer = material.node_tree
    outer.nodes.clear()
    tree = bpy.data.node_groups.new(f"EVORIA · {species} bark layers", "ShaderNodeTree")
    moist = tree.interface.new_socket(name="Crevice moisture", in_out="INPUT", socket_type="NodeSocketFloat")
    moist.default_value, moist.min_value, moist.max_value = .12, 0, 1
    if adjustable:
        grain = tree.interface.new_socket(name="Fine surface relief", in_out="INPUT", socket_type="NodeSocketFloat")
        grain.default_value, grain.min_value, grain.max_value = 1.0, 0.0, 1.5
    tree.interface.new_socket(name="Surface", in_out="OUTPUT", socket_type="NodeSocketShader")
    tree.interface.new_socket(name="Micro displacement", in_out="OUTPUT", socket_type="NodeSocketVector")
    source = node(tree, "NodeGroupInput", (-1370, -625))
    output = node(tree, "NodeGroupOutput", (1660, 265))
    fields = {}
    for i, name in enumerate(("fibre_m", "age", "fissure", "inner")):
        attr = node(tree, "ShaderNodeAttribute", (-1470, 580 - i * 236), name)
        attr.attribute_name = f"{prefix}_{name}"
        fields[name] = attr.outputs["Vector" if i == 0 else "Fac"]
    strata = texture(tree, fields["fibre_m"], (1., 1., .48), 9.5, 3.0, (-1240, 580), "Exposure and patch age")
    fibre = texture(tree, fields["fibre_m"], (1., 1., .25), 53, 3.2, (-1240, 290), "Axial fibre")
    lamellae = texture(tree, fields["fibre_m"], (1., 1., 1.15), 115, 2.9, (-1240, -40), "Frayed lamellae")
    pores = texture(tree, fields["fibre_m"], (1., 1., .62), 415, 2.3, (-1240, -375), "Pores and sapwood fibre")
    old = ramp(tree, strata, zip((.21, .46, .69, .86), palette.old, strict=True),
               (-780, 575), "Old periderm · brown and muted mineral grey")
    young = ramp(tree, fibre, zip((.19, .45, .82), palette.young, strict=True),
                 (-780, 258), "Young bark · dark grey with muted russet")
    skin = mix(tree, fields["age"], young, old, (-480, 490), "Weathered outer layers")
    patina = scalar(tree, "MULTIPLY", strata, lamellae, (-930, -66), "Weathering by exposure")
    patina = scalar(tree, "SUBTRACT", patina, .22, (-735, -75))
    patina = scalar(tree, "MAXIMUM", patina, 0, (-540, -63))
    patina = scalar(tree, "MULTIPLY", patina, fields["age"], (-345, -64))
    surfaces = ramp(tree, lamellae, zip((.23, .53, .83), palette.patina, strict=True),
                    (-600, -630), "Fine weathered layers")
    skin = mix(tree, patina, skin, surfaces, (-245, 490), "Discontinuous mineral patina")
    crack = ramp(tree, fibre, zip((.20, .48, .81), palette.crevice, strict=True),
                 (-780, -330), "Crevice interior · shadowed brown and oxidised wood")
    skin = mix(tree, fields["fissure"], skin, crack, (0, 490), "Fissures and splits")
    injury = ramp(tree, lamellae, zip((.24, .53, .80), palette.inner, strict=True),
                  (-510, -340), "Healed scar and sapwood")
    skin = mix(tree, fields["inner"], skin, injury, (236, 490), "Wound and worn wood")
    retention = scalar(tree, "MULTIPLY", fields["fissure"], source.outputs[moist.name], (10, -615), "Water retained in splits")
    skin = mix(tree, retention, skin, linear_color(palette.wet), (495, 490), "Localized moisture")
    dry = scalar(tree, "MULTIPLY_ADD", lamellae, .19, (32, -130), "Dry roughness range")
    dry.node.inputs[2].default_value = .71
    wet = scalar(tree, "MULTIPLY", retention, .37, (280, -600))
    rough = scalar(tree, "SUBTRACT", dry, wet, (510, 14), "Crevice roughness")
    if smoother_inner:
        fresh = scalar(tree, "MULTIPLY", fields["inner"], .19, (500, -140), "Freshly exposed periderm")
        rough = scalar(tree, "SUBTRACT", rough, fresh, (702, 22), "Smoother where bark has shed")
    relief = scalar(tree, "MULTIPLY", fibre, .53, (-15, -335))
    grit = scalar(tree, "MULTIPLY", pores, .55, (181, -337))
    relief = scalar(tree, "ADD", relief, grit, (382, -308))
    relief = scalar(tree, "ADD", relief, lamellae, (590, -285), "Fibre, pores and fine edges")
    normal = node(tree, "ShaderNodeBump", (805, -194), "Submillimetre bark layers")
    normal.inputs["Distance"].default_value = .00160
    normal.inputs["Strength"].default_value = .80
    tree.links.new(relief, normal.inputs["Height"])
    displacement = node(tree, "ShaderNodeDisplacement", (1200, -200), "Fine displacement · metres")
    displacement.inputs["Scale"].default_value = .00145
    if adjustable:
        relief_gain = source.outputs[grain.name]
        if smoother_inner:
            aged = scalar(tree, "MULTIPLY_ADD", fields["inner"], -.66, (280, -803), "Less coarse grain on young tissue")
            aged.node.inputs[2].default_value = 1.0
            relief_gain = scalar(tree, "MULTIPLY", relief_gain, aged, (614, -807), "Tissue-dependent relief")
        tree.links.new(relief_gain, normal.inputs["Strength"])
        amplitude = scalar(tree, "MULTIPLY", relief_gain, .00145, (876, -610), "Displacement in metres")
        tree.links.new(amplitude, displacement.inputs["Scale"])
    tree.links.new(lamellae, displacement.inputs["Height"])
    bsdf = node(tree, "ShaderNodeBsdfPrincipled", (1080, 470), "Bark surface")
    for out, key in ((skin, "Base Color"), (rough, "Roughness"), (normal.outputs["Normal"], "Normal")):
        tree.links.new(out, bsdf.inputs[key])
    tree.links.new(bsdf.outputs[0], output.inputs["Surface"])
    tree.links.new(displacement.outputs[0], output.inputs["Micro displacement"])
    layers = node(outer, "ShaderNodeGroup", (0, 0))
    layers.node_tree = tree
    end = node(outer, "ShaderNodeOutputMaterial", (330, 0))
    outer.links.new(layers.outputs["Surface"], end.inputs["Surface"])
    outer.links.new(layers.outputs["Micro displacement"], end.inputs["Displacement"])
    return material


def lifted_scales(bole, leader, collection, material, seed, *, prefix=PREFIX, scar=SCARS[0],
                  width_range=(.020, .056), height_range=(.031, .092), spacing=.092, maximum=93,
                  lift_range=(.0018, .0067), candidates=260):
    rng = random.Random(seed + 534)
    graph = bpy.context.evaluated_depsgraph_get()
    evaluated = bole.evaluated_get(graph).data
    bvh = BVHTree.FromObject(bole, graph)
    names = tuple(f"{prefix}_{field}" for field in ("fibre_m", "age", "fissure", "inner"))
    fields = [evaluated.attributes[name].data for name in names]
    samples = [[] for _ in fields]
    mesh = LarchMesh()
    hubs = []
    proposals = [(scar[1] + oz, scar[0] + oa)
                 for oz, oa in ((-.105, -.22), (.054, .28), (.145, -.36), (-.160, .45))]
    proposals.extend((rng.uniform(.24, 6.5), rng.uniform(0, math.tau)) for _ in range(candidates))
    columns, rows = 9, 11
    for height, angle in proposals:
        centre, radius = along_trunk(leader, height)
        estimated = centre + radial(angle) * radius
        if any((estimated - prior).length < spacing for prior in hubs):
            continue
        width, tall = rng.uniform(*width_range), rng.uniform(*height_range)
        lift, lean, phase = rng.uniform(*lift_range), rng.uniform(-.42, .42), rng.random() * math.tau
        top, lower, indices = [], [], []
        for i in range(rows):
            t = i / (rows - 1)
            taper = .22 + .78 * math.sin(math.pi * (.06 + .86 * t)) ** .84
            for j in range(columns):
                s = j / (columns - 1) - .5
                lobes = .63 * math.sin(8.7 * s + phase) + .37 * math.sin(16.6 * s - phase * 1.7)
                z = height + (t - .5) * tall + (.0043 * lobes - .009 * abs(s)) * t**1.8
                origin, width_at_z = along_trunk(leader, z)
                offset = width * taper * s + width * lean * (t - .5) + .005 * math.sin(7.5 * t + phase) * (1 - .20 * abs(s))
                direction = radial(angle + offset / width_at_z)
                hit, normal, face, _ = bvh.ray_cast(origin + direction * (width_at_z + .27), -direction, .48)
                if hit is None or normal.dot(direction) < .36:
                    break
                edge = lift * t**2.12 * (.74 + .20 * math.cos(4.6 * s + phase) + .06 * lobes)
                shift = -.0014 * (1 - t) + .00059 + edge
                top.append(hit + normal * shift)
                lower.append(hit + normal * (shift - .00110 - .0014 * (1 - t)))
                corners = evaluated.polygons[face].vertices
                indices.append(min(corners, key=lambda k: (evaluated.vertices[k].co - hit).length_squared))
            if len(top) != (i + 1) * columns:
                break
        if len(top) != rows * columns:
            continue
        hubs.append(estimated)
        base, stride = len(mesh.vertices), len(top)
        for point in (*top, *lower):
            mesh.point(point)
        samples[0].extend(tuple(fields[0][k].vector) for k in indices * 2)
        for values, field in zip(samples[1:], fields[1:], strict=True):
            values.extend(field[k].value for k in indices * 2)
        uv = ((0, 0), (1, 0), (1, 1), (0, 1))
        for i in range(rows - 1):
            for j in range(columns - 1):
                k = base + i * columns + j
                rim = (k, k+1, k+columns+1, k+columns)
                mesh.face(rim, uv)
                mesh.face(tuple(n + stride for n in reversed(rim)), uv)
        edge = (list(range(columns)) + [i * columns + columns - 1 for i in range(1, rows)]
                + list(range(stride - 2, stride - columns - 1, -1))
                + [i * columns for i in range(rows - 2, 0, -1)])
        for i, j in zip(edge, edge[1:] + edge[:1], strict=True):
            mesh.face((base+j, base+i, base+i+stride, base+j+stride), uv)
        if len(hubs) == maximum:
            break
    obj = mesh.object("Bark · anchored scale lips", [material], collection)
    for i, (name, value) in enumerate(zip(names, samples, strict=True)):
        set_attribute(obj.data, name, value, "FLOAT_VECTOR" if i == 0 else "FLOAT")
    obj["attached_scales"] = len(hubs)
    return obj
