"""Original metric bark, leaf and organ maps in the Blender and HDRP conventions."""

import math

import numpy as np

from beech_materials import hdrp_mask, noise
from oak_materials import material_pbr, normal_from_height, png, texture_node


def atlas_uv(u, v, cell, columns=2, rows=2):
    return ((cell % columns + 0.065 + u * 0.87) / columns,
            (cell // columns + 0.065 + v * 0.87) / rows)


def leaf_uv(u, v, cell):
    return atlas_uv(u, v, cell)


def organ_uv(u, v, cell):
    return atlas_uv(u, v, cell, 4, 2)


def bark(textures, source, seed):
    rng = np.random.default_rng(seed)
    size = 2048
    broad = noise(size, 6, 5, rng) * 0.62 + noise(size, 13, 8, rng) * 0.38
    tint = noise(size, 9, 7, rng) * 0.53 + noise(size, 38, 19, rng) * 0.47
    patches = noise(size, 39, 34, rng) * 0.46 + noise(size, 101, 73, rng) * 0.54
    fibers = (noise(size, 67, 12, rng) * 0.52 + noise(size, 211, 28, rng) * 0.25
              + noise(size, 397, 58, rng) * 0.14 + noise(size, 601, 151, rng) * 0.09)
    pores = noise(size, 511, 428, rng)
    gouges = np.zeros((size, size), dtype=np.float32)
    # The slits vary independently in width, lean and direction and fade into the bark.
    for i in range(96):
        x, y = rng.integers(0, size, size=2)
        length, width = rng.uniform(23, 174), rng.uniform(1.8, 7.4)
        if i % 11 == 0:
            length *= 2.0
            width *= 1.34
        dy = np.arange(-math.ceil(length), math.ceil(length) + 1, dtype=np.float32)[:, None]
        half = math.ceil(width * 5 + length * 0.45)
        dx = np.arange(-half, half + 1, dtype=np.float32)[None, :]
        f = dy / length
        guide = rng.uniform(-1.0, 1.0, rng.integers(5, 11))
        rhythm = np.interp(f[:, 0], np.linspace(-1, 1, len(guide)), guide)[:, None]
        x_at = length * rng.uniform(-0.38, 0.38) * f + rhythm * width * rng.uniform(0.37, 1.84)
        envelope = np.maximum(0, 1 - np.abs(f)) ** 0.75
        envelope *= np.clip(0.84 + 0.28 * np.sin(f * rng.uniform(4.2, 13.0) + i), 0, 1)
        slit = envelope * np.exp(-((dx - x_at) / (width * (0.22 + 0.78 * envelope))) ** 2)
        area = np.ix_((np.arange(dy.shape[0]) + y - int(-dy[0, 0])) % size,
                      (np.arange(dx.shape[1]) + x - half) % size)
        gouges[area] = np.maximum(gouges[area], slit)

    thalli = np.clip((broad * 0.60 + tint * 0.22 + patches * 0.18 - 0.25) * 3.2, 0, 1)
    thalli *= np.clip((patches + pores * 0.17 + 0.09) * 2.5, 0, 1)
    warm = np.clip(tint * 0.8 + 0.48, 0, 1)
    base = np.empty((size, size, 3), dtype=np.float32)
    for i, (stone, earth) in enumerate(zip((0.476, 0.463, 0.452), (0.548, 0.445, 0.384))):
        base[:, :, i] = stone + (earth - stone) * warm
    base += (0.092 * broad + 0.036 * patches + 0.042 * fibers - 0.12 * gouges + 0.018 * pores)[:, :, None]
    base += thalli[:, :, None] * np.array((0.091, 0.095, 0.078), dtype=np.float32)
    height = 0.28 * broad + 0.185 * fibers + 0.041 * patches + 0.024 * pores - 0.36 * gouges + 0.14 * thalli
    ao = np.clip(0.95 - 0.26 * gouges - np.maximum(0, -fibers) * 0.08, 0, 1)
    gloss = np.clip(0.31 + 0.10 * broad + 0.09 * fibers - 0.13 * gouges - 0.09 * thalli, 0.12, 0.51)
    stem = "T_Baobab_Bark_"
    png(textures / (stem + "BaseColor.png"), base)
    png(textures / (stem + "Normal.png"), normal_from_height(height, 23.2))
    png(textures / (stem + "Mask.png"), hdrp_mask(ao, np.ones_like(ao), gloss))
    png(source / (stem + "Height.png"), (0.56 + height)[..., None])
    png(source / (stem + "Lichen.png"), thalli[..., None])
    png(source / (stem + "Wetness.png"), np.clip(0.40 + 0.28 * broad + 0.40 * gouges, 0, 1)[..., None])


def leaves(textures, seed):
    rng = np.random.default_rng(seed + 381)
    size = 1024
    x = np.linspace(-1.15, 1.15, size, dtype=np.float32)[None, :]
    y = np.linspace(-0.0747, 1.0747, size, dtype=np.float32)[:, None]
    y = np.clip(y, 0, 1)
    palettes = ((0.30, 0.41, 0.15), (0.285, 0.403, 0.169), (0.35, 0.465, 0.20), (0.241, 0.350, 0.137))
    images = {key: [] for key in ("BaseColor", "Normal", "Mask", "Thickness")}
    for cell, color in enumerate(palettes):
        rough = noise(size, 16, 22, rng)
        speck = noise(size, 171, 183, rng)
        tissue = noise(size, 56, 43, rng)
        mid = np.exp(-((x - 0.016 * np.sin(y * 7 + cell)) / (0.014 + 0.016 * (1 - y))) ** 2)
        side = np.abs(x)
        angle = (y - 0.23 * side + 0.066 * side**2 + 0.008 * rough) * (8.8 + cell * 0.36)
        secondary = np.exp(-(np.sin(math.pi * angle) / 0.102) ** 2) * (1 - side * 0.47)
        secondary *= np.clip(y * 6.1, 0, 1) * np.clip((1.03 - y) * 8, 0, 1)
        fine = np.exp(-(np.sin(math.pi * (angle * 2.37 + side * 6.4)) / 0.190) ** 2) * 0.15
        tint = 0.030 * rough + 0.015 * tissue + 0.006 * speck - 0.025 * side**2
        tint += mid * 0.105 + secondary * 0.024 + fine * 0.019
        rgb = np.asarray(color) + tint[..., None] * np.array((0.99, 1.08, 0.62))
        height = mid * 0.18 + secondary * 0.035 + fine * 0.02 + tissue * 0.026 + speck * 0.011
        images["BaseColor"].append(rgb)
        images["Normal"].append(normal_from_height(height, 12.0))
        images["Mask"].append(hdrp_mask(0.96 - tissue * 0.038, np.ones_like(rough),
                                       0.39 + tissue * 0.090 + rough * 0.021))
        images["Thickness"].append(np.clip(0.25 + 0.50 * mid + secondary * 0.23
                                          + 0.09 * tissue + 0.05 * rough, 0, 1)[..., None])
    for key, maps in images.items():
        png(textures / f"T_Baobab_Leaf_{key}.png", np.vstack([np.hstack(maps[:2]), np.hstack(maps[2:])]))


def organs(textures, seed):
    rng = np.random.default_rng(seed + 147)
    size = 384
    styles = [
        ((0.944, 0.921, 0.856), 0.31),  # Broad petals
        ((0.449, 0.482, 0.251), 0.28),  # Immature outer coat
        ((0.510, 0.416, 0.250), 0.20),  # Tawny velvet
        ((0.387, 0.408, 0.236), 0.25),  # Peduncle and calyx
        ((0.862, 0.805, 0.675), 0.24),  # Pale pulp
        ((0.245, 0.186, 0.144), 0.43),  # Seeds
        ((0.789, 0.610, 0.325), 0.31),  # Anthers
        ((0.483, 0.360, 0.232), 0.24),  # Thick woody pericarp
    ]
    images = {key: [] for key in ("BaseColor", "Normal", "Mask")}
    y, x = np.mgrid[:size, :size] / size
    for cell, (color, smoothness) in enumerate(styles):
        large = noise(size, 9, 7, rng)
        small = noise(size, 37, 26, rng)
        fleece = noise(size, 152, 194, rng) * 0.72 + noise(size, 199, 134, rng) * 0.28
        striae = np.cos(math.tau * (x * (9 if cell in (1, 2) else 17) - 0.16 * np.sin(y * 5) + large * 0.11))
        lift = 0.037 * large + 0.025 * small + (0.038 if cell in (1, 2) else 0.022) * fleece + 0.010 * striae
        pigment = lift * (0.42 if cell == 0 else 0.91) + 0.014 * striae
        if cell == 0:
            lift = 0.015 * large + 0.005 * small + 0.003 * fleece + 0.003 * striae
            pigment = 0.016 * large + 0.005 * striae - (1 - y)**7 * 0.046
        images["BaseColor"].append(np.asarray(color) + pigment[..., None])
        images["Normal"].append(normal_from_height(lift, 22))
        images["Mask"].append(hdrp_mask(0.94 + 0.05 * large, np.ones_like(large),
                                       smoothness + 0.05 * small))
    for key, maps in images.items():
        png(textures / f"T_Baobab_Organ_{key}.png", np.vstack([np.hstack(maps[:4]), np.hstack(maps[4:])]))


def foliage_bsdf(material, textures, is_leaf):
    nodes, links = material.node_tree.nodes, material.node_tree.links
    principled = nodes.get("Principled BSDF")
    output = nodes.get("Material Output")
    base = principled.inputs["Base Color"].links[0].from_socket
    diffuse = nodes.new("ShaderNodeBsdfTranslucent")
    links.new(base, diffuse.inputs["Color"])
    mix = nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = 0.18 if is_leaf else 0.075
    if is_leaf:
        geometry = nodes.new("ShaderNodeNewGeometry")
        tint = nodes.new("ShaderNodeMixRGB")
        tint.blend_type = "MULTIPLY"
        tint.inputs[2].default_value = (1.37, 1.47, 1.78, 1)
        links.new(geometry.outputs["Backfacing"], tint.inputs[0])
        links.new(base, tint.inputs[1])
        links.new(tint.outputs["Color"], principled.inputs["Base Color"])
        thickness = texture_node(material, textures / "T_Baobab_Leaf_Thickness.png", True, (-690, -690))
        scatter = nodes.new("ShaderNodeMath")
        scatter.operation = "MULTIPLY_ADD"
        scatter.inputs[1].default_value = -0.25
        scatter.inputs[2].default_value = 0.32
        links.new(thickness.outputs["Color"], scatter.inputs[0])
        links.new(scatter.outputs[0], mix.inputs[0])
    principled.inputs["Specular IOR Level"].default_value = 0.26
    links.new(principled.outputs[0], mix.inputs[1])
    links.new(diffuse.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], output.inputs["Surface"])


def create_materials(textures, source, seed):
    textures.mkdir(parents=True)
    source.mkdir(parents=True)
    bark(textures, source, seed)
    leaves(textures, seed)
    organs(textures, seed)
    materials = {
        "wood": material_pbr("Baobab_Bark", "Baobab_Bark", textures, 0.92),
        "leaf": material_pbr("Baobab_Leaf", "Baobab_Leaf", textures, 0.66),
        "organs": material_pbr("Baobab_Organs", "Baobab_Organ", textures, 0.76),
        "petals": material_pbr("Baobab_Petals", "Baobab_Organ", textures, 0.36),
    }
    foliage_bsdf(materials["leaf"], textures, True)
    foliage_bsdf(materials["petals"], textures, False)
    for key, srgb in {"wood": (0.53, 0.47, 0.42), "leaf": (0.30, 0.44, 0.18),
                      "organs": (0.49, 0.43, 0.30), "petals": (0.88, 0.83, 0.73)}.items():
        materials[key].diffuse_color = (*srgb, 1.0)
    return materials
