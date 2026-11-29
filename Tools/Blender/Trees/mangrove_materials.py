"""Intrinsic colors and linear surface maps for Rhizophora mangle."""

import math

import bpy
import numpy as np

from beech_materials import hdrp_mask, noise
from oak_materials import normal_from_height, png, texture_node
from oak_review import base_material


LEAVES = (
    ("Broad", 0.126, 0.055, 0.50),
    ("Elliptic", 0.100, 0.043, 0.46),
    ("Obovate", 0.138, 0.060, 0.60),
    ("Young", 0.081, 0.031, 0.54),
    ("Weathered", 0.116, 0.051, 0.53),
)
ORGANS = ("Twig", "Stipule", "Calyx", "Petal", "Fruit", "GreenPropagule", "MaturePropagule", "Biofilm", "Barnacle")
PAD = 0.044


def blade_width(t, variant):
    t = np.clip(t, 0, 1)
    belly = LEAVES[variant][3]
    return np.maximum(0, np.sin(np.pi * t)) ** (0.69 if variant == 3 else 0.58) * (1 + 1.42 * (belly - 0.5) * (t - 0.49))


def leaf_uv(x, y, cell):
    return atlas_uv((x / 2 + 0.5, y), cell, 4)


def atlas_uv(uv, cell, tiles):
    u, v = uv
    return ((cell % tiles + PAD + (1 - 2 * PAD) * u) / tiles, (cell // tiles + PAD + (1 - 2 * PAD) * v) / tiles)


def plate_edges(u, v, cells, rng):
    """Distance to the closest boundary between two irregular bark plates."""
    count_x, count_y = cells
    x, y = u * count_x, v * count_y
    cell_x, cell_y = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    jitter = rng.uniform(0.20, 0.80, (count_y, count_x, 2)).astype(np.float32)
    first = np.full(u.shape, 10, np.float32)
    second = first.copy()
    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1):
            shift = jitter[(cell_y + oy) % count_y, (cell_x + ox) % count_x]
            distance = (x - cell_x - ox - shift[..., 0]) ** 2 + (y - cell_y - oy - shift[..., 1]) ** 2
            second = np.minimum(second, np.maximum(first, distance))
            first = np.minimum(first, distance)
    return np.sqrt(second) - np.sqrt(first)


def periodic_normal(height, scale):
    dx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * (-0.5 * scale)
    dy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * (-0.5 * scale)
    normal = np.stack((dx, dy, np.ones_like(dx)), axis=-1)
    return 0.5 + 0.5 * normal / np.linalg.norm(normal, axis=-1, keepdims=True)


def wood_maps(textures, source, stem, seed, root):
    size = 2048
    rng = np.random.default_rng(seed)
    coord = np.arange(size, dtype=np.float32) / size
    u, v = np.meshgrid(coord, coord)
    broad = noise(size, 7, 7, rng)
    weave = noise(size, 37, 14, rng)
    warp = noise(size, 29, 9, rng)
    fissure = plate_edges(u + 0.023 * warp, v + 0.009 * broad, (21, 17) if root else (29, 17), rng)
    crack = np.exp(-fissure * (11.5 if root else 8.6)) * np.clip(0.54 + 0.51 * weave + 0.34 * broad, 0.08, 1)
    fiber = noise(size, 154, 57, rng)
    grit = noise(size, 342, 309, rng)
    pores = np.maximum(0, noise(size, 290, 404, rng) - 0.46) * 1.8
    islands = noise(size, 51, 37, rng)
    lenticel = np.clip((noise(size, 78, 243, rng) - 0.53) * 2.6, 0, 0.88)
    height = (0.52 + (0.09 if root else 0.13) * weave + 0.07 * broad + 0.05 * fiber + 0.021 * grit
              - (0.19 if root else 0.29) * crack - 0.083 * pores - 0.032 * lenticel)
    chalk = np.clip(1.55 * (0.50 * islands + 0.52 * broad) - (0.12 if root else -0.04), 0, 0.69)
    scale = 0.98 + 0.18 * broad + 0.128 * weave + 0.048 * fiber - 0.33 * crack - 0.10 * pores - 0.13 * lenticel
    heart = np.array((0.38, 0.273, 0.215) if root else (0.337, 0.293, 0.249), np.float32)
    tint = np.array((0.035, 0.035, 0.045) if root else (0.131, 0.134, 0.134), np.float32)
    coat = np.clip(0.28 + 0.092 * broad + 0.10 * islands - 0.19 * crack, 0.04, 0.53)
    smooth = np.clip((0.34 if root else 0.245) + 0.077 * broad + 0.051 * weave - 0.104 * crack, 0.12, 0.51)
    ao = np.clip(1 - 0.29 * crack - 0.11 * pores, 0.60, 1)
    png(textures / f"T_{stem}_BaseColor.png", scale[..., None] * heart + chalk[..., None] * tint)
    png(textures / f"T_{stem}_Normal.png", periodic_normal(height, 6.8 if root else 9.8))
    png(textures / f"T_{stem}_Mask.png", hdrp_mask(ao, 0.76 - 0.38 * crack, smooth))
    png(source / f"T_{stem}_Height.png", height[..., None])
    png(source / f"T_{stem}_Retention.png", coat[..., None])


def leaf_fields(s, t, variant, lower):
    t = np.clip(t, 0, 1)
    width = blade_width(t, variant)
    offset = 0.032 * np.sin(2.6 * t + variant * 1.61) * np.sin(np.pi * t)
    side = np.clip(np.abs(s - offset) / np.maximum(0.026, width), 0, 1.5)
    u = t - 0.233 * side + 0.125 * side**2 + 0.022 * np.sin(6 * t + variant)
    lateral = np.maximum(0, np.cos(math.tau * (u * 10.5 + 0.075 * np.sin(16 * u)))) ** 25
    lateral *= np.clip(np.sin(np.pi * t) * 2.1, 0, 1) * np.clip(1.3 - side * 0.67, 0, 1)
    rib = np.exp(-np.abs(s - offset) / (0.018 - 0.011 * t)) * (0.93 - 0.53 * t)
    # Transverse veinlets and rare dark lower-surface dots, at submillimetre scale.
    veinlets = (np.sin(143 * t - 33 * s + 2.8 * np.sin(56 * s)) * np.sin(93 * s + 54 * t)) ** 11
    d1 = np.sin(578.7 * s + 739.7 * t + 6 * np.sin(131.44 * s))
    d2 = np.cos(1269.7 * s - 477.2 * t + 9.1 * np.sin(88.1 * t))
    dots = np.maximum(0, d1 * d2 - (0.87 if lower else 0.963)) * 5.7
    mottle = 0.51 * np.sin(13 * t + s * 12.4 + variant) * np.sin(9.5 * t - s * 7.1)
    mottle += 0.33 * np.sin(s * 56 + t * 24.5) * np.cos(45 * t - 26 * s)
    margin = np.clip((side - 0.73) / 0.31, 0, 1) * (0.13 if variant == 4 else 0.045)
    upper = ((0.238, 0.368, 0.134), (0.207, 0.322, 0.113), (0.254, 0.382, 0.145),
             (0.362, 0.47, 0.174), (0.310, 0.392, 0.149))
    tone = np.asarray(upper[variant], np.float32)
    if lower:
        tone = tone * (1.34, 1.16, 1.67) + (0.018, 0.023, 0.012)
    color = tone * (0.99 + 0.078 * mottle - 0.175 * dots)[..., None]
    color += (0.105 * rib + 0.020 * lateral + 0.004 * veinlets)[..., None] * (1, 0.95, 0.57)
    color = color * (1 - margin[..., None]) + margin[..., None] * (0.44, 0.378, 0.143)
    relief = (0.44 + (0.22 if lower else 0.095) * rib + (0.079 if lower else 0.032) * lateral +
              0.012 * mottle + 0.013 * veinlets - 0.02 * dots)
    smooth = (0.49 if lower else 0.67) + 0.051 * mottle - 0.055 * lateral - 0.09 * margin
    thickness = np.clip(0.31 + 0.34 * rib + 0.12 * lateral + 0.04 * mottle - 0.13 * side**2, 0.16, 0.86)
    return color, relief, smooth, thickness


def spray_fields(s, t, index):
    # Four crowns of three opposite pairs, projected orthogonally to the stalk.
    rgb = np.broadcast_to((0.244, 0.351, 0.131), (*s.shape, 3)).copy()
    relief = np.full_like(t, 0.47)
    smooth = np.full_like(t, 0.5)
    thick = np.full_like(t, 0.33)
    alpha = np.clip((0.016 - np.abs(s - 0.065 * np.sin(t * 3 + index))) * 140, 0, 1) * (t < 0.92)
    for node, row in enumerate((0.23, 0.46, 0.67)):
        for side in (-1, 1):
            tilt = 0.20 + node * 0.040 + (index - 1.4) * 0.048 * side
            x = (s - 0.045 * np.sin(t * 4 + index)) * side
            y = t - row
            forward = np.hypot(1, tilt)
            length = 0.83 - node * 0.062
            p = (x + y * tilt) / (length * forward)
            q = (y - x * tilt) / ((0.145 - node * 0.012) * forward)
            variant = (node + index + (1 if side > 0 else 0)) % len(LEAVES)
            width = blade_width(p, variant)
            silhouette = np.clip((np.minimum.reduce((p * 5, (1 - p) * 5, width - np.abs(q)))) * 29 + 0.48, 0, 1)
            p1, q1 = np.clip(p, 0.005, 0.995), np.clip(q, -0.99, 0.99)
            color, height, gloss, thickness = leaf_fields(q1, p1, variant, index == 2)
            # Dilate colors around the edges before HDRP downsamples the coverage.
            pad = np.minimum.reduce((p * 5, (1 - p) * 5, width - np.abs(q))) > -0.17
            rgb[pad], relief[pad], smooth[pad], thick[pad] = color[pad], height[pad], gloss[pad], thickness[pad]
            alpha = np.maximum(alpha, silhouette)
    return rgb, relief, smooth, thick, alpha


def leaf_atlas(textures):
    size, tile = 2048, 512
    rgba = np.zeros((size, size, 4), np.float32)
    nmap = np.empty((size, size, 3), np.float32)
    masks = np.empty_like(rgba)
    thickness_map = np.empty_like(nmap)
    q = np.linspace(0, 1, tile, dtype=np.float32)
    s, t = np.meshgrid((q - PAD) / (1 - 2 * PAD) * 2 - 1, (q - PAD) / (1 - 2 * PAD))
    for cell in range(16):
        a, b = cell % 4 * tile, cell // 4 * tile
        box = np.s_[b:b+tile, a:a+tile]
        if cell < 10:
            rgb, height, smooth, thick = leaf_fields(s, t, cell % 5, cell >= 5)
            alpha = np.ones_like(t)
        elif cell < 14:
            rgb, height, smooth, thick, alpha = spray_fields(s, t, cell - 10)
        else:
            rgb, height, smooth, thick = leaf_fields(s, t, cell - 14, cell == 15)
            alpha = np.ones_like(t)
        rgba[box] = np.dstack((rgb, alpha))
        nmap[box] = normal_from_height(height, 2.95)
        masks[box] = hdrp_mask(0.95 + 0.05 * thick, np.ones_like(t), smooth)
        thickness_map[box] = np.dstack((thick, 0.47 + 0.24 * thick, np.clip((t - 0.57) * 0.45, 0, 1)))
    for label, image in (("BaseColor", rgba), ("Normal", nmap), ("Mask", masks), ("Thickness", thickness_map)):
        png(textures / f"T_Mangrove_Leaf_{label}.png", image)


def organ_atlas(textures, seed):
    size, tile = 1536, 512
    colors = np.empty((size, size, 3), np.float32)
    normals = np.empty_like(colors)
    masks = np.empty((size, size, 4), np.float32)
    palette = ((0.34, 0.30, 0.192), (0.66, 0.411, 0.223), (0.59, 0.51, 0.263),
               (0.84, 0.76, 0.517), (0.37, 0.265, 0.171), (0.393, 0.48, 0.203),
               (0.373, 0.391, 0.163), (0.265, 0.277, 0.147), (0.50, 0.473, 0.398))
    rng = np.random.default_rng(seed)
    x, y = np.meshgrid(np.arange(tile, dtype=np.float32)/tile, np.arange(tile, dtype=np.float32)/tile)
    for i, color in enumerate(palette):
        a, b = i % 3 * tile, i // 3 * tile
        patch = noise(tile, 16, 9, rng)
        line = noise(tile, 97, 51, rng)
        speck = np.maximum(0, noise(tile, 82, 118, rng) - 0.41)
        gain = 1 + 0.20 * patch + 0.095 * line - 0.29 * speck
        tint = np.asarray(color, np.float32) * gain[..., None]
        if i in (5, 6):
            # The hypocotyl darkens toward its distal tip.
            tint *= (1 - 0.38 * np.maximum(0, y - 0.38))[..., None]
            tint += 0.04 * np.maximum(0, y - 0.63)[..., None] * (1, 0.4, 0.05)
        if i == 3:
            line += 0.16 * np.sin(x * 213 + 0.88 * np.cos(9 * y))
        height = 0.47 + 0.073 * patch + 0.047 * line - 0.066 * speck
        box = np.s_[b:b+tile, a:a+tile]
        colors[box] = tint
        normals[box] = normal_from_height(height, 4.65 if i in (7, 8) else 2.2)
        smooth = (0.48 if i in (1, 2, 5, 6, 7) else 0.33) + 0.07 * patch - 0.06 * speck
        masks[box] = hdrp_mask(1 - 0.17 * speck, np.ones_like(x), smooth)
    for label, image in (("BaseColor", colors), ("Normal", normals), ("Mask", masks)):
        png(textures / f"T_Mangrove_Organ_{label}.png", image)


def build_maps(textures, source, seed):
    textures.mkdir(parents=True, exist_ok=False)
    source.mkdir(parents=True, exist_ok=False)
    wood_maps(textures, source, "Mangrove_Bark", seed + 3, False)
    wood_maps(textures, source, "Mangrove_Rhizophore", seed + 4, True)
    leaf_atlas(textures)
    organ_atlas(textures, seed + 5)


def surface(name, stem, textures, tint=(1, 1, 1), leaf=False, card=False, normal_scale=1.0):
    material = base_material("M_Mangrove_" + name, (0.16, 0.17, 0.10) if leaf else (0.12, 0.077, 0.055))
    nodes, links = material.node_tree.nodes, material.node_tree.links
    principled = nodes["Principled BSDF"]
    color = texture_node(material, textures / f"T_Mangrove_{stem}_BaseColor.png", False, (-710, 465))
    mask = texture_node(material, textures / f"T_Mangrove_{stem}_Mask.png", True, (-710, -25))
    normal = texture_node(material, textures / f"T_Mangrove_{stem}_Normal.png", True, (-710, -345))
    multiply = nodes.new("ShaderNodeMixRGB")
    multiply.blend_type = "MULTIPLY"
    multiply.inputs[0].default_value = 1
    multiply.inputs[2].default_value = (*tint, 1)
    links.new(color.outputs["Color"], multiply.inputs[1])
    links.new(multiply.outputs[0], principled.inputs["Base Color"])
    invert = nodes.new("ShaderNodeMath")
    invert.operation = "SUBTRACT"
    invert.inputs[0].default_value = 1.0
    links.new(mask.outputs["Alpha"], invert.inputs[1])
    links.new(invert.outputs[0], principled.inputs["Roughness"])
    bump = nodes.new("ShaderNodeNormalMap")
    bump.inputs["Strength"].default_value = normal_scale
    links.new(normal.outputs["Color"], bump.inputs["Color"])
    links.new(bump.outputs["Normal"], principled.inputs["Normal"])
    if not leaf:
        return material
    principled.inputs["Specular IOR Level"].default_value = 0.32
    principled.inputs["Coat Weight"].default_value = 0.064
    thickness = texture_node(material, textures / "T_Mangrove_Leaf_Thickness.png", True, (-710, -670))
    component = nodes.new("ShaderNodeSeparateColor")
    links.new(thickness.outputs["Color"], component.inputs[0])
    spread = nodes.new("ShaderNodeMath")
    spread.operation = "MULTIPLY_ADD"
    spread.inputs[1].default_value = -0.31
    spread.inputs[2].default_value = 0.33
    links.new(component.outputs["Red"], spread.inputs[0])
    translucent = nodes.new("ShaderNodeBsdfTranslucent")
    links.new(color.outputs["Color"], translucent.inputs[0])
    mix = nodes.new("ShaderNodeMixShader")
    links.new(spread.outputs[0], mix.inputs[0])
    links.new(principled.outputs[0], mix.inputs[1])
    links.new(translucent.outputs[0], mix.inputs[2])

    transparent = nodes.new("ShaderNodeBsdfTransparent")
    clipping = nodes.new("ShaderNodeMath") if card else nodes.new("ShaderNodeNewGeometry")
    if card:
        clipping.operation = "LESS_THAN"
        clipping.inputs[1].default_value = 0.48
        links.new(color.outputs["Alpha"], clipping.inputs[0])
    shell = nodes.new("ShaderNodeMixShader")
    links.new(clipping.outputs[0] if card else clipping.outputs["Backfacing"], shell.inputs[0])
    links.new(mix.outputs[0], shell.inputs[1])
    links.new(transparent.outputs[0], shell.inputs[2])
    links.new(shell.outputs[0], nodes["Material Output"].inputs["Surface"])
    return material


def materials(textures):
    result = {
        "bark": surface("Bark", "Bark", textures, normal_scale=0.91),
        "root": surface("Rhizophore", "Rhizophore", textures, normal_scale=0.79),
        "leaf": surface("Leaf", "Leaf", textures, leaf=True, normal_scale=0.62),
        "spray": surface("Spray", "Leaf", textures, leaf=True, card=True, normal_scale=0.49),
        "organ": surface("Organ", "Organ", textures, normal_scale=0.67),
    }
    for band, tint in enumerate(((0.73, 0.77, 0.65), (0.84, 0.855, 0.76), (0.94, 0.92, 0.87))):
        result[f"tide{band}"] = surface(f"Tidal{band}", "Rhizophore", textures, tint=tint, normal_scale=0.79)
    return result
