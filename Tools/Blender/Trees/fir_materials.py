"""Original silver-fir PBR maps and Blender previews. All colour arrays are sRGB."""

import math

import bpy
import numpy as np

from oak_materials import material_pbr, png, texture_node
from oak_review import base_material


def periodic_field(size, columns, rows, seed):
    rng = np.random.default_rng(seed)
    values = rng.random((rows, columns), dtype=np.float32)
    x = np.arange(size, dtype=np.float32) * columns / size
    y = np.arange(size, dtype=np.float32) * rows / size
    ix, iy = x.astype(int), y.astype(int)
    sx, sy = x - ix, y - iy
    sx, sy = sx * sx * (3 - 2 * sx), sy * sy * (3 - 2 * sy)
    a, b = values[iy[:, None], ix], values[iy[:, None], (ix + 1) % columns]
    c, d = values[(iy + 1)[:, None] % rows, ix], values[(iy + 1)[:, None] % rows, (ix + 1) % columns]
    return (a + (b - a) * sx) * (1 - sy[:, None]) + (c + (d - c) * sx) * sy[:, None]


def regular_cells(size, columns, rows, distort, seed):
    y, x = np.mgrid[:size, :size].astype(np.float32) / size
    x = x * columns + distort * 0.76
    y = y * rows + distort * 0.53
    values = np.random.default_rng(seed).uniform(0.12, 0.88, (rows, columns, 3)).astype(np.float32)
    ix, iy = np.floor(x).astype(int), np.floor(y).astype(int)
    closest = np.full(x.shape, 1e4, np.float32)
    second = closest.copy()
    hue = np.zeros_like(x)
    for j in range(-1, 2):
        for i in range(-1, 2):
            entry = values[(iy + j) % rows, (ix + i) % columns]
            dx = ix + i + entry[:, :, 0] - x
            dy = iy + j + entry[:, :, 1] - y
            distance = np.power(np.abs(dx), 2.8) + np.power(np.abs(dy), 2.8)
            hue = np.where(distance < closest, entry[:, :, 2], hue)
            second = np.minimum(second, np.maximum(closest, distance))
            closest = np.minimum(closest, distance)
    return second - closest, hue


def tangent_normals(height, span, strength=1):
    metres_per_pixel = span / height.shape[0]
    dx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * (0.5 / metres_per_pixel)
    dy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * (0.5 / metres_per_pixel)
    normal = np.stack((-dx * strength, -dy * strength, np.ones_like(height)), axis=-1)
    return normal / np.linalg.norm(normal, axis=-1, keepdims=True) * 0.5 + 0.5


def hdrp_mask(ao, smooth, detail=0):
    return np.stack((np.zeros_like(ao), ao, np.full_like(ao, detail), smooth), axis=-1)


def bark_maps(folder, sources, seed):
    n = 2048
    macro = periodic_field(n, 5, 4, seed)
    warp = (periodic_field(n, 21, 26, seed + 1) - 0.5) * 0.50
    warp += (periodic_field(n, 59, 70, seed + 2) - 0.5) * 0.19
    seam, plate = regular_cells(n, 24, 16, warp, seed + 3)
    micro_seam, _ = regular_cells(n, 57, 44, warp, seed + 4)
    fibre = periodic_field(n, 174, 53, seed + 5) - 0.5
    grit = periodic_field(n, 419, 287, seed + 6) - 0.5
    pores = np.maximum(0, periodic_field(n, 690, 730, seed + 7) - 0.71)
    crack = np.exp(-seam / (0.043 + macro * 0.047))
    inner_rim = np.exp(-((seam - 0.115) / 0.073)**2)
    patina = periodic_field(n, 23, 17, seed + 8) * periodic_field(n, 46, 33, seed + 9)
    split = np.exp(-micro_seam * 17) * np.clip((0.52 - patina) * 2, 0, 1)
    height = (0.0032 * np.tanh(seam * 2.4) + 0.0018 * plate * (1 - crack) + 0.00075 * inner_rim
              - 0.0032 * crack - 0.00055 * split + 0.00062 * fibre + 0.00033 * grit - 0.0010 * pores)
    grey = (0.47 + 0.13 * (macro - 0.5) + 0.097 * (plate - 0.5) - 0.107 * crack
            - 0.017 * split + 0.030 * fibre + 0.036 * grit - 0.115 * pores)
    cool = np.clip((patina - 0.077) * 1.14, 0, 0.31)
    color = np.stack((grey + 0.011 - 0.054 * cool, grey + 0.008 + 0.021 * cool, grey - 0.008 + cool * 0.028), -1)
    ao = np.clip(0.97 - 0.23 * crack - 0.040 * split, 0, 1)
    smooth = 0.27 + 0.096 * macro - 0.090 * crack - 0.022 * grit
    png(folder / "T_Fir_Bark_BaseColor.png", color)
    png(folder / "T_Fir_Bark_Normal.png", tangent_normals(height, 1.38, .56))
    png(folder / "T_Fir_Bark_Mask.png", hdrp_mask(ao, smooth, 1))
    png(sources / "T_Fir_Bark_Height.png", ((height + .005) / .012)[..., None])

    n = 512
    fibre = periodic_field(n, 69, 12, seed + 11) - 0.5
    mids = periodic_field(n, 26, 17, seed + 14) - 0.5
    nodes = periodic_field(n, 39, 31, seed + 12)
    blister = np.maximum(0, nodes - 0.64)**1.9
    fine = periodic_field(n, 140, 120, seed + 13) - 0.5
    value = 0.42 + fibre * 0.065 + mids * 0.09 - 0.24 * blister + fine * 0.029
    rgb = np.stack((value + .038, value + .025, value - .007), -1)
    png(folder / "T_Fir_YoungBark_BaseColor.png", rgb)
    png(folder / "T_Fir_YoungBark_Normal.png", tangent_normals(fibre * .00029 + blister * .0027 + fine * .00024, .37))
    png(folder / "T_Fir_YoungBark_Mask.png", hdrp_mask(np.ones_like(value) * 0.98, 0.39 + fibre * .10, 1))


