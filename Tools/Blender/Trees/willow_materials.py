"""Original PBR maps for willow wood, lanceolate leaves and shoot cutouts."""

from dataclasses import dataclass
import math
import random

import numpy as np

from oak_materials import png, texture_node
from oak_review import base_material

TILE = 512
INSET = 0.02734375
SHOOT_ROOT = (0.5, 0.045)
SHOOT_WIDTH, SHOOT_LENGTH = 0.43, 0.73


def uv_in_tile(tile, u, v):
    scale = 1.0 - 2.0 * INSET
    return ((tile % 4 + INSET + u * scale) / 4, (tile // 4 + INSET + v * scale) / 4)


def blade_profile(t, variant):
    t = np.clip(t, 0, 1)
    outline = np.maximum(0, np.sin(np.pi * t ** variant["shape"]))
    return outline ** 1.13 * (1.19 - 0.38 * t)


def unorm(shape, seed, x, y):
    rng = np.random.default_rng(seed)
    nx, ny = shape
    grid = rng.random((ny, nx), dtype=np.float32)
    u, v = x * nx, y * ny
    i, j = np.floor(u).astype(np.int32), np.floor(v).astype(np.int32)
    fu, fv = u - i, v - j
    fu, fv = fu * fu * (3 - 2 * fu), fv * fv * (3 - 2 * fv)
    a = grid[j % ny, i % nx] * (1 - fu) + grid[j % ny, (i + 1) % nx] * fu
    b = grid[(j + 1) % ny, i % nx] * (1 - fu) + grid[(j + 1) % ny, (i + 1) % nx] * fu
    return (a * (1 - fv) + b * fv).astype(np.float32)


def fissures(x, y, nx, ny, seed, squish):
    rng = np.random.default_rng(seed)
    jitter = rng.uniform(0.045, 0.955, (ny, nx, 2)).astype(np.float32)
    u, v = x * nx, y * ny
    i, j = np.floor(u).astype(np.int32), np.floor(v).astype(np.int32)
    first = np.full(u.shape, np.inf, dtype=np.float32)
    second = first.copy()
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            si, sj = i + dx, j + dy
            sites = jitter[sj % ny, si % nx]
            distance = (si + sites[:, :, 0] - u) ** 2 + ((sj + sites[:, :, 1] - v) * squish) ** 2
            second = np.minimum(second, np.maximum(first, distance)).astype(np.float32)
            first = np.minimum(first, distance).astype(np.float32)
    return np.sqrt(second) - np.sqrt(first)


def coordinates(size):
    v = (np.arange(size, dtype=np.float32) + 0.5) / size
    return np.meshgrid(v, v)


def normal_map(height, width, length, repeat=False):
    h, w = height.shape
    if repeat:
        dx = (np.roll(height, -1, 1) - np.roll(height, 1, 1)) * (w / (2 * width))
        dy = (np.roll(height, -1, 0) - np.roll(height, 1, 0)) * (h / (2 * length))
    else:
        dy, dx = np.gradient(height, length / h, width / w)
    inv = 0.5 / np.sqrt(dx * dx + dy * dy + 1)
    return np.stack((0.5 - dx * inv, 0.5 - dy * inv, 0.5 + inv), axis=-1)


def pack_mask(ao, smooth):
    return np.stack((np.zeros_like(ao), ao, np.ones_like(ao), smooth), axis=-1)


def palette(value, tint, swing=1.0):
    return np.clip(np.asarray(tint) + (value[..., None] - 0.5) * swing, 0, 1)


def bark_textures(directory):
    # Dimensions match the 0.82 m tiling period in the swept wood UVs.
    x, y = coordinates(2048)
    long = unorm((34, 7), 911, x, y)
    bent_x = x + 0.082 * (unorm((5, 4), 16, x, y) - 0.5)
    bent_x += 0.024 * (unorm((9, 11), 29, x, y) - 0.5)
    bent_y = y + 0.062 * (unorm((6, 5), 44, x, y) - 0.5)
    major = fissures(bent_x, bent_y, 23, 4, 141, 1.16)
    minor = fissures(bent_x + 0.034 * long, bent_y, 52, 13, 432, 1.10)
    clear = np.exp(-major / (0.030 + 0.14 * long))
    seam = np.exp(-minor / (0.023 + 0.068 * long)) * (0.26 + 0.74 * long)
    grain = unorm((160, 49), 82, bent_x, bent_y)
    pores = unorm((437, 255), 62, x, y)
    fibril = unorm((380, 90), 19, x + 0.006 * long, y)
    pigment = unorm((9, 10), 527, x, y)
    weather = unorm((7, 3), 72, x, y)
    relief = (0.0038 * long + 0.0024 * grain + 0.00105 * fibril + 0.00049 * pores
              - 0.0061 * clear - 0.0018 * seam)
    lightness = (0.49 + 0.15 * (pigment - 0.5) + 0.14 * (long - 0.5) + 0.074 * (grain - 0.5)
                 + 0.058 * (pores - 0.5) - 0.19 * clear - 0.087 * seam)
    color = palette(lightness, (0.355, 0.337, 0.311))
    color += (weather[..., None] - 0.5) * np.array([0.036, 0.082, 0.045], dtype=np.float32)
    ao = np.clip(0.99 - clear * 0.34 - seam * 0.13 - 0.035 * (1 - grain), 0, 1)
    smooth = 0.24 + 0.10 * long + 0.062 * grain - 0.10 * clear
    stem = directory / "T_Willow_Bark"
    png(stem.with_name(stem.name + "_BaseColor.png"), color)
    png(stem.with_name(stem.name + "_Normal.png"), normal_map(relief, 0.82, 0.82, repeat=True))
    png(stem.with_name(stem.name + "_Mask.png"), pack_mask(ao, smooth))
    return relief


def wood_textures(directory):
    x, y = coordinates(1024)
    fibre = unorm((166, 21), 88, x + unorm((9, 8), 177, x, y) * 0.053, y)
    split = unorm((54, 15), 96, x, y)
    t = unorm((47, 88), 149, x, y)
    use = (split * 0.31 + fibre * 0.56 + t * 0.13)
    crease = np.maximum(0.0, 1.0 - fibre * 4.0) ** 2
    tint = palette(use - 0.14 * crease, (0.49, 0.371, 0.247), 0.45)
    png(directory / "T_Willow_Fibre_BaseColor.png", tint)
    png(directory / "T_Willow_Fibre_Normal.png",
        normal_map((use - 0.25 * crease) * 0.0026, 0.65, 0.83, repeat=True))
    png(directory / "T_Willow_Fibre_Mask.png", pack_mask(0.99 - 0.26 * crease, 0.35 + 0.17 * split))


def leaf_fields(s, t, index, reverse):
    t = np.clip(t, 0.0, 1.0)
    side = np.abs(s)
    side_veins = np.exp(-np.abs(np.sin(np.pi * (t * 22.0 - side * (0.56 + 0.22 * t)))) * 8.8)
    vein = np.exp(-side * (35 + 90 * t)) * (1.04 - 0.46 * t)
    variation = 0.048 * np.cos(t * 11.2 + s * 1.72 + index) + 0.023 * np.sin(43 * t + 13 * s + index)
    texture = 0.012 * np.sin(319 * t + 119 * s) * np.cos(82 * t - 299 * s)
    # Tiny pale strands follow the longitudinal direction and do not add metal.
    silk = (np.sin(s * 173 + 0.34 * np.sin(t * 68) + np.sin(t * 14 + 5 * s)) * 0.5 + 0.5) ** 11
    pigment = 0.5 + variation + texture + 0.091 * vein + 0.021 * side_veins
    if reverse:
        pigment += 0.018 * silk
        tint = (0.56 - 0.012 * index, 0.618 - 0.012 * index, 0.518 - 0.014 * index)
    else:
        tint = (0.369 - 0.011 * index, 0.486 - 0.011 * index, 0.241 - 0.006 * index)
    height = 0.00013 * vein + 0.000036 * side_veins + texture * 0.0004 + (0.000034 if reverse else 0.000012) * silk
    smooth = (0.28 if reverse else 0.39) - 0.07 * vein - 0.04 * variation - 0.029 * silk
    thickness = np.clip(0.26 + 0.52 * vein + 0.075 * side_veins - 0.17 * side + variation * 0.2, 0.08, 0.95)
    return palette(pigment, tint, 0.50), height, smooth, thickness


@dataclass(frozen=True)
class LeafPlacement:
    start: tuple
    end: tuple
    variant: int
    scale: float
    reverse: bool
    roll: float


def shoot_layout(index, variants):
    """A single alternating shoot and two non-symmetric laterals, in metres."""
    rng = random.Random(81 + index * 173)
    lean = rng.uniform(-0.12, 0.12)
    length = rng.uniform(0.43, 0.56)
    main = [(lean * t ** 1.31, length * t, -0.086 * t ** 2 + 0.031 * t)
            for t in (0.0, 0.21, 0.42, 0.63, 0.81, 1.0)]
    stems = [main]
    for sign, base_index in ((-1 if index % 2 else 1, 1), (1 if index % 2 else -1, 2)):
        bx, by, bz = main[base_index]
        side = rng.uniform(0.071, 0.132) * sign
        reach = rng.uniform(0.134, 0.20)
        stems.append([(bx + side * t, by + reach * t, bz + sign * 0.057 * t - 0.041 * t * t)
                      for t in (0.0, 0.42, 0.75, 1.0)])
    for sign, base_index in ((-1, 2), (1, 3)):
        bx, by, bz = main[base_index]
        reach_x, reach_y = sign * rng.uniform(0.063, 0.119), rng.uniform(0.08, 0.155)
        stems.append([(bx + reach_x * t, by + reach_y * t, bz - 0.046 * t)
                      for t in (0.0, 0.38, 0.68, 1.0)])
    leaves = []
    for sub_index, stem in enumerate(stems):
        count = rng.randint(13, 16) if sub_index == 0 else rng.randint(5, 8)
        for step in range(count):
            fraction = (0.20 if sub_index == 0 else 0.055) + 0.73 * (step + rng.uniform(0.14, 0.84)) / count
            where = fraction * (len(stem) - 1)
            segment = min(len(stem) - 2, int(where))
            k = where - segment
            origin = tuple(a + (b - a) * k for a, b in zip(stem[segment], stem[segment + 1]))
            kind = rng.randrange(len(variants))
            scale = rng.uniform(0.86, 1.10) * (1.0 - 0.22 * fraction ** 2)
            length = variants[kind]["length"] * scale
            sign = -1 if (step + sub_index + index) % 2 else 1
            angle = rng.uniform(0.54, 1.31) * sign
            end = (origin[0] + math.sin(angle) * length,
                   origin[1] + math.cos(angle) * length,
                   origin[2] + rng.uniform(-0.37, 0.33) * length)
            roll = rng.uniform(-1.12, 1.12)
            leaves.append(LeafPlacement(origin, end, kind, scale, rng.random() < 0.34, roll))
    return stems, leaves


def shoot_uv(x, y):
    return SHOOT_ROOT[0] + x / SHOOT_WIDTH, SHOOT_ROOT[1] + y / SHOOT_LENGTH


def tile_domain(resolution):
    x, y = coordinates(resolution)
    return (x - INSET) / (1.0 - 2.0 * INSET), (y - INSET) / (1.0 - 2.0 * INSET)


def paint_shoot(index, variants):
    u, v = tile_domain(TILE)
    x, y = (u - SHOOT_ROOT[0]) * SHOOT_WIDTH, (v - SHOOT_ROOT[1]) * SHOOT_LENGTH
    stems, leaves = shoot_layout(index, variants)
    alpha = np.zeros_like(x)
    color = np.tile(np.array([0.36, 0.44, 0.27], dtype=np.float32), (*x.shape, 1))
    normals = np.tile(np.array([0.5, 0.5, 1.0], dtype=np.float32), (*x.shape, 1))
    smooth = np.full_like(x, 0.31)
    thickness = np.full_like(x, 0.21)
    for i, stem in enumerate(stems):
        for a, b in zip(stem, stem[1:]):
            dx, dy = b[0] - a[0], b[1] - a[1]
            t = np.clip(((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy), 0, 1)
            distance = np.hypot(x - a[0] - t * dx, y - a[1] - t * dy)
            radius = (0.0014 if i == 0 else 0.00083) * (1 - 0.6 * b[1])
            a = np.clip(0.5 + (radius - distance) * 1280, 0, 1)
            color[a > alpha] = (0.405, 0.326, 0.213)
            alpha = np.maximum(alpha, a)
    for leaf in sorted(leaves, key=lambda item: item.start[2]):
        a, b = leaf.start, leaf.end
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy)
        from_start = ((x - a[0]) * dx + (y - a[1]) * dy) / length
        across = ((y - a[1]) * dx - (x - a[0]) * dy) / length
        start = min(0.0055, length * 0.12)
        t = (from_start - start) / (length - start)
        variant = variants[leaf.variant]
        serrations = 0.96 + 0.04 * np.cos(t * math.tau * 41 + leaf.variant)
        width = 0.5 * variant["width"] * leaf.scale * blade_profile(t, variant) * serrations
        across += np.sin(np.clip(t, 0, 1) * 2.52) * width * 0.18 * (-1 if leaf.roll < 0 else 1)
        distance = width - np.abs(across)
        leaf_alpha = np.clip(0.5 + distance * 1380, 0, 1) * (t > 0) * (t < 1)
        petiole = np.clip(0.5 + (0.00049 - np.abs(across)) * 1380, 0, 1) * (from_start > 0) * (from_start <= start)
        color[petiole > alpha] = (0.42, 0.41, 0.25)
        alpha = np.maximum(alpha, petiole)
        visible = leaf_alpha > 0.06
        s = np.clip(across[visible] / np.maximum(width[visible], 0.00001), -1, 1)
        hue, _, gloss, dense = leaf_fields(s, t[visible], leaf.variant, leaf.reverse)
        color[visible] = hue
        smooth[visible], thickness[visible] = gloss, dense
        normals[visible, 0] = 0.50 + math.cos(leaf.roll) * s * 0.11
        normals[visible, 1] = 0.50 + math.sin(leaf.roll) * 0.17
        normals[visible, 2] = 0.96
        alpha = np.maximum(alpha, leaf_alpha)
    return color, normals, smooth, thickness, alpha


def foliage_textures(directory, profile):
    size = TILE * 4
    color = np.empty((size, size, 4), dtype=np.uint8)
    normal = np.empty((size, size, 3), dtype=np.uint8)
    mask = np.empty((size, size, 4), dtype=np.uint8)
    thickness = np.empty((size, size, 3), dtype=np.uint8)
    u, v = tile_domain(TILE)
    leaves = profile["leaves"]
    as_byte = lambda values: np.rint(np.clip(values, 0, 1) * 255).astype(np.uint8)
    for tile in range(16):
        if tile < 10:
            index, reverse = divmod(tile, 2)
            s, t = np.clip(2 * u - 1, -1, 1), np.clip(v, 0, 1)
            rgb, relief, gloss, dense = leaf_fields(s, t, index, reverse)
            norms = normal_map(relief, leaves[index]["width"], leaves[index]["length"])
            alpha = np.ones_like(u)
        else:
            rgb, norms, gloss, dense, alpha = paint_shoot(tile - 10, leaves)
        ys = slice(tile // 4 * TILE, (tile // 4 + 1) * TILE)
        xs = slice(tile % 4 * TILE, (tile % 4 + 1) * TILE)
        color[ys, xs, :3], color[ys, xs, 3] = as_byte(rgb), as_byte(alpha)
        normal[ys, xs] = as_byte(norms)
        mask[ys, xs] = as_byte(pack_mask(0.88 + 0.11 * alpha, gloss))
        wet = np.clip(0.59 + 0.18 * np.cos(v * 5.7), 0.1, 1)
        autumn = np.clip(0.21 + 0.55 * (1.0 - np.cos(v * 2.3)) / 2, 0, 1)
        thickness[ys, xs] = as_byte(np.stack((dense, wet, autumn), axis=-1))
    png(directory / "T_Willow_Leaf_BaseColor.png", color)
    png(directory / "T_Willow_Leaf_Normal.png", normal)
    png(directory / "T_Willow_Leaf_Mask.png", mask)
    png(directory / "T_Willow_Leaf_Thickness.png", thickness)


def surface(directory, name, stem, color, normal_strength, cutout=False, leaf=False):
    material = base_material(name, color)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    path = directory / f"T_Willow_{stem}"
    maps = {suffix: texture_node(material, path.with_name(path.name + f"_{suffix}.png"), linear, (-545, offset))
            for suffix, linear, offset in (("BaseColor", False, 170), ("Normal", True, -70), ("Mask", True, -330))}
    links.new(maps["BaseColor"].outputs["Color"], bsdf.inputs["Base Color"])
    normal = nodes.new("ShaderNodeNormalMap")
    normal.inputs["Strength"].default_value = normal_strength
    links.new(maps["Normal"].outputs["Color"], normal.inputs["Color"])
    links.new(normal.outputs["Normal"], bsdf.inputs["Normal"])
    inverse = nodes.new("ShaderNodeMath")
    inverse.operation, inverse.inputs[0].default_value = "SUBTRACT", 1.0
    links.new(maps["Mask"].outputs["Alpha"], inverse.inputs[1])
    links.new(inverse.outputs[0], bsdf.inputs["Roughness"])
    if cutout:
        opacity = nodes.new("ShaderNodeMath")
        opacity.operation, opacity.inputs[1].default_value = "GREATER_THAN", 0.42
        links.new(maps["BaseColor"].outputs["Alpha"], opacity.inputs[0])
        links.new(opacity.outputs[0], bsdf.inputs["Alpha"])
    if leaf:
        bsdf.inputs["Specular IOR Level"].default_value = 0.32
        translucency = nodes.new("ShaderNodeBsdfTranslucent")
        links.new(maps["BaseColor"].outputs["Color"], translucency.inputs["Color"])
        mix = nodes.new("ShaderNodeMixShader")
        mix.inputs[0].default_value = 0.32 if cutout else 0.22
        links.new(bsdf.outputs[0], mix.inputs[1])
        if cutout:
            attenuated = nodes.new("ShaderNodeMixShader")
            clear = nodes.new("ShaderNodeBsdfTransparent")
            links.new(opacity.outputs[0], attenuated.inputs[0])
            links.new(clear.outputs[0], attenuated.inputs[1])
            links.new(translucency.outputs[0], attenuated.inputs[2])
            links.new(attenuated.outputs[0], mix.inputs[2])
        else:
            links.new(translucency.outputs[0], mix.inputs[2])
        output = mix.outputs[0]
        if not cutout:
            # The other geometric face handles this side, including its own albedo.
            side_gate = nodes.new("ShaderNodeMixShader")
            geometry = nodes.new("ShaderNodeNewGeometry")
            clear = nodes.new("ShaderNodeBsdfTransparent")
            links.new(geometry.outputs["Backfacing"], side_gate.inputs[0])
            links.new(output, side_gate.inputs[1])
            links.new(clear.outputs[0], side_gate.inputs[2])
            output = side_gate.outputs[0]
        links.new(output, nodes.get("Material Output").inputs["Surface"])
    return material


def materials(directory, profile):
    directory.mkdir(parents=True, exist_ok=True)
    relief = bark_textures(directory)
    png(directory / "T_Willow_Bark_Height.png", np.clip(0.54 + relief * 52, 0, 1)[..., None])
    wood_textures(directory)
    foliage_textures(directory, profile)
    return {
        "WillowBark": surface(directory, "WillowBark", "Bark", (0.122, 0.106, 0.086), 0.80),
        "WillowFibre": surface(directory, "WillowFibre", "Fibre", (0.22, 0.13, 0.065), 0.72),
        "WillowBlade": surface(directory, "WillowBlade", "Leaf", (0.15, 0.26, 0.10), 0.48, leaf=True),
        "WillowSpray": surface(directory, "WillowSpray", "Leaf", (0.15, 0.26, 0.10), 0.35, cutout=True, leaf=True),
        "WillowTwig": base_material("WillowTwig", (0.101, 0.089, 0.043), 0.59),
        "WillowMoss": base_material("WillowMoss", (0.063, 0.103, 0.019), 0.76),
        "WillowMossTip": base_material("WillowMossTip", (0.131, 0.172, 0.038), 0.72),
        "WillowLichen": base_material("WillowLichen", (0.161, 0.164, 0.127), 0.78),
        "WillowBiofilm": base_material("WillowBiofilm", (0.033, 0.049, 0.019), 0.52),
        "WillowCatkinBract": base_material("WillowCatkinBract", (0.292, 0.313, 0.084), 0.81),
        "WillowCatkinAnther": base_material("WillowCatkinAnther", (0.67, 0.47, 0.046), 0.64),
        "WillowBud": base_material("WillowBud", (0.18, 0.116, 0.055), 0.57),
    }
