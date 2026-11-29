"""Original periodic cork fields and the Quercus suber organ atlases."""

import math

import numpy as np

from oak_materials import material_pbr, normal_from_height, png, texture_node
from oak_review import base_material


def smoothstep(low, high, value):
    step = np.clip((value - low) / (high - low), 0, 1)
    return step * step * (3 - 2 * step)


def grid(size):
    samples = (np.arange(size, dtype=np.float32) + 0.5) / size
    return np.meshgrid(samples, samples)


def value_noise(u, v, nx, ny, rng):
    x, y = u * nx, v * ny
    i, j = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    s, t = smoothstep(0, 1, x - i).astype(np.float32), smoothstep(0, 1, y - j).astype(np.float32)
    table = rng.random((ny, nx), dtype=np.float32)
    a, b, c, d = table[j % ny, i % nx], table[j % ny, (i + 1) % nx], table[(j + 1) % ny, i % nx], table[(j + 1) % ny, (i + 1) % nx]
    return (a + (b - a) * s) * (1 - t) + (c + (d - c) * s) * t


def cell_field(u, v, nx, ny, rng):
    x, y = u * nx, v * ny
    i, j = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    points = rng.uniform(0.10, 0.90, (ny, nx, 3)).astype(np.float32)
    first = np.full_like(x, np.inf)
    second = first.copy()
    near_x, near_y, next_x, next_y, value = [np.zeros_like(x) for _ in range(5)]
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            rs = points[(j + dy) % ny, (i + dx) % nx]
            a = (x - i - dx - rs[..., 0]).astype(np.float32)
            b = (y - j - dy - rs[..., 1]).astype(np.float32)
            distance = a * a + b * b
            take = distance < first
            place = distance < second
            second = np.where(take, first, np.where(place, distance, second))
            next_x = np.where(take, near_x, np.where(place, a, next_x))
            next_y = np.where(take, near_y, np.where(place, b, next_y))
            first = np.where(take, distance, first)
            near_x, near_y = np.where(take, a, near_x), np.where(take, b, near_y)
            value = np.where(take, rs[..., 2], value)
    gap = (second - first) / np.maximum(0.17, 2 * np.hypot(near_x - next_x, near_y - next_y))
    return gap, first, value


def mask_map(ao, smoothness, detail=None):
    return np.stack((np.zeros_like(ao), ao, np.ones_like(ao) if detail is None else detail, smoothness), axis=-1)


def write_pbr(directory, name, color, height, ao, smoothness, normal_scale, alpha=None, detail=None):
    prefix = directory / f"T_CorkOak_{name}"
    rgb = np.clip(color / 255, 0, 1)
    png(prefix.with_name(f"{prefix.name}_BaseColor.png"), np.dstack((rgb, alpha)) if alpha is not None else rgb)
    png(prefix.with_name(f"{prefix.name}_Normal.png"), normal_from_height(height, normal_scale))
    png(prefix.with_name(f"{prefix.name}_Mask.png"), mask_map(ao, smoothness, detail))


