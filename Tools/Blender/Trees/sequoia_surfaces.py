"""Original periodic PBR surfaces. No reference photograph is sampled or embedded."""

import math
from pathlib import Path

import bpy
import numpy as np

from oak_materials import material_pbr, png, texture_node
from oak_review import base_material


def field(u, v, columns, rows, rng):
    values = rng.random((rows, columns), dtype=np.float32)
    x = u * columns
    y = v * rows
    ix = np.floor(x).astype(np.int32)
    iy = np.floor(y).astype(np.int32)
    sx = x - ix
    sy = y - iy
    sx = (0.5 - 0.5 * np.cos(np.pi * sx)).astype(np.float32)
    sy = (0.5 - 0.5 * np.cos(np.pi * sy)).astype(np.float32)
    a = values[iy % rows, ix % columns] * (1 - sx) + values[iy % rows, (ix + 1) % columns] * sx
    b = values[(iy + 1) % rows, ix % columns] * (1 - sx) + values[(iy + 1) % rows, (ix + 1) % columns] * sx
    return a * (1 - sy) + b * sy


def canvas(size):
    step = (np.arange(size, dtype=np.float32) + 0.5) / size
    return np.meshgrid(step, step)


def tint(weights, dark, pale):
    dark = np.asarray(dark, dtype=np.float32) / 255
    return dark + weights[:, :, None] * (np.asarray(pale, dtype=np.float32) / 255 - dark)


def normal(height_m, width_m, length_m):
    ny, nx = height_m.shape
    dx = (np.roll(height_m, -1, axis=1) - np.roll(height_m, 1, axis=1)) * (nx / (2 * width_m))
    dy = (np.roll(height_m, -1, axis=0) - np.roll(height_m, 1, axis=0)) * (ny / (2 * length_m))
    xyz = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    return xyz / np.linalg.norm(xyz, axis=-1, keepdims=True) * 0.5 + 0.5


def hdrp_mask(ao, roughness, detail=None):
    return np.stack((np.zeros_like(ao), ao, np.ones_like(ao) if detail is None else detail, 1 - roughness), axis=-1)


def write_set(output, label, rgb, nrm, ao, roughness, **extra):
    maps = {"BaseColor": rgb, "Normal": nrm, "Mask": hdrp_mask(ao, roughness), **extra}
    for name, pixels in maps.items():
        png(output / f"T_Sequoia_{label}_{name}.png", pixels)


def periodic_mean(values, radius):
    result = values
    for axis in (0, 1):
        rows = np.moveaxis(result, axis, 0)
        padded = np.concatenate((rows[-radius:], rows, rows[:radius]), axis=0)
        prefixes = np.concatenate((np.zeros_like(padded[:1]), np.cumsum(padded, axis=0, dtype=np.float64)), axis=0)
        width = 2 * radius + 1
        result = np.moveaxis(((prefixes[width:] - prefixes[:-width]) / width).astype(np.float32), 0, axis)
    return result


def photographed_fibres(path, size):
    """Use bark-only chroma and local roughness. The photo's direct light never enters albedo."""
    image = bpy.data.images.load(str(path), check_existing=False)
    try:
        image.colorspace_settings.name = "Non-Color"
        width, height = image.size
        pixels = np.empty(width * height * 4, dtype=np.float32)
        image.pixels.foreach_get(pixels)
    finally:
        bpy.data.images.remove(image)
    pixels = pixels.reshape(height, width, 4)
    border = size // 10
    # Image buffer is bottom-up. The right-hand sunlit bark area excludes sky and trunk silhouette.
    x = np.linspace(width * 0.332, width * 0.739, size + border, dtype=np.float32)
    y = np.linspace(height * 0.117, height * 0.94, size + border, dtype=np.float32)
    xx, yy = np.meshgrid(x, y)
    i, j = xx.astype(np.int32), yy.astype(np.int32)
    a, b = (xx - i)[:, :, None], (yy - j)[:, :, None]
    tile = ((pixels[j, i, :3] * (1 - a) + pixels[j, i + 1, :3] * a) * (1 - b) +
            (pixels[j + 1, i, :3] * (1 - a) + pixels[j + 1, i + 1, :3] * a) * b).astype(np.float32)
    del pixels
    feather = (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, border, dtype=np.float32)))[:, None, None]
    vertical = tile[border:, :].copy()
    vertical[-border:, :] = vertical[-border:, :] * (1 - feather) + tile[:border, :] * feather
    feather = np.moveaxis(feather, 0, 1)
    tile = vertical[:, border:].copy()
    tile[:, -border:] = tile[:, -border:] * (1 - feather) + vertical[:, :border] * feather
    value = np.log(np.maximum(0.055, tile @ np.asarray((0.2126, 0.7152, 0.0722), dtype=np.float32)))
    variance = np.clip((value - periodic_mean(value, 23)) * 1.6, -1, 1)
    chroma = (tile[:, :, 0] - tile[:, :, 2]) / np.maximum(0.20, tile.sum(axis=-1))
    chroma = np.clip((chroma - periodic_mean(chroma, 40)) * 1.8, -0.29, 0.23)
    return variance, chroma


