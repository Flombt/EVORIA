"""Author the birch's wood fields, leaf anatomy and exported PBR maps in UV space."""

import math

import bpy
import numpy as np

from oak_materials import png, raw_image, texture_node
from oak_review import base_material


WOOD_SLOTS = ("Birch_Stem", "Birch_Bough", "Birch_Twig", "Birch_Cork")
LEAF_VARIANTS = 5
LEAF_COLUMNS = 4
BASE_UV = 0.43
BASE_Z = 3.10
BOTTOM = -0.36
TOP = 20.10


def stem_v(z):
    if z <= BASE_Z:
        return BASE_UV * (z - BOTTOM) / (BASE_Z - BOTTOM)
    return BASE_UV + (1 - BASE_UV) * (z - BASE_Z) / (TOP - BASE_Z)


def stem_z(v):
    return np.where(v <= BASE_UV, BOTTOM + v / BASE_UV * (BASE_Z - BOTTOM),
                    BASE_Z + (v - BASE_UV) / (1 - BASE_UV) * (TOP - BASE_Z))


def smooth(lo, hi, value):
    t = np.clip((value - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def grid_noise(rng, u, v, nx, ny):
    """Periodic noise in angle, with independent horizontal and vertical scale."""
    grid = rng.random((ny, nx), dtype=np.float32)
    x, y = u * nx, v * ny
    i, j = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    sx, sy = smooth(0, 1, x - i), smooth(0, 1, y - j)
    a = grid[j % ny, i % nx] * (1 - sx) + grid[j % ny, (i + 1) % nx] * sx
    b = grid[(j + 1) % ny, i % nx] * (1 - sx) + grid[(j + 1) % ny, (i + 1) % nx] * sx
    return a * (1 - sy) + b * sy


def lenticel_patch(streak, rim, z, rng, points):
    rows, columns = streak.shape
    for u, height, span, thickness, shade, kind in points:
        j0 = max(0, int(np.searchsorted(z, height - thickness * 3.0)) - 1)
        j1 = min(rows, int(np.searchsorted(z, height + thickness * 3.0)) + 1)
        ip = int(u * columns)
        n = math.ceil(span * columns)
        columns_here = np.arange(ip - n, ip + n + 1)
        x = (columns_here / columns - u)[None, :] / span
        dy = z[j0:j1, None] - height
        curve = 0.23 * np.sin(4 * x + rng.random() * math.tau) + 0.20 * x
        if kind == "chevron":
            curve += 1.32 * np.abs(x + 0.085)
        stripe = smooth(1.0, 0.69, abs(x))
        ragged = 0.83 + 0.14 * np.sin(14.0 * x + height) + 0.14 * np.cos(21.0 * x + 4.7 * u)
        width = np.sqrt(np.maximum(0.02, 1 - x * x)) * ragged * (1 - 0.16 * x)
        distance = dy / thickness - curve
        style = stripe * smooth(width, width * 0.38, np.abs(distance)) * shade
        edge = stripe * np.exp(-((distance - width * 0.86) / 0.45)**2) * 0.82
        index = np.s_[j0:j1, columns_here % columns]
        streak[index] = np.maximum(streak[index], style)
        rim[index] = np.maximum(rim[index], edge)


def bark_maps(output, source, style, seed):
    rng = np.random.default_rng(seed)
    n, m, period, circum = {
        "Stem": (2048, 4096, TOP, 1.50), "Bough": (1536, 1536, 2.80, 1.03),
        "Twig": (1024, 1024, 0.96, 0.40), "Cork": (1024, 1024, 1.25, 0.93),
    }[style]
    u = (np.arange(n, dtype=np.float32)[None, :] + 0.5) / n
    v = (np.arange(m, dtype=np.float32)[:, None] + 0.5) / m
    z = stem_z(v) if style == "Stem" else v * period
    paper = grid_noise(rng, u, v, 9, 26)
    clouds = grid_noise(rng, u, v, 18, 56)
    grain = grid_noise(rng, u, v, 39, 424)
    fibrils = grid_noise(rng, u, v, 91, 837)
    pore = grid_noise(rng, u, v, 426, 947)
    pixels = rng.random((m, n), dtype=np.float32)
    warp = u + 0.08 * (grid_noise(rng, u, v, 12, 15) - 0.5)
    vertical = np.abs(np.sin(math.tau * (warp * (18 if style == "Stem" else 11)
                                          + 0.22 * clouds + 0.06 * fibrils)))
    breaks = np.abs(np.sin(math.tau * (v * (53 if style == "Stem" else 12) + 0.33 * paper + 0.085 * grain)))
    fissures = np.maximum(smooth(0.28, 0.03, vertical), 0.55 * smooth(0.25, 0.045, breaks))
    fissures *= 0.73 + clouds * 0.27
    sprinkles = np.zeros((m, n), dtype=np.float32)
    edges = np.zeros_like(sprinkles)
    marks = []
    if style == "Stem":
        for i in range(1850):
            z0 = rng.uniform(0.84, TOP - 0.11)
            scale = 0.75 + z0 / 24
            marks.append((rng.random(), z0, rng.uniform(0.002, 0.027) * scale,
                          rng.uniform(0.0011, 0.0106) * scale, rng.uniform(0.45, 0.99), "lenticel"))
        for i in range(64):
            marks.append((rng.random(), rng.uniform(1.16, 18), rng.uniform(0.028, 0.10),
                          rng.uniform(0.006, 0.023), rng.uniform(0.74, 1.00), "lenticel"))
        for u0, z0, width, thick in ((0.475, 1.67, 0.082, 0.033), (0.72, 2.68, 0.075, 0.019),
                                      (0.19, 3.82, 0.094, 0.025), (0.56, 4.66, 0.071, 0.028),
                                      (0.84, 7.23, 0.075, 0.025), (0.33, 9.19, 0.081, 0.029)):
            marks.append((u0, z0, width, thick, 0.98, "chevron"))
        age = smooth(1.18 + 0.99 * paper + 0.34 * clouds, 0.24, z)
    elif style == "Cork":
        age = np.ones_like(paper) * 0.95
    elif style == "Twig":
        age = np.zeros_like(paper)
        for i in range(1290):
            marks.append((rng.random(), rng.uniform(0, period), rng.uniform(0.0007, 0.0075),
                          rng.uniform(0.0005, 0.0024), rng.uniform(0.30, 0.78), "gland"))
    else:
        age = np.zeros_like(paper)
        for i in range(420):
            marks.append((rng.random(), rng.uniform(0, period), rng.uniform(0.0022, 0.045),
                          rng.uniform(0.0007, 0.0095), rng.uniform(0.36, 0.91), "lenticel"))
    lenticel_patch(sprinkles, edges, z[:, 0], rng, marks)
    warm = smooth(0.51, 0.86, paper * 0.67 + clouds * 0.33)
    if style == "Twig":
        paper_color = np.array((0.30, 0.188, 0.133), dtype=np.float32)
        paper = paper * 0.17 + clouds * 0.15
        tone = paper_color[None, None, :] + paper[:, :, None] * (0.62, 0.45, 0.37)
        tone = tone * (1 - sprinkles[:, :, None]) + sprinkles[:, :, None] * (0.55, 0.40, 0.23)
    else:
        color = (0.73, 0.732, 0.703) if style == "Stem" else (0.645, 0.618, 0.553)
        tone = np.full((m, n, 3), color, dtype=np.float32)
        tone += ((clouds - 0.44) * 0.16 + (grain - 0.47) * 0.08 + (fibrils - 0.5) * 0.040
                 + (pore - 0.5) * 0.027 + (pixels - 0.5) * 0.019)[:, :, None]
        tone += warm[:, :, None] * (0.078, 0.034, -0.040)
        gray = smooth(0.61, 0.81, grid_noise(rng, u, v, 29, 61) * 0.73 + clouds * 0.27)
        gray *= (1 - smooth(2.2, 12, z) * 0.46) * (0.48 if style == "Stem" else 0.34)
        tone = tone * (1 - gray[:, :, None]) + gray[:, :, None] * (0.43, 0.47, 0.422)
        depth = age * (0.70 + 0.27 * fissures)
        cork_light = np.clip(0.94 - fissures * 0.61 + 0.25 * (clouds + grain - 1) + 0.18 * (pore - 0.46), 0.12, 1)
        cork = cork_light[:, :, None] * (0.342, 0.307, 0.266) + (0.063, 0.060, 0.056)
        tone = tone * (1 - depth[:, :, None]) + cork * depth[:, :, None]
        marks_color = np.minimum(0.97, sprinkles * (1 - 0.35 * age))
        tone = tone * (1 - marks_color[:, :, None]) + marks_color[:, :, None] * (0.153, 0.137, 0.118)
        tone += edges[:, :, None] * (0.047, 0.021, 0.007)
    water = (0.27 + 0.07 * paper + 0.11 * (1 - age) - 0.09 * fissures * age - 0.14 * sprinkles)
    height = (0.13 * (clouds - 0.5) + 0.058 * (grain - 0.5) + 0.038 * (fibrils - 0.5)
              + 0.043 * (pore - 0.5) + 0.015 * (pixels - 0.5))
    height += age * (0.30 - 0.54 * fissures + 0.16 * clouds)
    height += (0.34 if style == "Twig" else -0.14) * sprinkles + 0.081 * edges
    scalar = 0.015 if style == "Stem" else 0.008 if style == "Cork" else 0.004
    dy = np.gradient(z[:, 0])[:, None]
    # Horizontal differentiation wraps over the cylindrical seam.
    nx = (np.roll(height, 1, axis=1) - np.roll(height, -1, axis=1)) * (0.5 * scalar * n / circum)
    ny = -np.gradient(height, axis=0) * scalar / dy
    normal = tangent_normal(nx, ny)
    ao = np.clip(0.99 - age * fissures * 0.48 - sprinkles * 0.13, 0.37, 1)
    prefix = f"T_Birch_{style}"
    png(output / f"{prefix}_BaseColor.png", tone)
    png(output / f"{prefix}_Normal.png", normal)
    png(output / f"{prefix}_Mask.png", mask_channels(ao, water, np.full_like(ao, 0.75)))
    png(source / f"{prefix}_Height.png", np.clip(0.50 + height, 0, 1)[..., None])
    if style == "Stem":
        png(source / f"{prefix}_Layers.png", np.stack((age, edges, sprinkles), axis=-1))
    return np.ascontiguousarray(height, dtype=np.float32)


def tangent_normal(x, y):
    result = np.stack((x, y, np.ones_like(x)), axis=-1)
    return result / np.linalg.norm(result, axis=-1, keepdims=True) * 0.5 + 0.5


def mask_channels(ao, smoothness, detail):
    return np.stack((np.zeros_like(ao), ao, detail, smoothness), axis=-1)


def leaf_width(t, variant, side=1, serrated=True):
    """Half-width/length of the deltoid-rhombic blade, from petiole to cusp."""
    positions = (0.0, 0.065, 0.19, 0.32, 0.50, 0.66, 0.79, 0.90, 0.97, 1.0)
    widths = (0, 0.16, 0.298, 0.363, 0.301, 0.213, 0.128, 0.063, 0.031, 0)
    scale = (0.92, 0.77, 0.99, 0.86, 1.07)[variant]
    shape = np.interp(t, positions, widths) * scale * (1 + side * (0.015 + variant * 0.009))
    if serrated:
        pitch = np.mod((t - 0.09) * 7.82 + side * 0.13 + variant * 0.025, 1.0)
        teeth = np.interp(pitch, (0, 0.20, 0.34, 0.48, 0.64, 0.85, 1), (-0.45, -0.05, 0.63, 0.08, 0.38, 1.12, -0.45))
        shape += teeth * 0.025 * np.sin(np.clip(t, 0, 1) * math.pi) * smooth(0.07, 0.18, t)
    return shape


def leaf_uv(x, t, variant):
    col, row = variant % LEAF_COLUMNS, variant // LEAF_COLUMNS
    return ((col + 0.5 + x * 0.88) / LEAF_COLUMNS, (row + 0.061 + t * 0.875) / 2)


def leaf_field(x, t, variant, rng):
    x, t = np.broadcast_arrays(x, t)
    lateral = abs(x)
    width = np.where(x < 0, leaf_width(t, variant, -1), leaf_width(t, variant))
    cover = (t > 0) & (t < 1) & (lateral < width)
    micro = rng.random(t.shape, dtype=np.float32)
    loose = grid_noise(rng, x * 0.91 + 0.5, t, 12, 13)
    paper = grid_noise(rng, x * 0.91 + 0.5, t, 36, 33)
    minor = np.zeros(t.shape, dtype=np.float32)
    primary = np.exp(-(x / (0.0055 * (1 - np.clip(t, 0, 0.89)) + 0.0025))**2)
    for k in range(6):
        ratio = (k + 1) / 7
        across = (0.045 + ratio * 0.72) + (0.58 + ratio * 0.23) * lateral - 0.31 * lateral**2
        scale = 0.0050 - k * 0.00029
        main = np.exp(-((t - across - 0.014 * x) / scale)**2) * np.exp(-lateral * (0.92 + k * 0.84))
        primary = np.maximum(main, primary)
        for split in (0.085, 0.142):
            minor = np.maximum(minor, np.exp(-((t - across - 0.86 * (lateral - split)) / 0.0030)**2)
                               * smooth(split, split + 0.023, lateral) * (1 - smooth(0, 0.10, lateral - split)))
    reticulate = (1 - np.abs(np.sin((x * 139 + t * 118 + loose * 0.95))))**7
    reticulate *= (1 - np.abs(np.sin((-x * 245 + t * 143 + paper))))**3
    veins = np.clip(primary * 0.90 + minor * 0.29 + reticulate * 0.11, 0, 1)
    chlor = (loose * 0.13 + paper * 0.07 + micro * 0.033 + 0.038 * (1 - np.clip(t, 0, 1))
             + 0.011 * (variant - 2))
    bright = np.array((0.276, 0.384, 0.090), np.float32)[None, None, :] + chlor[:, :, None] * (0.80, 0.97, 0.43)
    bright += veins[:, :, None] * (0.107, 0.108, 0.060)
    distress = smooth(0.71, 0.94, loose * 0.72 + paper * 0.28) * np.clip(abs(x) / 0.38 + t * 0.52, 0, 1)
    autumn = np.array((0.695, 0.472, 0.082), np.float32)[None, None, :] + chlor[:, :, None] * (1.05, 0.90, 0.19)
    autumn += veins[:, :, None] * (0.091, 0.091, 0.049)
    autumn -= distress[:, :, None] * (0.43, 0.37, 0.079)
    edge = smooth(0.035, 0.0, width - lateral) * smooth(0.05, 0.2, t)
    bright -= edge[:, :, None] * (0.038, 0.029, 0.011)
    autumn -= edge[:, :, None] * (0.067, 0.076, 0.012)
    thickness = np.clip(0.29 + primary * 0.37 + paper * 0.11 - edge * 0.052, 0, 1)
    surface = veins * 0.44 + loose * 0.31 + micro * 0.039
    rough = np.clip(0.55 + 0.12 * loose - 0.10 * veins + edge * 0.04, 0, 1)
    return cover, bright, autumn, surface, rough, thickness


def foliage_maps(output, seed):
    rng = np.random.default_rng(seed)
    size = 384
    tiled_size = (size * 2, size * LEAF_COLUMNS)
    channel_counts = (4, 4, 3, 4, 1)
    leaf = [np.zeros((*tiled_size, k), dtype=np.float32) for k in channel_counts]
    for variant in range(LEAF_VARIANTS):
        col, row = variant % LEAF_COLUMNS, variant // LEAF_COLUMNS
        a = (np.arange(size, dtype=np.float32) + 0.5) / size
        x, t = (a[None, :] - 0.5) / 0.88, (a[:, None] - 0.061) / 0.875
        cover, green, gold, relief, rough, thickness = leaf_field(x, t, variant, rng)
        normal_y, normal_x = np.gradient(relief)
        outputs = (np.dstack((green, cover)), np.dstack((gold, cover)),
                   tangent_normal(-normal_x * 2.4, -normal_y * 2.4),
                   mask_channels(np.ones_like(rough), 1 - rough, np.ones_like(rough)), thickness[..., None])
        for atlas, tile in zip(leaf, outputs):
            atlas[row * size:(row + 1) * size, col * size:(col + 1) * size] = tile
    atlas_images(output, "Leaf", leaf)

    # Distance cutouts follow a narrow, planar branchlet, with each leaf drawn separately.
    size = 512
    tiled_size = (size, size * LEAF_COLUMNS)
    spray = [np.zeros((*tiled_size, k), dtype=np.float32) for k in channel_counts]
    xy = (np.arange(size, dtype=np.float32) + 0.5) / size
    u, v = xy[None, :], xy[:, None]
    for variant in range(LEAF_COLUMNS):
        tile = [np.zeros((size, size, k), dtype=np.float32) for k in channel_counts]
        for color in tile[:2]:
            color[..., :3] = (0.40, 0.48, 0.17) if color is tile[0] else (0.81, 0.64, 0.17)
        tile[2][...] = (0.5, 0.5, 1)
        tile[3][...] = (0, 1, 1, 0.33)
        tile[4][...] = 0.36
        rachis = 0.5 + 0.042 * np.sin(v * 3.4 + variant * 0.8) * v
        branch = (abs(u - rachis) < 0.0048 * (1 - v) + 0.0019) & (v >= 0.025) & (v < 0.91)
        for image in tile[:2]:
            image[branch] = (0.31, 0.199, 0.104, 1.0)
        for rank in range(11):
            foot = 0.081 + rank * 0.073 + rng.uniform(-0.026, 0.026)
            side = 1 if (rank + variant) % 2 else -1
            x0 = 0.5 + side * rng.uniform(0.04, 0.085) + 0.03 * math.sin(foot * 3.4 + variant * 0.8)
            y0 = foot + rng.uniform(0.018, 0.043)
            angle = side * rng.uniform(0.72, 1.39)
            length = rng.uniform(0.21, 0.33) * (1.07 - 0.24 * foot)
            x = ((u - x0) * math.cos(angle) - (v - y0) * 1.52 * math.sin(angle)) / length
            t = ((u - x0) * math.sin(angle) + (v - y0) * 1.52 * math.cos(angle)) / length
            cover, green, gold, relief, rough, thickness = leaf_field(x, t, rank % LEAF_VARIANTS, rng)
            for image, tint in zip(tile[:2], (green, gold)):
                image[cover, :3] = tint[cover]
                image[cover, 3] = 1.0
            ny, nx = np.gradient(relief)
            tile[2][cover] = tangent_normal(-nx * 1.7, -ny * 1.7)[cover]
            tile[3][cover, 3] = (1 - rough)[cover]
            tile[4][cover, 0] = thickness[cover]
        for atlas, pixels in zip(spray, tile):
            atlas[:, variant * size:(variant + 1) * size] = pixels
    atlas_images(output, "Spray", spray)


def atlas_images(output, group, atlases):
    for name, field in zip(("BaseColor", "Autumn_BaseColor", "Normal", "Mask", "Thickness"), atlases):
        png(output / f"T_Birch_{group}_{name}.png", field)


def material_maps(texture_dir, source_dir, seed):
    texture_dir.mkdir(parents=True)
    source_dir.mkdir(parents=True)
    height = {}
    for k, name in enumerate(WOOD_SLOTS):
        print(f"PBR field: {name}", flush=True)
        height[name] = bark_maps(texture_dir, source_dir, name.removeprefix("Birch_"), seed + 53 * k)
    print("PBR atlases: lime-green leaves, gold leaves and cut-out branchlets", flush=True)
    foliage_maps(texture_dir, seed + 5301)
    return height


def pbr(name, texture_prefix, folder, leaf=False, alpha=False, autumn=False):
    material = base_material(name, (0.16, 0.21, 0.061) if leaf else (0.49, 0.45, 0.39))
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes.get("Principled BSDF")
    base = f"T_{texture_prefix}_"
    suffix = "Autumn_BaseColor" if autumn else "BaseColor"
    path = folder / f"{base}{suffix}.png"
    if not path.exists():
        path = path.with_suffix(".jpg")
    diffuse = texture_node(material, path, False, (-720, 370))
    norm = texture_node(material, folder / f"{base}Normal.png", True, (-720, -20))
    mask = texture_node(material, folder / f"{base}Mask.png", True, (-720, -340))
    invert = nodes.new("ShaderNodeMath")
    invert.operation = "SUBTRACT"
    invert.inputs[0].default_value = 1
    links.new(mask.outputs["Alpha"], invert.inputs[1])
    links.new(invert.outputs[0], shader.inputs["Roughness"])
    bump = nodes.new("ShaderNodeNormalMap")
    bump.inputs["Strength"].default_value = 0.66 if leaf else 0.79
    links.new(norm.outputs["Color"], bump.inputs["Color"])
    links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    links.new(diffuse.outputs["Color"], shader.inputs["Base Color"])
    if leaf:
        shader.inputs["Specular IOR Level"].default_value = 0.24
        geometry = nodes.new("ShaderNodeNewGeometry")
        side = nodes.new("ShaderNodeMixRGB")
        side.blend_type = "MULTIPLY"
        side.inputs[2].default_value = (1.12, 1.21, 1.45, 1)
        links.new(geometry.outputs["Backfacing"], side.inputs[0])
        links.new(diffuse.outputs["Color"], side.inputs[1])
        links.new(side.outputs[0], shader.inputs["Base Color"])
        trans = nodes.new("ShaderNodeBsdfTranslucent")
        links.new(diffuse.outputs["Color"], trans.inputs["Color"])
        backlight = nodes.new("ShaderNodeMixShader")
        thickness = texture_node(material, folder / f"{base}Thickness.png", True, (-720, -630))
        scatter = nodes.new("ShaderNodeMath")
        scatter.operation = "MULTIPLY_ADD"
        links.new(thickness.outputs["Color"], scatter.inputs[0])
        scatter.inputs[1].default_value = -0.31
        scatter.inputs[2].default_value = 0.53
        links.new(scatter.outputs[0], backlight.inputs[0])
        links.new(shader.outputs[0], backlight.inputs[1])
        links.new(trans.outputs[0], backlight.inputs[2])
        links.new(backlight.outputs[0], nodes.get("Material Output").inputs["Surface"])
        if alpha:
            cut = nodes.new("ShaderNodeMath")
            cut.operation = "GREATER_THAN"
            cut.inputs[1].default_value = 0.40
            links.new(diffuse.outputs["Alpha"], cut.inputs[0])
            clipped = nodes.new("ShaderNodeMixShader")
            links.new(cut.outputs[0], clipped.inputs[0])
            links.new(nodes.new("ShaderNodeBsdfTransparent").outputs[0], clipped.inputs[1])
            links.new(backlight.outputs[0], clipped.inputs[2])
            links.new(clipped.outputs[0], nodes.get("Material Output").inputs["Surface"])
    return material


def materials(texture_dir, ground_dir):
    mats = {name: pbr(name, name, texture_dir) for name in WOOD_SLOTS}
    mats["Birch_Leaf"] = pbr("Birch_Leaf", "Birch_Leaf", texture_dir, leaf=True)
    mats["Birch_Spray"] = pbr("Birch_Spray", "Birch_Spray", texture_dir, leaf=True, alpha=True)
    mats["Birch_Gold"] = pbr("Birch_Gold", "Birch_Leaf", texture_dir, leaf=True, autumn=True)
    mats["Birch_Paper"] = base_material("Birch_Paper", (0.61, 0.51, 0.40), 0.71)
    mats["Birch_PaperVerso"] = base_material("Birch_PaperVerso", (0.28, 0.164, 0.091), 0.69)
    mats["Birch_Moss"] = base_material("Birch_Moss", (0.080, 0.119, 0.028), 0.83)
    mats["Birch_MossTip"] = base_material("Birch_MossTip", (0.139, 0.175, 0.056), 0.81)
    mats["Birch_Lichen"] = base_material("Birch_Lichen", (0.22, 0.25, 0.197), 0.85)
    mats["Birch_LichenPale"] = base_material("Birch_LichenPale", (0.34, 0.36, 0.306), 0.87)
    mats["Birch_Bud"] = base_material("Birch_Bud", (0.139, 0.077, 0.041), 0.65)
    mats["Birch_Male"] = base_material("Birch_Male", (0.31, 0.223, 0.066), 0.76)
    mats["Birch_Female"] = base_material("Birch_Female", (0.141, 0.202, 0.052), 0.78)
    mats["Birch_Fruit"] = base_material("Birch_Fruit", (0.201, 0.126, 0.061), 0.81)
    mats["Birch_SeedWing"] = base_material("Birch_SeedWing", (0.47, 0.34, 0.182), 0.83)
    mats["Ground"] = pbr("Birch review ground", "Lab_Ground", ground_dir)
    return mats
