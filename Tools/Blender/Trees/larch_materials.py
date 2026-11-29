"""Original PBR maps for bark, perennial organs and both representations of needles."""

import math

import bpy
import numpy as np

from larch_foliage import ATLAS_HEIGHT, ATLAS_WIDTH, CARD_END, CARD_HALF_WIDTH, CARD_START, PAD, SHOOT_LENGTH, TILE
from larch_growth import BARK_TILE
from oak_materials import image_pixels, png, raw_image, texture_node
from oak_review import base_material


def smooth(lo, hi, value):
    t = np.clip((value - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def lattice(u, v, sx, sy, rng):
    field = rng.random((sy, sx), dtype=np.float32)
    x, y = u * sx, v * sy
    i, j = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    a, b = smooth(0, 1, x - i), smooth(0, 1, y - j)
    return ((1 - b) * ((1 - a) * field[j % sy, i % sx] + a * field[j % sy, (i + 1) % sx])
            + b * ((1 - a) * field[(j + 1) % sy, i % sx] + a * field[(j + 1) % sy, (i + 1) % sx]))


def normals(height, metres, depth):
    sy, sx = height.shape
    dx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * depth * sx / (2 * metres[0])
    dy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * depth * sy / (2 * metres[1])
    result = np.stack((-dx, -dy, np.ones_like(dx)), axis=2)
    return result / np.linalg.norm(result, axis=2, keepdims=True) * 0.5 + 0.5


def mask_map(ao, gloss):
    return np.stack((np.zeros_like(ao), ao, np.ones_like(ao), gloss), axis=-1)


def seamless_photo(path, size):
    image = raw_image(path, True)
    source = image_pixels(image)[78:2020, 431:2408, :3].copy()
    bpy.data.images.remove(image)
    overlap = 212
    for axis in (0, 1):
        strip = np.moveaxis(source, axis, 0)
        result = strip[:-overlap].copy()
        blend = smooth(0, overlap - 1, np.arange(overlap, dtype=np.float32))[:, None, None]
        result[:overlap] = strip[:overlap] * blend + strip[-overlap:] * (1 - blend)
        source = np.moveaxis(result, 0, axis)
    for axis in (0, 1):
        strip = np.moveaxis(source, axis, 0)
        position = np.arange(size, dtype=np.float32) * len(strip) / size
        i = position.astype(np.int32)
        mix = (position - i)[:, None, None]
        source = np.moveaxis(strip[i] * (1 - mix) + strip[(i + 1) % len(strip)] * mix, 0, axis)
    return source.astype(np.float32)


def gaussian(field, sigma):
    fy = np.fft.fftfreq(field.shape[0])[:, None]
    fx = np.fft.rfftfreq(field.shape[1])[None, :]
    kernel = np.exp(-(math.tau * sigma) ** 2 * (fx**2 + fy**2) * 0.5)
    return np.fft.irfft2(np.fft.rfft2(field) * kernel, s=field.shape, axes=(0, 1)).astype(np.float32)


def bark_maps(directory, art_source, photograph):
    size = 2048
    v, u = np.mgrid[:size, :size].astype(np.float32) / size
    rng = np.random.default_rng(2900412)
    photo = seamless_photo(photograph, size)
    luma = np.sum(photo * np.asarray((0.213, 0.715, 0.072), np.float32), axis=2)
    broad = gaussian(luma, 118)
    medium = gaussian(luma, 28)
    fine = gaussian(luma, 2.2)
    warm = photo[:, :, 0] - photo[:, :, 2]
    fiber = lattice(u, v, 304, 87, rng) - 0.5
    fissure = smooth(0.01, 0.155, (medium - fine) * 1.08 + 0.39 * warm)
    # Remove the photographed falloff. Lift and compress the shadow contribution before
    # deriving albedo from the remaining chroma and reflectance contrast.
    grey = 0.40 + 0.78 * (luma - broad) + 0.037 * fissure + 0.016 * fiber
    chroma = photo - luma[..., None]
    base = grey[..., None] + chroma * 0.79 + np.asarray((0.010, 0.000, -0.012), np.float32)
    macro = np.clip(0.62 - gaussian(fissure, 4.4) * 0.54 + (medium - broad) * 0.44, 0, 1)
    detail = 0.27 * (fine - medium) + 0.11 * (luma - fine) + 0.025 * fiber
    stem = directory / "T_Larch_Bark"
    png(stem.with_name(stem.name + "_BaseColor.png"), base)
    png(stem.with_name(stem.name + "_Normal.png"), normals(macro * 0.65 + detail, BARK_TILE, 0.011))
    png(stem.with_name(stem.name + "_Mask.png"), mask_map(0.98 - 0.41 * fissure, 0.27 - 0.11 * fissure + 0.06 * fiber))
    png(art_source / "T_Larch_Bark_Height.png", np.clip(macro + detail, 0, 1)[..., None])
    return macro


def organ_maps(directory):
    size = 1024
    v, u = np.mgrid[:size, :size].astype(np.float32) / size
    rng = np.random.default_rng(719325)
    fiber = lattice(u, v, 79, 11, rng)
    second = lattice(u + 0.011 * fiber, v, 180, 24, rng)
    flecks = lattice(u, v, 183, 169, rng)
    wave = lattice(u, v, 8, 19, rng)
    height = 0.49 * fiber + 0.25 * second + 0.19 * wave + 0.07 * flecks
    for label, pigment, spread, gloss in (
        ("Shoot", (0.42, 0.32, 0.23), 0.19, 0.29),
        ("Cone", (0.42, 0.302, 0.213), 0.24, 0.25),
        ("SpringCone", (0.53, 0.229, 0.29), 0.20, 0.34),
        ("Habitat", (0.291, 0.33, 0.205), 0.27, 0.18),
    ):
        tin = np.asarray(pigment, np.float32)
        grain = (height - 0.50) * spread
        base = tin + grain[..., None] + (0.023 * (flecks - 0.5))[..., None]
        stem = directory / f"T_Larch_{label}"
        png(stem.with_name(stem.name + "_BaseColor.png"), base)
        png(stem.with_name(stem.name + "_Normal.png"), normals(height, (0.09, 0.12), 0.0009))
        png(stem.with_name(stem.name + "_Mask.png"), mask_map(0.79 + 0.21 * height, gloss + 0.13 * wave))


def foliage_maps(directory, templates):
    shape = (ATLAS_HEIGHT, ATLAS_WIDTH)
    base = np.zeros((*shape, 4), dtype=np.float32)
    thickness = np.full((*shape, 3), (0.30, 0.50, 0.75), dtype=np.float32)
    gloss = np.full(shape, 0.28, dtype=np.float32)
    tone = np.asarray((0.412, 0.546, 0.255), dtype=np.float32)
    for variant, (_, leaves) in enumerate(templates):
        rng = np.random.default_rng(719 + variant)
        x0 = TILE[0] * variant
        x1 = x0 + TILE[0]
        surface = base[:TILE[1], x0:x1, :]
        u = np.linspace(0, 1, TILE[0], dtype=np.float32)[None, :]
        v = np.arange(TILE[1], dtype=np.float32)[:, None]
        fine = rng.normal(0, 0.003, (TILE[1], TILE[0])).astype(np.float32)
        lower = np.exp(-((v - 72) / 4.0) ** 2) + np.exp(-((v - 99) / 4.0) ** 2)
        stalk = 0.064 * np.exp(-((u - 0.034) / 0.045) ** 2)
        color = tone + (variant - 1.5) * 0.019
        surface[:, :, :3] = color + (stalk - 0.039 * u + fine)[..., None] + lower[..., None] * (0.048, 0.057, 0.033)
        surface[:, :, 3] = 1
        thickness[:TILE[1], x0:x1, 0] = 0.18 + 0.23 * np.sin(math.pi * u)

        for side, angle in enumerate((0.18, 1.31)):
            y0 = (side + 1) * TILE[1]
            patch = base[y0:y0 + TILE[1], x0:x1, :]
            patch[:, :, :3] = color
            needle_tones = rng.uniform(-0.080, 0.070, len(leaves))
            for needle, lightness in zip(leaves, needle_tones):
                start = needle.offset.copy()
                start.x += SHOOT_LENGTH * needle.fraction
                points = needle.lines(start)
                projected = [(PAD + (p.x - CARD_START) * (TILE[0] - 2 * PAD) / (CARD_END - CARD_START),
                              PAD + (0.5 + (p.y * math.cos(angle) + p.z * math.sin(angle)) / (2 * CARD_HALF_WIDTH))
                              * (TILE[1] - 2 * PAD)) for p in points]
                tint = np.clip(color + lightness + (0.023 if needle.rosette else -0.016), 0, 1)
                # Encode the aggregate coverage of a thin needle on the reduced mesh.
                radius = 1.30 + needle.width * 2570
                for i in range(3):
                    paint_segment(patch, projected[i], projected[i + 1],
                                  radius * (1.0, 0.88, 0.60)[i], tint)
    normal = np.empty((*shape, 3), dtype=np.float32)
    normal[:] = (0.5, 0.5, 1.0)
    png(directory / "T_Larch_Needles_BaseColor.png", base)
    png(directory / "T_Larch_Needles_Normal.png", normal)
    png(directory / "T_Larch_Needles_Mask.png", mask_map(np.full(shape, 0.91), gloss))
    png(directory / "T_Larch_Needles_Thickness.png", thickness)


def paint_segment(patch, a, b, radius, tint):
    h, w = patch.shape[:2]
    x0 = max(0, math.floor(min(a[0], b[0]) - radius - 1))
    x1 = min(w, math.ceil(max(a[0], b[0]) + radius + 1))
    y0 = max(0, math.floor(min(a[1], b[1]) - radius - 1))
    y1 = min(h, math.ceil(max(a[1], b[1]) + radius + 1))
    y, x = np.ogrid[y0:y1, x0:x1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((x - a[0]) * dx + (y - a[1]) * dy) / max(1e-8, dx * dx + dy * dy), 0, 1)
    distance = np.sqrt((x - a[0] - dx * t) ** 2 + (y - a[1] - dy * t) ** 2)
    coverage = np.clip(radius + 0.47 - distance, 0, 1)
    pixels = patch[y0:y1, x0:x1]
    take = coverage > pixels[:, :, 3]
    pixels[:, :, :3][take] = tint
    pixels[:, :, 3][take] = coverage[take]


def make_material(directory, name, leafy=False):
    stem = f"T_Larch_{name}"
    material = base_material(name, (0.29, 0.42, 0.18) if leafy else (0.19, 0.143, 0.108))
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    shader = nodes.get("Principled BSDF")
    texture = texture_node(material, directory / f"{stem}_BaseColor.png", False, (-660, 420))
    normal = texture_node(material, directory / f"{stem}_Normal.png", True, (-660, -250))
    mask = texture_node(material, directory / f"{stem}_Mask.png", True, (-660, -530))
    invert = nodes.new("ShaderNodeMath")
    invert.operation = "SUBTRACT"
    invert.inputs[0].default_value = 1
    links.new(mask.outputs["Alpha"], invert.inputs[1])
    links.new(invert.outputs[0], shader.inputs["Roughness"])
    normal_node = nodes.new("ShaderNodeNormalMap")
    normal_node.inputs["Strength"].default_value = 0.72 if name == "Bark" else 0.45
    links.new(normal.outputs["Color"], normal_node.inputs["Color"])
    links.new(normal_node.outputs[0], shader.inputs["Normal"])
    links.new(texture.outputs["Color"], shader.inputs["Base Color"])
    if leafy:
        shader.inputs["Specular IOR Level"].default_value = 0.26
        output = nodes.get("Material Output")
        translucent = nodes.new("ShaderNodeBsdfTranslucent")
        links.new(texture.outputs["Color"], translucent.inputs["Color"])
        scattering = nodes.new("ShaderNodeMixShader")
        scattering.inputs[0].default_value = 0.19
        links.new(shader.outputs[0], scattering.inputs[1])
        links.new(translucent.outputs[0], scattering.inputs[2])
        cut = nodes.new("ShaderNodeMath")
        cut.operation = "GREATER_THAN"
        cut.inputs[1].default_value = 0.32
        links.new(texture.outputs["Alpha"], cut.inputs[0])
        mix = nodes.new("ShaderNodeMixShader")
        links.new(cut.outputs[0], mix.inputs[0])
        links.new(nodes.new("ShaderNodeBsdfTransparent").outputs[0], mix.inputs[1])
        links.new(scattering.outputs[0], mix.inputs[2])
        links.new(mix.outputs[0], output.inputs["Surface"])
    return material


def materials(directory, art_source, templates, photograph):
    directory.mkdir()
    art_source.mkdir()
    relief = bark_maps(directory, art_source, photograph)
    organ_maps(directory)
    foliage_maps(directory, templates)
    names = ("Bark", "Shoot", "Cone", "SpringCone", "Habitat", "Needles")
    return {name: make_material(directory, name, name == "Needles") for name in names}, relief