def bark(output, source, tile, seed, size, reference):
    rng = np.random.default_rng(seed)
    u, v = canvas(size)
    drift = u + (field(u, v, 9, 9, rng) - 0.5) * 0.052 + np.sin(math.tau * (v + u * 4)) * 0.004
    long_fibre = field(drift, v, 34, 5, rng)
    wide = field(drift, v, 8, 3, rng)
    flake = field(drift, v, 48, 17, rng)
    grain = field(drift, v, 233, 37, rng)
    fibres = field(drift, v, 487, 20, rng)
    pores = field(drift, v, 427, 507, rng)
    allocation = np.clip((field(drift, v, 33, 4, rng) - 0.27) * 2.55, 0.15, 1)
    thin_open = np.clip((long_fibre * 0.92 + wide * 0.08 - 0.64) * 4.7, 0, 1) * allocation
    serrations = np.clip((field(drift, v, 88, 11, rng) - 0.72) * 4.4, 0, 1)
    rung = field(drift * 1.0, v + (wide - 0.5) * 0.016, 19, 43, rng)
    separation = np.clip((rung - 0.76) * 4.0, 0, 1) * np.clip((0.50 - grain) * 3.8, 0, 1)
    pigment = np.clip(0.44 + 0.38 * wide + 0.22 * flake + 0.23 * (grain - 0.5)
                      + 0.14 * (fibres - 0.5) - 0.39 * thin_open - 0.21 * serrations - 0.30 * separation, 0, 1)
    relief_signal, chroma = photographed_fibres(reference, size)
    rgb = tint(pigment, (53, 28, 19), (167, 103, 70))
    rgb += chroma[:, :, None] * np.asarray((0.19, 0.052, -0.082), dtype=np.float32)
    bleaching = np.clip((field(u, v, 15, 22, rng) * 0.65 + wide * 0.35 - 0.57) * 2.0, 0, 0.43)
    rgb = rgb * (1 - bleaching[:, :, None]) + tint(flake, (105, 82, 66), (150, 113, 90)) * bleaching[:, :, None]
    height = (0.0025 * wide + 0.0041 * flake + 0.00125 * grain + 0.00062 * fibres + 0.00027 * pores
              - 0.0082 * thin_open - 0.0024 * serrations - 0.0018 * separation + 0.00275 * relief_signal).astype(np.float32)
    ao = np.clip(0.99 - 0.35 * thin_open - 0.18 * serrations - 0.16 * separation, 0.47, 1)
    rough = np.clip(0.83 + 0.11 * wide + 0.05 * pores - 0.06 * grain, 0.71, 0.97)
    hydrated = np.clip(0.15 + 0.66 * thin_open + 0.30 * separation + 0.13 * (1 - wide), 0.1, 0.9)
    coat = np.stack((hydrated, ao, np.zeros_like(ao)), axis=-1)
    write_set(output, "Bark", rgb, normal(height, *tile), ao, rough, Coat=coat)
    png(source / "T_Sequoia_Bark_Height.png", np.clip((height + 0.008) / 0.018, 0, 1)[:, :, None])

    u, v = canvas(1024)
    x = u + 0.014 * np.sin(math.tau * (v * 4 + u))
    splinter = field(x, v, 127, 13, rng)
    micropores = field(x, v, 238, 182, rng)
    detail = normal((splinter - 0.5) * 0.00039 + (micropores - 0.5) * 0.00017, 0.27, 0.60)
    png(output / "T_Sequoia_Bark_Detail.png", np.stack((
        0.50 + (splinter - 0.5) * 0.16, detail[:, :, 1],
        0.47 + 0.07 * micropores, detail[:, :, 0]), axis=-1))


