"""Original material maps for black alder, in the tangent-space convention used by HDRP."""

import math

import numpy as np

from oak_materials import material_pbr, normal_from_height, png, texture_node


LEAVES = 5
ATLAS_COLUMNS = 4
LEAF_PALETTE = ((61, 94, 42), (67, 101, 45), (54, 86, 38), (68, 96, 48), (76, 110, 49))
NOTCH = (0.089, 0.064, 0.111, 0.035, 0.013)


def noise(size, x_period, y_period, rng):
    field = rng.random((y_period, x_period), dtype=np.float32)
    x = np.arange(size, dtype=np.float32) * (x_period / size)
    y = np.arange(size, dtype=np.float32) * (y_period / size)
    j, i = y.astype(np.int32), x.astype(np.int32)
    u, v = x - i, y - j
    u, v = (u * u * (3 - 2 * u))[None, :], (v * v * (3 - 2 * v))[:, None]
    a, b = field[j[:, None], i], field[j[:, None], (i + 1) % x_period]
    c, d = field[((j + 1) % y_period)[:, None], i], field[((j + 1) % y_period)[:, None], (i + 1) % x_period]
    return (a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v


def cells(size, columns, rows, x_warp, y_warp, rng):
    x = (np.arange(size, dtype=np.float32)[None, :] / size + x_warp) * columns
    y = (np.arange(size, dtype=np.float32)[:, None] / size + y_warp) * rows
    first = np.full(x.shape, np.inf, dtype=np.float32)
    second = first.copy()
    tint = np.zeros_like(first)
    i, j = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    centers = rng.uniform(0.05, 0.95, (rows, columns, 3)).astype(np.float32)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            center = centers[(j + dy) % rows, (i + dx) % columns]
            distance = (i + dx + center[..., 0] - x)**2 + (j + dy + center[..., 1] - y)**2
            is_nearer = distance < first
            tint = np.where(is_nearer, center[..., 2], tint)
            second = np.where(is_nearer, first, np.minimum(distance, second))
            first = np.minimum(first, distance)
    return np.sqrt(second) - np.sqrt(first), tint


def mask(ao, detail, roughness):
    return np.stack((np.zeros_like(roughness), ao, detail, 1 - roughness), axis=-1)


def save_set(output, name, color, height, ao, roughness, scale, detail=None, tile=False):
    if detail is None:
        detail = np.ones_like(roughness)
    prefix = output / f"T_BlackAlder_{name}"
    png(prefix.with_name(prefix.name + "_BaseColor.png"), color)
    if tile:
        dx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * 0.5
        dy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * 0.5
        normal = np.stack((-dx * scale, -dy * scale, np.ones_like(dx)), axis=-1)
        normal = normal / np.linalg.norm(normal, axis=-1, keepdims=True) * 0.5 + 0.5
    else:
        normal = normal_from_height(height, scale)
    png(prefix.with_name(prefix.name + "_Normal.png"), normal)
    png(prefix.with_name(prefix.name + "_Mask.png"), mask(ao, detail, roughness))


def bark_maps(textures, source):
    rng = np.random.default_rng(709311)
    size = 2048
    long_wave = noise(size, 6, 4, rng)
    warp = noise(size, 22, 13, rng)
    fibers = noise(size, 290, 35, rng)
    pores = noise(size, 430, 410, rng)
    breaks, age = cells(size, 13, 7, 0.022 * (long_wave - 0.5) + 0.014 * (warp - 0.5),
                        0.035 * (noise(size, 9, 12, rng) - 0.5), rng)
    fissure = np.exp(-np.power(breaks / (0.041 + 0.065 * warp), 1.45))
    subsidiary, _ = cells(size, 31, 16, 0.030 * (warp - 0.5), 0.024 * (long_wave - 0.5), rng)
    fractures = np.exp(-subsidiary * 19) * np.clip((long_wave - 0.19) * 1.35, 0, 0.78)
    grain = (fibers - 0.5) * 0.21 + (pores - 0.5) * 0.035
    height = 0.56 + 0.17 * age + 0.11 * (warp - 0.5) + grain - 0.40 * fissure - 0.13 * fractures
    stains = noise(size, 20, 14, rng) * 0.64 + 0.36 * noise(size, 65, 52, rng)
    warmth = np.clip((stains - 0.32) * 1.2, 0.0, 0.55)
    scalar = 14 * (long_wave - 0.5) + 23 * (age - 0.5) + 18 * (fibers - 0.5) + 11 * (pores - 0.5)
    scalar -= 16 * fissure + 7 * fractures
    color = (np.asarray((76, 71, 63), dtype=np.float32) + scalar[..., None]
             + warmth[..., None] * np.asarray((18, 9, -2), dtype=np.float32)) / 255
    ao = np.clip(0.96 - 0.43 * fissure - 0.16 * fractures, 0.48, 0.99)
    rough = np.clip(0.79 + 0.17 * (pores - 0.5) + 0.12 * fissure, 0.70, 0.95)
    save_set(textures, "Bark", color, height, ao, rough, 11.0, tile=True)
    png(source / "T_BlackAlder_Bark_Height.png", height[..., None])

    size = 1024
    wash = noise(size, 9, 6, rng)
    grain = noise(size, 134, 32, rng)
    fine = noise(size, 288, 276, rng)
    specks = np.zeros((size, size), dtype=np.float32)
    for _ in range(143):
        cx, cy = rng.integers(0, size, 2)
        rx = int(rng.integers(3, 32))
        ry = int(rng.integers(2, 7))
        x, y = np.meshgrid(np.arange(-rx, rx + 1), np.arange(-ry * 2, ry * 2 + 1))
        slant = rng.uniform(-0.1, 0.1)
        value = np.maximum(0.0, 1 - (x / rx)**2 - ((y - slant * x) / ry)**2)
        dst = np.ix_((cy + y[:, 0]) % size, (cx + x[0]) % size)
        specks[dst] = np.maximum(specks[dst], value * rng.uniform(0.48, 1))
    shading = 25 * (wash - 0.5) + 15 * (grain - 0.5) + 8 * (fine - 0.5)
    color = (np.array((105, 83, 69), dtype=np.float32) + shading[..., None]
             + specks[..., None] * np.array((28, 31, 26), dtype=np.float32)) / 255
    height = 0.55 + 0.19 * (grain - 0.5) + 0.07 * (fine - 0.5) + specks * 0.19
    save_set(textures, "Twigs", color, height, 0.96 - 0.06 * specks, 0.62 + 0.20 * fine, 6.0, tile=True)


def blade_width(t, variant):
    t = np.asarray(t)
    shoulder = 0.89 + 0.046 * variant
    curve = 0.97 * np.maximum(0, t)**(0.91 - 0.046 * variant) * np.maximum(0, 1 - t)**0.42
    teeth = 0.025 * np.cos((24 + variant) * math.tau * t) + 0.014 * np.sin((10.5 + 0.53 * variant) * math.tau * t)
    teeth *= np.minimum(1, np.maximum(0, (1.0 - t) * 15)) * np.minimum(1, np.maximum(0, t * 6))
    return curve * shoulder * (1 + teeth + 0.045 * np.sin(t * 11.5 + variant * 1.7))


def blade_tip(x, t, variant):
    return t - NOTCH[variant] * np.exp(-(x / 0.125)**2) * np.clip((t - 0.72) / 0.28, 0, 1)**2.1


def blade_uv(x, t, cell):
    return atlas_uv((x + 0.62) / 1.24, (t + 0.075) / 1.15, cell)


def atlas_uv(u, v, cell):
    return ((cell % ATLAS_COLUMNS + u) / ATLAS_COLUMNS, (cell // ATLAS_COLUMNS + v) / ATLAS_COLUMNS)


def blade_fields(x, t, variant):
    t = np.clip(t, -0.16, 1.15)
    width = blade_width(t, variant)
    mid = np.sin(t * 6.5 + variant * 0.72) * np.clip(t * (1 - t), 0, 1) * 0.041
    edge = width - np.abs(x - mid)
    opacity = np.clip(0.5 + edge * 365, 0, 1) * (t >= 0) * (t <= 1)
    transverse = np.abs(x - mid)
    base = np.exp(-(transverse / (0.011 - 0.0065 * np.clip(t, 0, 1)))**2)
    lateral = np.zeros_like(t)
    tertiary = np.zeros_like(t)
    for i in range(7):
        start = 0.113 + i * 0.109 + 0.027 * np.sin(variant * 1.8 + i * 1.37)
        path = start + transverse * (0.62 - 0.034 * i) + transverse * transverse * (0.61 + 0.22 * math.sin(i * 1.1))
        side = np.exp(-((t - path) / (0.0061 - 0.0019 * np.minimum(1, transverse / 0.43)))**2)
        lateral = np.maximum(lateral, side)
        tertiary = np.maximum(tertiary, np.exp(-((t - path - 0.029 - 0.013 * np.sin(transverse * 27 + i)) / 0.0027)**2))
    quilt = (np.sin(x * 57 + t * 43 + np.sin(t * 29)) * np.sin(t * 61 - x * 39) * 0.5 + 0.5)
    fine = np.sin(x * 585 + np.sin(t * 370)) * np.sin(t * 453 + np.cos(x * 239))
    broken = np.sin(x * 105 - t * 71 + np.sin(t * 81)) * np.cos(t * 134 + x * 52)
    sectors = np.sin(x * 13 + t * 18) * np.sin(t * 24 - x * 9)
    vein = 0.73 * base + 0.30 * lateral + 0.10 * tertiary
    scuff = np.maximum(0.0, (0.39 - edge) * (0.45 - broken) - 0.37) ** 0.72
    field = 6.5 * quilt + 8.0 * sectors + 4.2 * fine
    palette = np.array(LEAF_PALETTE[variant], dtype=np.float32)
    color = palette + field[..., None] * np.array((1.10, 1, 0.79)) + vein[..., None] * np.array((58, 47, 32))
    color += scuff[..., None] * np.array((154, 60, -31))
    height = 0.41 + 0.29 * base + 0.102 * lateral + 0.028 * tertiary + 0.064 * quilt + 0.029 * fine
    rough = np.clip(0.62 + 0.084 * quilt - 0.16 * vein + 0.036 * broken, 0.49, 0.77)
    thickness = np.clip(0.32 + 0.25 * vein + 0.14 * quilt, 0.18, 0.71)
    return color / 255, opacity, height, rough, thickness


def spray_layout(variant):
    for i in range(7):
        t = 0.18 + 0.110 * i
        side = 1 if (i + variant) % 2 == 0 else -1
        angle = side * (1.13 - 0.095 * i + 0.21 * math.sin(variant * 2 + i)) if i < 6 else 0.20 * math.sin(variant)
        length = (0.31 - 0.016 * i) * (0.94 + 0.14 * math.sin(variant + i * 1.72))
        yield (0.5 + side * 0.043 + 0.041 * math.sin(t * 7 + variant), t, angle, length, (i + variant) % LEAVES)


def spray_fields(u, v, variant):
    stem = 0.5 + 0.041 * np.sin(v * 7 + variant)
    rgba = np.zeros(u.shape + (4,), dtype=np.float32)
    rgba[..., :3] = (0.27, 0.38, 0.17)
    rgba[..., 3] = np.clip(0.5 + (0.008 - np.abs(u - stem)) * 360, 0, 1) * (v > 0.09) * (v < 0.91)
    rough = np.full_like(u, 0.65)
    height = np.full_like(u, 0.44)
    thick = np.full_like(u, 0.46)
    for ox, oy, angle, length, leaf in spray_layout(variant):
        du, dv = u - ox, v - oy
        x = (du * math.cos(angle) - dv * math.sin(angle)) / length
        t = (du * math.sin(angle) + dv * math.cos(angle)) / length
        corrected = t + NOTCH[leaf] * np.exp(-(x / 0.125)**2) * np.clip((t - 0.72) / 0.26, 0, 1)**2
        rgb, alpha, micro, cosine, thickness = blade_fields(x, corrected, leaf)
        present = alpha >= rgba[..., 3]
        padded = (np.abs(x) < 0.65) & (t > -0.05) & (t < 1.14)
        rgba[..., :3] = np.where((present & padded)[..., None], rgb, rgba[..., :3])
        rgba[..., 3] = np.maximum(rgba[..., 3], alpha)
        height, rough = np.where(present, micro, height), np.where(present, cosine, rough)
        thick = np.where(present, thickness, thick)
    return rgba[..., :3], rgba[..., 3], height, rough, thick


def leaf_atlas(output):
    size = 2048
    cell = size // ATLAS_COLUMNS
    rgb = np.zeros((size, size, 4), dtype=np.float32)
    rgb[..., :3] = (0.27, 0.38, 0.17)
    height, rough, thick = (np.ones((size, size), dtype=np.float32) * x for x in (0.5, 0.64, 0.45))
    values = (np.arange(cell, dtype=np.float32) + 0.5) / cell
    u, v = np.meshgrid(values, values)
    for index in (*range(LEAVES), *range(8, 14), 15):
        row, col = index // ATLAS_COLUMNS * cell, index % ATLAS_COLUMNS * cell
        target = np.s_[row:row + cell, col:col + cell]
        if index < LEAVES or index == 15:
            variant = 1 if index == 15 else index
            color, alpha, surface, roughness, thickness = blade_fields(u * 1.24 - 0.62, v * 1.15 - 0.075, variant)
            if index == 15:
                color *= (1.37, 0.77, 0.47)
        else:
            color, alpha, surface, roughness, thickness = spray_fields(u, v, index - 8)
        rgb[target] = np.dstack((color, alpha))
        height[target], rough[target], thick[target] = surface, roughness, thickness
    ao = np.clip(0.92 + 0.11 * height, 0.96, 1)
    save_set(output, "Leaves", rgb, height, ao, rough, 4.7)
    png(output / "T_BlackAlder_Leaves_Thickness.png", np.stack((thick, np.clip(0.79 - thick * 0.41, 0, 1), 1 - ao), axis=-1))


def habitat_atlas(output):
    rng = np.random.default_rng(84907)
    size = 1024
    coarse, fibers, granules = (noise(size, u, v, rng) for u, v in ((26, 24), (126, 41), (296, 302)))
    colors = np.array(((83, 96, 41), (123, 134, 105), (77, 58, 43), (114, 124, 54),
                       (133, 111, 43), (112, 64, 63), (80, 50, 48), (102, 81, 56)), dtype=np.float32)
    cell = size // 4
    color = np.zeros((size, size, 3), dtype=np.float32)
    for i in range(8):
        row = (i // 4) * cell * 2
        col = (i % 4) * cell
        target = np.s_[row:row + cell * 2, col:col + cell]
        texel = 23 * (coarse[target] - 0.5) + 33 * (fibers[target] - 0.5) + 19 * (granules[target] - 0.5)
        color[target] = (colors[i] + texel[..., None]) / 255
    height = 0.49 + 0.21 * fibers + 0.10 * coarse + 0.06 * granules
    save_set(output, "SmallSurfaces", color, height, 0.86 + 0.11 * coarse, 0.70 + 0.16 * granules, 6.0)


def material_set(textures, shared):
    specs = {"AlderBark": ("Bark", 0.85), "AlderTwigs": ("Twigs", 0.48),
             "AlderLeaf": ("Leaves", 0.62), "AlderSpray": ("Leaves", 0.57),
             "AlderLitter": ("Leaves", 0.68), "AlderSmall": ("SmallSurfaces", 0.60)}
    materials = {label: material_pbr(label, f"BlackAlder_{name}", textures, normal_scale=normal)
                 for label, (name, normal) in specs.items()}
    materials["Ground"] = material_pbr("Ground", "Lab_Ground", shared, normal_scale=0.76)
    materials["AlderBark"].diffuse_color = (0.091, 0.078, 0.066, 1)
    materials["AlderSmall"].diffuse_color = (0.14, 0.16, 0.078, 1)
    for name in ("AlderLeaf", "AlderSpray", "AlderLitter"):
        material = materials[name]
        material.diffuse_color = (0.12, 0.23, 0.068, 1)
        nodes, links = material.node_tree.nodes, material.node_tree.links
        surface, output = nodes.get("Principled BSDF"), nodes.get("Material Output")
        diffuse = next(node for node in nodes if node.label.endswith("_BaseColor"))
        surface.inputs["Specular IOR Level"].default_value = 0.28
        geom = nodes.new("ShaderNodeNewGeometry")
        sides = nodes.new("ShaderNodeMixRGB")
        sides.blend_type = "MULTIPLY"
        sides.inputs[2].default_value = (1.21, 1.30, 1.58, 1)
        links.new(geom.outputs["Backfacing"], sides.inputs[0])
        links.new(diffuse.outputs["Color"], sides.inputs[1])
        links.new(sides.outputs[0], surface.inputs["Base Color"])
        mix = nodes.new("ShaderNodeMixShader")
        trans = nodes.new("ShaderNodeBsdfTranslucent")
        links.new(diffuse.outputs["Color"], trans.inputs["Color"])
        thickness = texture_node(material, textures / "T_BlackAlder_Leaves_Thickness.png", True, (-680, -660))
        separate = nodes.new("ShaderNodeSeparateColor")
        links.new(thickness.outputs["Color"], separate.inputs[0])
        scatter = nodes.new("ShaderNodeMath")
        scatter.operation = "MULTIPLY_ADD"
        scatter.inputs[1].default_value, scatter.inputs[2].default_value = -0.26, 0.39
        links.new(separate.outputs["Red"], scatter.inputs[0])
        links.new(scatter.outputs[0], mix.inputs[0])
        links.new(surface.outputs[0], mix.inputs[1])
        links.new(trans.outputs[0], mix.inputs[2])
        g = nodes.new("ShaderNodeMath")
        g.operation, g.inputs[1].default_value = "GREATER_THAN", 0.41
        links.new(diffuse.outputs["Alpha"], g.inputs[0])
        clip = nodes.new("ShaderNodeMixShader")
        links.new(g.outputs[0], clip.inputs[0])
        links.new(nodes.new("ShaderNodeBsdfTransparent").outputs[0], clip.inputs[1])
        links.new(mix.outputs[0], clip.inputs[2])
        links.new(clip.outputs[0], output.inputs["Surface"])
    return materials
