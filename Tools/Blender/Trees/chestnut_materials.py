"""Original Castanea bark and leaf maps in the runtime HDRP channel layout."""

import math

import numpy as np

from oak_materials import image_pixels, material_pbr, normal_from_height, png, raw_image, texture_node
from oak_review import base_material


TEETH = (14, 16, 17, 15)


def lattice(rng, u, v, nx, ny):
    values = rng.random((ny, nx), dtype=np.float32)
    sx, sy = (u % 1) * nx, (v % 1) * ny
    ix, iy = sx.astype(np.int32), sy.astype(np.int32)
    fx, fy = sx - ix, sy - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    return ((1 - fy) * ((1 - fx) * values[iy, ix] + fx * values[iy, (ix + 1) % nx])
            + fy * ((1 - fx) * values[(iy + 1) % ny, ix] + fx * values[(iy + 1) % ny, (ix + 1) % nx])).astype(np.float32)


def grid(size):
    v, u = np.ogrid[:size, :size]
    return (u.astype(np.float32) + 0.5) / size, (v.astype(np.float32) + 0.5) / size


def mask(ao, smoothness):
    return np.stack((np.zeros_like(ao), ao, np.ones_like(ao), smoothness), axis=-1)


def bark_maps(textures, source, seed, grain_source):
    print("Rasterizing original fissured bark and juvenile periderm", flush=True)
    u, v = grid(2048)
    rng = np.random.default_rng(seed + 145)
    stream = u + 0.078 * (lattice(rng, u, v, 7, 4) - 0.5) + 0.014 * np.sin(math.tau * v)
    folded = stream + 0.023 * (lattice(rng, u, v, 38, 12) - 0.5)
    coarse = lattice(rng, stream, v, 15, 9)
    chips = lattice(rng, folded, v, 93, 82)
    fiber = lattice(rng, folded, v, 288, 75)
    pores = lattice(rng, u, v, 630, 665)
    ridge = ((folded * 19 + 0.53 * coarse) % 1) - 0.5
    fissures = np.exp(-(ridge / (0.033 + coarse * 0.104))**2)
    fine_split = np.exp(-((((folded * 59 + 0.22 * chips) % 1) - 0.5) / 0.052)**2)
    cracks = np.exp(-((((v * 33 + coarse * 0.91 + 0.7 * stream) % 1) - 0.5) / 0.074)**2)
    cracks *= np.clip((chips - 0.27) * 2.0, 0, 1) * (1 - fissures * 0.55)
    photo = image_pixels(raw_image(grain_source, True))[..., 0]
    row = np.floor(((v * 2 + 0.17) % 1) * photo.shape[0]).astype(np.int32)
    col = np.floor(((u * 3 + 0.28 * v + 0.14) % 1) * photo.shape[1]).astype(np.int32)
    scanned = photo[row, col]
    smoothed = sum(np.roll(scanned, offset, axis) for axis in (0, 1) for offset in (-7, 7)) * 0.25
    detail = np.clip((scanned - smoothed) * 2.25, -0.42, 0.42)
    lift = 0.49 + coarse * 0.24 + chips * 0.12 + fiber * 0.065 + pores * 0.020 + detail * 0.29
    lift -= 0.46 * fissures + 0.15 * fine_split + 0.13 * cracks
    tone = 0.245 + coarse * 0.187 + chips * 0.095 + fiber * 0.081 + pores * 0.029
    tone += 0.14 * detail - 0.16 * fissures - 0.068 * fine_split - 0.065 * cracks
    weather = lattice(rng, u, v, 13, 13)
    base = np.stack((tone * (0.91 + weather * 0.13), tone * (0.79 + weather * 0.17), tone * (0.63 + weather * 0.22)), axis=-1)
    ao = np.clip(0.99 - fissures * 0.37 - cracks * 0.17 - fine_split * 0.09, 0, 1)
    png(textures / "T_Chestnut_Bark_BaseColor.png", base)
    png(textures / "T_Chestnut_Bark_Mask.png", mask(ao, np.clip(0.20 + chips * 0.16 - fissures * 0.11, 0, 1)))
    png(textures / "T_Chestnut_Bark_Normal.png", normal_from_height(lift, 12.4))
    png(source / "T_Chestnut_Bark_Height.png", lift[..., None])
    png(source / "T_Chestnut_Bark_Weather.png", np.stack((1 - ao, weather, np.clip(0.52 * coarse + 0.48 * chips, 0, 1)), axis=-1))

    u, v = grid(512)
    pigment = lattice(rng, u, v, 39, 13)
    split = lattice(rng, u, v, 92, 71)
    lenticels = np.clip((lattice(rng, u, v, 39, 122) - 0.83) * 6, 0, 1) * split
    tone = 0.35 + 0.11 * pigment + 0.055 * split - lenticels * 0.12
    png(textures / "T_Chestnut_Twig_BaseColor.png", np.stack((tone * 0.98, tone * 0.78, tone * 0.56), axis=-1))
    png(textures / "T_Chestnut_Twig_Mask.png", mask(1 - lenticels * 0.21, 0.24 + pigment * 0.24))
    png(textures / "T_Chestnut_Twig_Normal.png", normal_from_height(0.09 * split - lenticels * 0.18, 5.0))