def exposed_wood(output, seed):
    rng = np.random.default_rng(seed + 5)
    u, v = canvas(1024)
    a, b = (u - 0.50) * 2, (v - 0.498) * 2
    radius = np.sqrt(a * a + b * b)
    azimuth = np.arctan2(b, a)
    jitter = field(u, v, 23, 21, rng)
    wide = field(u, v, 9, 12, rng)
    fine = field(u, v, 124, 133, rng)
    drift = radius + jitter * 0.011 + np.sin(azimuth * 4) * 0.009 + np.sin(azimuth * 7 + radius * 8) * 0.014
    rings = (0.5 + 0.5 * np.sin(drift * 194 * math.pi)) ** 7
    checks = np.clip((np.cos(azimuth * 11 - 0.48 + radius * 2.1) - 0.965) * 22, 0, 1)
    checks *= np.clip((radius - 0.33 + 0.33 * wide) * 1.24, 0, 0.87)
    heart = tint(np.clip(0.37 + 0.59 * wide + 0.31 * fine - 0.49 * rings - 0.57 * checks, 0, 1),
                 (71, 38, 26), (162, 103, 63))
    sap = tint(np.clip(0.31 + 0.64 * wide - 0.36 * rings - 0.50 * checks, 0, 1), (93, 65, 44), (205, 172, 121))
    exterior = np.clip((radius - 0.79 - (wide - 0.5) * 0.08) * 7.4, 0, 1)
    rgb = heart * (1 - exterior[:, :, None]) + sap * exterior[:, :, None]
    height = 0.00055 * fine + 0.0013 * jitter - 0.00043 * rings - 0.0018 * checks
    write_set(output, "Wood", rgb, normal(height, 0.73, 0.73), 1 - 0.31 * checks, 0.85 + 0.105 * jitter)


def materials(output, lab):
    def pbr(label, alpha=False, scale=0.8):
        material = material_pbr("Sequoia_" + label, "Sequoia_" + label, output, normal_scale=scale)
        if label not in ("Spray", "Awl"):
            return material
        nodes, links = material.node_tree.nodes, material.node_tree.links
        bsdf, surface = nodes.get("Principled BSDF"), nodes.get("Material Output").inputs["Surface"]
        color = bsdf.inputs["Base Color"].links[0].from_socket
        bsdf.inputs["Specular IOR Level"].default_value = 0.26
        thickness = texture_node(material, output / f"T_Sequoia_{label}_Thickness.png", True, (-640, -650))
        split = nodes.new("ShaderNodeSeparateColor")
        response = nodes.new("ShaderNodeMath")
        response.operation = "MULTIPLY_ADD"
        response.inputs[1].default_value = -0.12
        response.inputs[2].default_value = 0.19
        transmit = nodes.new("ShaderNodeBsdfTranslucent")
        mix = nodes.new("ShaderNodeMixShader")
        links.new(thickness.outputs["Color"], split.inputs[0])
        links.new(split.outputs["Red"], response.inputs[0])
        links.new(color, transmit.inputs["Color"])
        links.new(response.outputs[0], mix.inputs[0])
        links.new(bsdf.outputs[0], mix.inputs[1])
        links.new(transmit.outputs[0], mix.inputs[2])
        if alpha:
            cut = nodes.new("ShaderNodeMath")
            cut.operation = "GREATER_THAN"
            cut.inputs[1].default_value = 0.36
            transparent = nodes.new("ShaderNodeBsdfTransparent")
            blend = nodes.new("ShaderNodeMixShader")
            links.new(color.node.outputs["Alpha"], cut.inputs[0])
            links.new(cut.outputs[0], blend.inputs[0])
            links.new(transparent.outputs[0], blend.inputs[1])
            links.new(mix.outputs[0], blend.inputs[2])
            links.new(blend.outputs[0], surface)
        else:
            links.new(mix.outputs[0], surface)
        return material

    ground = material_pbr("Sequoia_Review_Soil", "Lab_Ground", lab, normal_scale=0.72)
    return {"Bark": pbr("Bark"), "Wood": pbr("Wood"), "Spray": pbr("Spray", True, 0.50),
            "Awl": pbr("Awl", scale=0.64), "Cone": pbr("Cone", scale=0.66),
            "Moss": base_material("Sequoia_Moss", (0.083, 0.109, 0.035)),
            "Lichen": base_material("Sequoia_Lichen", (0.148, 0.163, 0.114)),
            "Ground": ground, "Unit": base_material("Sequoia_Unit", (0.23, 0.28, 0.31))}