def cork_bark(textures, source, seed, size=2048):
    rng = np.random.default_rng(seed)
    x, y = grid(size)
    drift = value_noise(x, y, 8, 5, rng) - 0.5
    warp = value_noise(x, y, 37, 25, rng) - 0.5
    broad = value_noise(x, y, 5, 4, rng) - 0.5
    u = x + 0.045 * drift + 0.015 * warp + 0.011 * np.sin(math.tau * (y * 3 + x))
    v = y + 0.102 * value_noise(x, y, 10, 5, rng) + 0.026 * warp
    gap, radius, plate = cell_field(u, v, 16, 5, rng)
    chipping = value_noise(x, y, 108, 91, rng)
    medium = value_noise(x, y, 52, 35, rng)
    lamina = smoothstep(0.023 + 0.035 * chipping, 0.155 + 0.038 * medium, gap)
    rim = smoothstep(0.066, 0.28, gap)
    fissure2, _, _ = cell_field(u + 0.017 * medium, v + 0.023 * warp, 44, 22, rng)
    split = (1 - smoothstep(0.021, 0.088, fissure2)) * smoothstep(0.31, 0.61, medium)
    _, pits, _ = cell_field(x + 0.003 * chipping, y, 285, 198, rng)
    grit = value_noise(x, y, 719, 579, rng)
    fibres = value_noise(x + 0.004 * chipping, y, 227, 78, rng)
    pores = (1 - smoothstep(0.006, 0.095, pits)) * (0.38 + 0.62 * grit)
    chips = smoothstep(0.49, 0.78, chipping) * (0.4 + 0.6 * (1 - rim))
    height = np.clip(0.055 + lamina * (0.58 + 0.18 * plate + 0.15 * medium - 0.055 * radius)
                     + 0.075 * rim - 0.14 * split * lamina - 0.085 * chips + 0.11 * broad, 0, 1)
    micro_height = 0.058 * height + 0.031 * chipping + 0.020 * fibres + 0.0060 * grit - 0.023 * pores

    color = np.zeros((*x.shape, 3), dtype=np.float32) + (72, 60, 52)
    color += (18 * lamina + 19 * broad + 19 * (plate - 0.5) + 27 * (chipping - 0.5) - 22 * pores)[..., None]
    color += (value_noise(x, y, 29, 19, rng) - 0.50)[..., None] * (30, 18, 12)
    color += (fibres - 0.50)[..., None] * (22, 18, 16)
    aging = smoothstep(0.39, 0.78, medium + 0.21 * broad) * lamina
    color += aging[..., None] * (17, 22, 24)
    color += ((1 - lamina) * (0.16 + 0.84 * medium))[..., None] * (12, 3, -2)
    occlusion = np.clip(0.48 + 0.50 * lamina - 0.13 * split - 0.09 * pores, 0.33, 1)
    smoothness = np.clip(0.14 + 0.07 * plate + 0.06 * (1 - lamina) + 0.038 * grit, 0, 1)
    moisture = np.clip(0.14 + 0.56 * (1 - lamina) + 0.19 * split + 0.09 * broad, 0, 1)
    write_pbr(textures, "Bark", color, micro_height, occlusion, smoothness, 77.0, detail=moisture)
    png(source / "T_CorkOak_Bark_Height.png", height[..., None])
    png(source / "T_CorkOak_Bark_Porosity.png", pores[..., None])
    return height.astype(np.float32)


# Lengths are measured in the geometry. Widths are expressed as fractions of each length.
MORPHOTYPES = ((0.248, 0.52, 5, 0.10), (0.193, 0.59, 6, 0.07), (0.279, 0.44, 5, 0.115),
               (0.222, 0.44, 7, 0.044), (0.303, 0.40, 5, 0.07))
VARIANTS = len(MORPHOTYPES)


def blade_width(t, variant, side=1):
    radius, centroid, teeth, depth = MORPHOTYPES[variant]
    t = np.clip(t, 0, 1)
    t = t ** (0.64 + 0.67 * centroid)
    smooth = np.maximum(0, np.sin(math.pi * t)) ** (0.62 + 0.22 * centroid)
    tap = 1 - smoothstep(0.82, 1, t) * 0.26
    serration = np.maximum(0, 1 - 6.0 * np.abs((teeth * t + 0.09 * side) % 1 - 0.63)) ** 1.35
    return radius * smooth * tap * (1 + (depth * serration - 0.035) * smoothstep(0.18, 0.39, t))


def midrib(t, variant):
    return 0.018 * math.sin(variant * 1.83 + 0.65) * np.sin(math.pi * t)