def width(t, variant, side):
    bell = math.sin(math.pi * min(1, max(0, t)))**(0.68 + variant * 0.036)
    return bell * (1.04 - 0.21 * t) * (1 + side * 0.070 * math.sin(4.5 * t + variant * 1.28))


def edge(variant, side):
    count = TEETH[variant]
    yield (0.0, 0.0)
    yield (0.068, width(0.068, variant, side) * 0.94)
    for index in range(count):
        shift = 0.0041 * side * math.cos(index * 0.71 + variant)
        t = 0.071 + 0.841 * (index + 0.52) / count + shift
        magnitude = (0.081 + 0.043 * math.sin(index * 0.91 + variant)) * math.sin(math.pi * t)**0.45
        valley = t + 0.029 - 0.004 * (variant % 2)
        yield (t, width(t, variant, side) + magnitude)
        yield (valley, max(0.02, width(valley, variant, side) - magnitude * 0.53))
    yield (0.951, width(0.951, variant, side) * 0.82)
    yield (1.0, 0.0)


def leaf_uv(s, t, variant):
    return ((variant % 2 + 0.5 + s * 0.419) * 0.5, (variant // 2 + 0.071 + t * 0.858) * 0.5)


def leaf_maps(textures, source, seed):
    print("Painting and rasterizing matched leaf outlines, nerves and thickness", flush=True)
    size = 1024
    u, v = grid(size)
    s, t = (u - 0.5) / 0.419, (v - 0.071) / 0.858
    rng = np.random.default_rng(seed + 374)
    coarse = lattice(rng, u, v, 17, 22)
    grain = lattice(rng, u, v, 136, 110)
    micro = lattice(rng, u, v, 331, 455)
    maps = {"BaseColor": 4, "Autumn": 4, "Normal": 3, "Mask": 4, "Thickness": 3, "Height": 1}
    atlas = {name: np.zeros((size * 2, size * 2, n), dtype=np.uint8) for name, n in maps.items()}
    for variant in range(4):
        sides = {sign: np.array(list(edge(variant, sign)), dtype=np.float32) for sign in (-1, 1)}
        actual_width = np.where(s < 0, np.interp(t, *sides[-1].T), np.interp(t, *sides[1].T))
        position = np.clip(np.abs(s) / np.maximum(actual_width, 0.19), 0, 1.17)
        valid = (t >= 0) & (t <= 1)
        coverage = np.clip((actual_width - np.abs(s)) * 472 + 0.5, 0, 1) * valid
        midrib = np.exp(-((s - 0.021 * np.sin(t * math.tau)) / (0.010 + 0.012 * (1 - t)))**2) * valid
        veins = np.zeros((size, size), dtype=np.float32)
        for sign, landmarks in sides.items():
            side_mask = s * sign >= 0
            for tip, _ in landmarks[2:-2:2]:
                slope = 0.18 - 0.106 * tip
                begin = tip - slope
                delta = t - begin - slope * (0.73 * position + 0.27 * position**2)
                rib = np.exp(-(delta / (0.004 + 0.003 * (1 - position)))**2) * side_mask * (1 - 0.49 * position)
                np.maximum(veins, rib, out=veins)
        veinlets = (0.5 + 0.5 * np.sin(math.tau * (t * 83 + position * 1.9 + coarse * 0.66)))**12
        color_variation = 0.66 + 0.14 * coarse + 0.12 * grain + 0.06 * micro - 0.12 * position**3
        color_variation += 0.079 * veins + 0.16 * midrib
        pigments = ((0.43, 0.59, 0.22), (0.35, 0.49, 0.17), (0.39, 0.54, 0.20), (0.48, 0.58, 0.25))
        channels = [np.ones_like(position) * color_variation * k for k in pigments[variant]]
        channels[0] += 0.087 * midrib + 0.041 * veins
        channels[2] += 0.032 * midrib
        height = 0.36 + 0.35 * midrib + 0.15 * veins + 0.024 * grain + 0.013 * micro + 0.019 * veinlets
        dryness = (0.41 + 0.26 * coarse + 0.11 * grain + 0.12 * position**5)
        ochre = ((0.99, 0.76, 0.22), (0.91, 0.65, 0.19), (0.89, 0.58, 0.22), (0.95, 0.70, 0.29))
        data = {
            "BaseColor": np.stack((*channels, coverage), axis=-1),
            "Autumn": np.stack((*(dryness * k for k in ochre[variant]), coverage), axis=-1),
            "Normal": normal_from_height(height, 4.5),
            "Mask": mask(1 - veins * 0.065, 0.43 + coarse * 0.21 - micro * 0.09),
            "Thickness": np.stack((0.18 + 0.62 * midrib + 0.39 * veins + 0.08 * grain,
                                   0.31 + 0.46 * veinlets, 0.22 + 0.43 * position), axis=-1),
            "Height": height[..., None],
        }
        row, column = variant // 2 * size, variant % 2 * size
        for name, pixels in data.items():
            atlas[name][row:row + size, column:column + size] = np.rint(np.clip(pixels, 0, 1) * 255).astype(np.uint8)
    for name, pixels in atlas.items():
        png((source if name == "Height" else textures) / f"T_Chestnut_Leaf_{name}.png", pixels)


def leaves_material(directory):
    material = material_pbr("ChestnutLeaf", "Chestnut_Leaf", directory, normal_scale=0.73)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    base = next(node for node in nodes if node.type == "TEX_IMAGE" and "_BaseColor" in node.image.name)
    surface, output = nodes.get("Principled BSDF"), nodes.get("Material Output")
    surface.inputs["Specular IOR Level"].default_value = 0.32
    geometry = nodes.new("ShaderNodeNewGeometry")
    lighter = nodes.new("ShaderNodeMixRGB")
    lighter.blend_type = "MULTIPLY"
    lighter.inputs[2].default_value = (1.20, 1.29, 1.55, 1.0)
    links.new(geometry.outputs["Backfacing"], lighter.inputs[0])
    links.new(base.outputs["Color"], lighter.inputs[1])
    links.new(lighter.outputs[0], surface.inputs["Base Color"])

    thickness = texture_node(material, directory / "T_Chestnut_Leaf_Thickness.png", True, (-710, -780))
    red = nodes.new("ShaderNodeSeparateColor")
    links.new(thickness.outputs["Color"], red.inputs[0])
    transmission_factor = nodes.new("ShaderNodeMath")
    transmission_factor.operation = "MULTIPLY_ADD"
    transmission_factor.inputs[1].default_value = -0.30
    transmission_factor.inputs[2].default_value = 0.37
    links.new(red.outputs["Red"], transmission_factor.inputs[0])
    diffuse = nodes.new("ShaderNodeBsdfTranslucent")
    links.new(lighter.outputs[0], diffuse.inputs["Color"])
    scatter = nodes.new("ShaderNodeMixShader")
    links.new(transmission_factor.outputs[0], scatter.inputs[0])
    links.new(surface.outputs[0], scatter.inputs[1])
    links.new(diffuse.outputs[0], scatter.inputs[2])

    cut = nodes.new("ShaderNodeMath")
    cut.operation = "GREATER_THAN"
    cut.inputs[1].default_value = 0.38
    links.new(base.outputs["Alpha"], cut.inputs[0])
    clip = nodes.new("ShaderNodeMixShader")
    links.new(cut.outputs[0], clip.inputs[0])
    links.new(nodes.new("ShaderNodeBsdfTransparent").outputs[0], clip.inputs[1])
    links.new(scatter.outputs[0], clip.inputs[2])
    links.new(clip.outputs[0], output.inputs["Surface"])
    return material


# Dielectric base colors in scene-linear RGB, shared with the Unity import tool.
BOTANICAL = {
    "BurrGreen": ((0.169, 0.229, 0.063), 0.73),
    "BurrOchre": ((0.242, 0.159, 0.065), 0.75),
    "BurrSpine": ((0.306, 0.293, 0.088), 0.69),
    "BurrInner": ((0.467, 0.360, 0.227), 0.77),
    "NutShell": ((0.154, 0.038, 0.013), 0.33),
    "NutHilum": ((0.378, 0.241, 0.140), 0.76),
    "CatkinCream": ((0.615, 0.515, 0.236), 0.76),
    "CatkinTip": ((0.736, 0.676, 0.431), 0.73),
    "Stigma": ((0.532, 0.424, 0.171), 0.67),
    "MossShadow": ((0.072, 0.112, 0.019), 0.87),
    "MossTip": ((0.141, 0.208, 0.038), 0.83),
    "Lichen": ((0.226, 0.268, 0.202), 0.84),
}


def material_library(textures, ground_textures):
    return {
        "Bark": material_pbr("ChestnutBark", "Chestnut_Bark", textures, normal_scale=0.92),
        "Twig": material_pbr("ChestnutTwig", "Chestnut_Twig", textures, normal_scale=0.64),
        "Leaf": leaves_material(textures),
        "Ground": material_pbr("ChestnutReviewGround", "Lab_Ground", ground_textures, normal_scale=0.58),
        **{name: base_material("Chestnut" + name, color, roughness) for name, (color, roughness) in BOTANICAL.items()},
    }