def build_maps(output, source, profile, reference):
    output.mkdir(parents=True, exist_ok=True)
    source.mkdir(parents=True, exist_ok=True)
    bark(output, source, profile["bark_tile_m"], profile["seed"], 2048, reference)
    exposed_wood(output, profile["seed"])


def organ_maps(output, seed):
    rng = np.random.default_rng(seed + 815)
    u, v = canvas(512)
    fine = field(u, v, 82, 32, rng)
    coarse = field(u, v, 13, 14, rng)
    longitudinal = field(u, v, 94, 8, rng)
    band = np.exp(-((u - 0.44) / 0.085) ** 2) * 0.48 + np.exp(-((u - 0.58) / 0.073) ** 2) * 0.41
    shade = np.clip(0.58 + 0.45 * coarse - 0.12 * longitudinal + 0.12 * fine, 0, 1)
    greens = (
        ((38, 59, 28), (110, 129, 67)),
        ((53, 74, 27), (136, 152, 68)),
        ((29, 49, 30), (81, 107, 60)),
        ((48, 57, 30), (102, 120, 72)),
    )
    rgb = np.empty(coarse.shape + (3,), dtype=np.float32)
    for index, (dark, pale) in enumerate(greens):
        mask = (v >= index * 0.25) & (v < (index + 1) * 0.25)
        rgb[mask] = tint(shade, dark, pale)[mask]
    streak = band * (0.54 + 0.43 * longitudinal)
    rgb = rgb * (1 - 0.16 * streak[:, :, None]) + tint(shade, (118, 130, 92), (157, 167, 104)) * (0.16 * streak[:, :, None])
    thickness = np.clip(0.49 + 0.33 * band + 0.13 * longitudinal + 0.08 * coarse, 0, 1)
    height = 0.000015 * fine + 0.000027 * longitudinal + 0.000034 * band
    write_set(output, "Awl", rgb, normal(height, 0.013, 0.023), 0.92 + 0.08 * fine, 0.59 + 0.14 * coarse,
              Thickness=np.stack((thickness, 0.38 + 0.52 * band, 0.42 + 0.38 * coarse), axis=-1))

    umber = (
        ((42, 26, 19), (134, 87, 56)),
        ((43, 56, 21), (127, 142, 61)),
        ((55, 34, 18), (181, 136, 73)),
        ((25, 17, 10), (104, 70, 41)),
    )
    ring = (0.5 + 0.5 * np.sin(math.tau * (u * 13 + fine * 0.11 + v * 0.29))) ** 7
    dark_streak = np.clip((longitudinal - 0.71) * 3.4, 0, 0.85)
    for index, (dark, pale) in enumerate(umber):
        mask = (v >= index * 0.25) & (v < (index + 1) * 0.25)
        rgb[mask] = tint(np.clip(0.21 + 0.76 * coarse + 0.26 * fine - 0.21 * ring - 0.29 * dark_streak, 0, 1), dark, pale)[mask]
    height = 0.00013 * fine + 0.00017 * longitudinal - 0.00014 * dark_streak
    write_set(output, "Cone", rgb, normal(height, 0.045, 0.07), 0.98 - 0.27 * dark_streak, 0.68 + 0.23 * coarse)


def shared_lab_textures():
    return Path(__file__).resolve().parents[3] / "Assets" / "_Project" / "Environment" / "Trees" / "Textures"