def tile_uv(u, v, tile):
    return ((tile % 4 + u) * 0.25, (tile // 4 + v) * 0.25)


def blade_uv(s, t, tile):
    return tile_uv(0.50 + 1.32 * s, 0.075 + 0.85 * t, tile)


def blade_fields(s, t, variant, underside=False, dry=False):
    s = s - midrib(t, variant)
    left, right = blade_width(t, variant, -1), blade_width(t, variant, 1)
    outline = np.minimum.reduce((s + left, right - s, t * 0.82, (1 - t) * 0.82))
    alpha = smoothstep(-0.002, 0.003, outline)
    central = np.exp(-((s + 0.001) / np.maximum(0.0065, 0.014 * (1 - t))) ** 2)
    distance = np.abs(s)
    veins = np.zeros_like(t)
    areoles = np.zeros_like(t)
    total = MORPHOTYPES[variant][2]
    for i in range(total):
        root = 0.16 + 0.59 * i / total
        slope = (1.28 - i * 0.060) * distance + 0.93 * distance * distance
        vein_position = root + slope + 0.018 * (s > 0)
        veins = np.maximum(veins, np.exp(-((t - vein_position) / np.maximum(0.0045, 0.010 - distance * 0.028)) ** 2))
        side_rib = root + slope * 0.55 + 0.028 + 0.018 * np.sin(distance * 39)
        areoles = np.maximum(areoles, np.exp(-((t - side_rib) / 0.0037) ** 2))
    patch = 0.44 * np.sin(79 * s + 13 * np.sin(20 * t)) * np.cos(31 * t - 0.35 * variant)
    patch += 0.30 * np.sin(188 * s + 25 * t) * np.sin(121 * t - 112 * s)
    stipple = (np.cos(425 * t + 413 * s) * np.sin(688 * t - 510 * s))
    edge = smoothstep(0.005, 0.045, outline)
    if dry:
        base = (124, 91, 52)
        variation = 23 * patch - 25 * (1 - edge) + 18 * veins + 17 * central
    elif underside:
        base = (132 - 5 * variant, 145 - 3 * variant, 107 - 2 * variant)
        variation = 12 * patch + 9 * stipple + 13 * veins + 32 * central + 6 * areoles
    else:
        base = ((61, 77, 40), (67, 86, 40), (56, 76, 37), (77, 95, 42), (61, 79, 49))[variant]
        variation = 15 * patch - 9 * (1 - edge) + 12 * veins + 20 * central + 3 * areoles
    rgb = np.asarray(base) + variation[..., None]
    height = 0.40 + 0.27 * central + 0.13 * veins + 0.035 * areoles + 0.058 * patch + 0.012 * stipple
    smoothness = np.clip((0.19 if dry else 0.26 if underside else 0.41) - 0.13 * central + 0.038 * patch, 0, 1)
    thickness = np.clip(0.59 + 0.21 * central + 0.085 * veins - 0.13 * (1 - edge) + 0.065 * patch, 0, 1)
    return rgb, height, smoothness, thickness, alpha


def spray_fields(x, y, index):
    lean = 0.19 * math.sin(1.7 * index - 0.31)
    stem = 0.50 + lean * (y - 0.11)
    alpha = smoothstep(-0.004, 0.002, 0.006 - abs(x - stem)) * (y >= 0.078) * (y < 0.92)
    rgb = np.broadcast_to((83.0, 99.0, 48.0), (*x.shape, 3)).copy()
    height = np.full_like(x, 0.48)
    smoothness, thickness = np.full_like(x, 0.27), np.full_like(x, 0.71)
    shoots = []
    for branch in range(6):
        bed = 0.19 + 0.108 * branch + 0.022 * math.sin(branch * 2.5 + index)
        side = (-1) ** (branch + index)
        rise = 0.17 + 0.055 * math.sin(branch * 0.88 + index)
        spread = side * (0.24 + 0.037 * math.sin(branch * 2.2 - index))
        x0 = 0.50 + lean * (bed - 0.11)
        proj = np.clip(((x - x0) * spread + (y - bed) * rise) / (spread * spread + rise * rise), 0, 1)
        twig = np.hypot(x - x0 - spread * proj, y - bed - rise * proj)
        alpha = np.maximum(alpha, smoothstep(-0.002, 0.002, 0.0044 - twig))
        for j in range(4):
            t = 0.24 + j * 0.222
            shoots.append((x0 + spread * t, bed + rise * t, side * (0.96 + (-1) ** j * 0.57),
                           0.149 + 0.036 * math.sin(2.1 * j + branch * 0.6 + index)))
    for j in range(7):
        y0 = 0.22 + j * 0.093
        shoots.append((0.50 + lean * (y0 - 0.11), y0, (-1) ** j * (0.79 - j * 0.049),
                       0.160 + 0.038 * math.sin(j * 1.27 + index)))
    for i, (cx, cy, a, length) in enumerate(shoots):
        t = ((x - cx) * math.sin(a) + (y - cy) * math.cos(a)) / length
        s = ((x - cx) * math.cos(a) - (y - cy) * math.sin(a)) / length
        color, relief, smooth, thick, shape = blade_fields(s, t, (index + i) % VARIANTS, underside=(index * 2 + i) % 11 < 2)
        choose = (shape > alpha) & (t > 0.01) & (t < 0.99)
        d = 0.93 + 0.075 * (i % 4)
        rgb[choose], height[choose], smoothness[choose], thickness[choose] = color[choose] * d, relief[choose], smooth[choose], thick[choose]
        alpha[choose] = shape[choose]
    return rgb, height, smoothness, thickness, alpha


def leaf_atlas(textures):
    tile_size = 512
    size = tile_size * 4
    color, height, rough, thickness, alpha = np.empty((size, size, 3), dtype=np.float32), *(
        np.empty((size, size), dtype=np.float32) for _ in range(4))
    x, y = grid(tile_size)
    for tile in range(16):
        a, b = tile // 4 * tile_size, tile % 4 * tile_size
        square = (slice(a, a + tile_size), slice(b, b + tile_size))
        if 10 <= tile <= 13:
            pixels = spray_fields(x, y, tile - 10)
        elif tile == 15:
            pixels = (np.broadcast_to((106, 106, 78), (*x.shape, 3)), np.full_like(x, 0.5),
                      np.full_like(x, 0.20), np.full_like(x, 0.73), np.ones_like(x))
        else:
            pixels = blade_fields((x - 0.50) / 1.32, (y - 0.075) / 0.85, (tile % VARIANTS) if tile != 14 else 2,
                                  underside=5 <= tile < 10, dry=tile == 14)
        for output, data in zip((color, height, rough, thickness, alpha), pixels):
            output[square] = data
    ao = np.clip(0.93 + 0.07 * height, 0, 1)
    wetness = np.clip(0.79 - 0.48 * rough + 0.11 * height, 0, 1)
    renewal = np.clip((1 - thickness) * 0.64 + 0.12 * height, 0, 1)
    write_pbr(textures, "Foliage", color, height, ao, rough, 2.1, alpha=alpha, detail=wetness)
    png(textures / "T_CorkOak_Foliage_Thickness.png", np.dstack((thickness, wetness, renewal)))


def organ_atlas(textures, seed):
    x, y = grid(1024)
    rng = np.random.default_rng(seed + 317)
    grain = value_noise(x, y, 193, 187, rng)
    small = value_noise(x, y, 97, 23, rng)
    cloudy = value_noise(x, y, 33, 29, rng)
    palettes = ((119, 77, 44), (119, 132, 58), (128, 119, 88), (86, 108, 51),
                (129, 126, 99), (121, 111, 76), (99, 73, 49), (109, 106, 95))
    sheen = (0.42, 0.42, 0.22, 0.24, 0.17, 0.22, 0.24, 0.15)
    index = np.minimum(3, (x * 4).astype(np.int32)) + 4 * (y > 0.5)
    color = np.asarray(palettes)[index] + (23 * (cloudy - 0.5) + 14 * (grain - 0.5) + 21 * (small - 0.5))[..., None]
    height = 0.42 + 0.23 * grain + 0.19 * small + 0.12 * cloudy
    write_pbr(textures, "Organs", color, height, 0.83 + 0.13 * cloudy, np.asarray(sheen)[index] + 0.035 * grain, 8.1)


def load_materials(textures):
    bark = material_pbr("CorkBark", "CorkOak_Bark", textures, 0.84)
    twig = material_pbr("CorkTwig", "CorkOak_Organs", textures, 0.29)
    organs = material_pbr("CorkOrgans", "CorkOak_Organs", textures, 0.68)
    leaf = material_pbr("CorkLeaf", "CorkOak_Foliage", textures, 0.43)
    spray = material_pbr("CorkSpray", "CorkOak_Foliage", textures, 0.47)
    for material in (leaf, spray):
        nodes, links = material.node_tree.nodes, material.node_tree.links
        bsdf = nodes.get("Principled BSDF")
        bsdf.inputs["IOR"].default_value = 1.41
        bsdf.inputs["Specular IOR Level"].default_value = 0.29
        color = bsdf.inputs["Base Color"].links[0].from_node
        thickness = texture_node(material, textures / "T_CorkOak_Foliage_Thickness.png", True, (-680, -715))
        red = nodes.new("ShaderNodeSeparateColor")
        links.new(thickness.outputs["Color"], red.inputs[0])
        weight = nodes.new("ShaderNodeMath")
        weight.operation = "MULTIPLY_ADD"
        weight.inputs[1].default_value = -0.23
        weight.inputs[2].default_value = 0.29
        links.new(red.outputs["Red"], weight.inputs[0])
        translucent = nodes.new("ShaderNodeBsdfTranslucent")
        links.new(color.outputs["Color"], translucent.inputs["Color"])
        combined = nodes.new("ShaderNodeMixShader")
        links.new(weight.outputs[0], combined.inputs[0])
        links.new(bsdf.outputs[0], combined.inputs[1])
        links.new(translucent.outputs[0], combined.inputs[2])
        output = nodes.get("Material Output")
        if material == spray:
            transparency = nodes.new("ShaderNodeBsdfTransparent")
            cutout = nodes.new("ShaderNodeMath")
            cutout.operation = "GREATER_THAN"
            cutout.inputs[1].default_value = 0.42
            links.new(color.outputs["Alpha"], cutout.inputs[0])
            clipped = nodes.new("ShaderNodeMixShader")
            links.new(cutout.outputs[0], clipped.inputs[0])
            links.new(transparency.outputs[0], clipped.inputs[1])
            links.new(combined.outputs[0], clipped.inputs[2])
            combined = clipped
        links.new(combined.outputs[0], output.inputs["Surface"])
    litter = material_pbr("CorkLitter", "CorkOak_Foliage", textures, 0.50)
    soil = base_material("Rocky siliceous soil", (0.16, 0.125, 0.09), roughness=0.92)
    nodes, links = soil.node_tree.nodes, soil.node_tree.links
    world = nodes.new("ShaderNodeTexCoord")
    large = nodes.new("ShaderNodeTexNoise")
    large.inputs["Scale"].default_value = 4.5
    large.inputs["Detail"].default_value = 4
    links.new(world.outputs["Object"], large.inputs["Vector"])
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = 0.22, (0.063, 0.044, 0.030, 1)
    ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = 0.78, (0.24, 0.19, 0.141, 1)
    links.new(large.outputs["Fac"], ramp.inputs[0])
    links.new(ramp.outputs[0], nodes.get("Principled BSDF").inputs["Base Color"])
    small = nodes.new("ShaderNodeTexNoise")
    small.inputs["Scale"].default_value = 156
    small.inputs["Detail"].default_value = 3.5
    links.new(world.outputs["Object"], small.inputs["Vector"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.64
    bump.inputs["Distance"].default_value = 0.013
    links.new(small.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], nodes.get("Principled BSDF").inputs["Normal"])
    return {"bark": bark, "twig": twig, "organs": organs, "leaf": leaf, "spray": spray, "litter": litter, "soil": soil}