NEEDLE_VARIANTS = 5


def blade_fields(u, v, variant, reverse):
    """Needle reflectance, shadow-free, with two abaxial stomatal bands."""
    top = np.array([[.152, .259, .155], [.130, .226, .130], [.172, .286, .160],
                    [.171, .265, .145], [.189, .291, .157]], dtype=np.float32)[variant]
    groove = np.exp(-((u - .5) / .084)**2)
    edge = np.minimum(1, np.abs(u - .5) * 2)**3
    speckle = .006 * np.sin(u * 123 + v * 89) * np.cos(v * 173 - u * 22)
    hue = .033 * np.exp(-v * 7.8) + .018 * v - .018 * edge + speckle
    white = (np.exp(-((u - .269) / .137)**6) + np.exp(-((u - .731) / .137)**6))
    white *= (1 - 0.67 * np.exp(-v * 22)) * (1 - 0.73 * v**9)
    pore = np.cos(u * 420.0 + np.sin(u * 170) * 0.7) * np.cos(v * 487.0)
    if reverse:
        color = top + np.array((.088, .081, .075)) + hue[..., None]
        color += (white * (.85 + pore * .08))[..., None] * np.array((.263, .263, .239))
    else:
        color = top + (hue - .018 * groove)[..., None]
    return color, .36 + .06 * (1 - edge) - .09 * white * reverse, .49 - .19 * edge + .08 * groove


def needle_uv(width, along, variant, reverse):
    # 5 columns by 2 rows, a margin for isotropic mip filtering.
    return (variant + 0.07 + width * 0.86) / 5, (int(reverse) + 0.08 + along * 0.84) / 2


def needle_maps(folder):
    nx, ny = 640, 256
    y, x = np.mgrid[:ny, :nx].astype(np.float32)
    sx, sy = (x + .5) * 5 / nx, (y + .5) * 2 / ny
    u = np.clip((sx % 1 - 0.07) / .86, 0, 1)
    v = np.clip((sy % 1 - .08) / .84, 0, 1)
    colors, smooth, thickness = np.zeros((ny, nx, 3)), np.zeros_like(x), np.zeros_like(x)
    for variant in range(NEEDLE_VARIANTS):
        for reverse in (False, True):
            cell = (np.floor(sx) == variant) & (np.floor(sy) == int(reverse))
            c, s, t = blade_fields(u[cell], v[cell], variant, reverse)
            colors[cell], smooth[cell], thickness[cell] = c, s, t
    normal_x = np.sin((u - .5) * math.pi) * 0.29 + np.sin(u * 12 + .9) * .029
    normal_y = .065 * np.sin(v * 6 - 1)
    normal = np.stack((normal_x, normal_y, np.sqrt(1 - normal_x**2 - normal_y**2)), -1)
    png(folder / "T_Fir_Needles_BaseColor.png", colors)
    png(folder / "T_Fir_Needles_Normal.png", (normal + 1) / 2)
    png(folder / "T_Fir_Needles_Mask.png", hdrp_mask(np.ones_like(smooth), smooth))
    png(folder / "T_Fir_Needles_Thickness.png", thickness[..., None])


def accessory_maps(folder, version):
    n = 384
    y, x = np.mgrid[:n, :n].astype(np.float32) / n
    grain = periodic_field(n, 72, 31, version + 31) - .5
    patches = periodic_field(n, 18, 15, version + 32) - .5
    detail = periodic_field(n, 149, 151, version + 33) - .5
    for label, base, rough in (
        ("ConeGreen", (.365, .391, .185), .59), ("ConeRipe", (.393, .267, .170), .66),
        ("EndGrain", (.525, .411, .292), .70), ("Lichen", (.427, .467, .359), .76),
        ("Moss", (.235, .288, .123), .76), ("NeedleLitter", (.372, .251, .137), .72)
    ):
        if label == "EndGrain":
            rings = np.sqrt(((x - .51) * 1.05)**2 + (y - .48)**2)
            wave = 0.037 * np.sin(190 * rings + 2.8 * patches) + 0.025 * np.cos(317 * rings + 1.5 * grain)
        else:
            wave = 0.033 * np.sin(155 * x + 10 * detail) * (0.3 + 0.7 * y) if label.startswith("Cone") else 0
        values = np.asarray(base) + (grain * .075 + detail * .052 + patches * .082 + wave)[..., None]
        png(folder / f"T_Fir_{label}_BaseColor.png", values)
        h = .00047 * grain + .00023 * detail + .0026 * wave
        png(folder / f"T_Fir_{label}_Normal.png", tangent_normals(h, .26, .48))
        png(folder / f"T_Fir_{label}_Mask.png", hdrp_mask(0.96 + patches * .08, 1 - rough + grain * .10))


def leaf_material(label, directory, cutout):
    stem = "T_Fir_" + label
    mat = base_material(label, (.032, .068, .024), .62)
    mat.use_transparency_overlap = False
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = nodes.get("Principled BSDF")
    color = texture_node(mat, directory / (stem + "_BaseColor.png"), False, (-680, 220))
    normal = texture_node(mat, directory / (stem + "_Normal.png"), True, (-680, -140))
    mask = texture_node(mat, directory / (stem + "_Mask.png"), True, (-680, -380))
    thickness = texture_node(mat, directory / (stem + "_Thickness.png"), True, (-680, -620))
    node = nodes.new("ShaderNodeNormalMap")
    node.inputs["Strength"].default_value = 0.38 if cutout else 0.26
    links.new(normal.outputs["Color"], node.inputs["Color"])
    links.new(node.outputs["Normal"], shader.inputs["Normal"])
    invert = nodes.new("ShaderNodeMath")
    invert.operation = "SUBTRACT"
    invert.inputs[0].default_value = 1
    links.new(mask.outputs["Alpha"], invert.inputs[1])
    links.new(invert.outputs[0], shader.inputs["Roughness"])
    links.new(color.outputs["Color"], shader.inputs["Base Color"])
    translucency = nodes.new("ShaderNodeBsdfTranslucent")
    links.new(color.outputs["Color"], translucency.inputs["Color"])
    transmission = nodes.new("ShaderNodeMath")
    transmission.operation = "MULTIPLY_ADD"
    transmission.inputs[1].default_value = -.13
    transmission.inputs[2].default_value = .245
    links.new(thickness.outputs["Color"], transmission.inputs[0])
    opaque = nodes.new("ShaderNodeMixShader")
    links.new(transmission.outputs[0], opaque.inputs[0])
    links.new(shader.outputs[0], opaque.inputs[1])
    links.new(translucency.outputs[0], opaque.inputs[2])
    output = nodes.get("Material Output")
    if cutout:
        cutoff = nodes.new("ShaderNodeMath")
        cutoff.operation = "GREATER_THAN"
        cutoff.inputs[1].default_value = .35
        links.new(color.outputs["Alpha"], cutoff.inputs[0])
        orientation = nodes.new("ShaderNodeNewGeometry")
        front = nodes.new("ShaderNodeMath")
        front.operation = "SUBTRACT"
        front.use_clamp = True
        links.new(cutoff.outputs[0], front.inputs[0])
        links.new(orientation.outputs["Backfacing"], front.inputs[1])
        transparent = nodes.new("ShaderNodeBsdfTransparent")
        surface = nodes.new("ShaderNodeMixShader")
        links.new(front.outputs[0], surface.inputs[0])
        links.new(transparent.outputs[0], surface.inputs[1])
        links.new(opaque.outputs[0], surface.inputs[2])
        links.new(surface.outputs[0], output.inputs["Surface"])
    else:
        links.new(opaque.outputs[0], output.inputs["Surface"])
    return mat


def materials(folder, lab_textures):
    result = {
        label: material_pbr(label, "Fir_" + label, folder, normal_scale=strength)
        for label, strength in (("Bark", .86), ("YoungBark", .57), ("ConeGreen", .64), ("ConeRipe", .64),
                                ("EndGrain", .63), ("Moss", .32), ("Lichen", .55), ("NeedleLitter", .41))
    }
    result["Needles"] = leaf_material("Needles", folder, False)
    result["Sprays"] = leaf_material("Sprays", folder, True)
    result["Snow"] = base_material("Snow", (.71, .77, .80), .72)
    result["Ground"] = material_pbr("Review forest floor", "Lab_Ground", lab_textures)
    return result
