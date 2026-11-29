"""Create the oak's PBR maps and reproduce the Blender review materials."""

import math
import shutil
import struct
import zlib

import bpy
import numpy as np

from oak_review import base_material


HERO_MATERIALS = {
    "Bark": (0.62, 0.51, 0.43),
    "Heartwood": (0.48, 0.37, 0.29),
    "LeafBlade": (0.26, 0.34, 0.15),
    "LeafSpray": (0.29, 0.36, 0.16),
    "Moss": (0.072, 0.11, 0.022),
    "Lichen": (0.34, 0.37, 0.31),
    "Bracket": (0.35, 0.25, 0.15),
    "Litter": (0.29, 0.15, 0.044),
}

TILE = 512
LEAF_VARIANTS = ("Adult", "Young", "Twisted", "Torn", "Senescent", "Shade", "Sunlit", "Litter")
LEAF_LENGTHS = (0.108, 0.078, 0.106, 0.096, 0.100, 0.124, 0.099, 0.094)
PROFILE_T = np.array([0, .036, .067, .119, .216, .289, .379, .466, .558, .638, .733, .799, .875, .928, .976, 1])


def blade_width(t, side=1, variant=0):
    t = np.asarray(t)
    t_legal = np.clip(t, 0, 1)
    arc = np.sin(np.pi * t_legal)
    f = np.clip(t + side * 0.022 * np.sin(t * 6.4 + variant * 0.19) * arc, 0, 1)
    width = 0.006 + 0.127 * arc**0.83
    # Bounding arcs of rounded lobes, with a pair of auricles at the foot of the blade.
    for center, rise, inset, spread in (
        (0.052, 0.045, 0.038, 0.090), (0.224, 0.091, 0.061, 0.196),
        (0.391, 0.102, 0.090, 0.233), (0.559, 0.101, 0.107, 0.240),
        (0.728, 0.100, 0.105, 0.218), (0.870, 0.095, 0.050, 0.207),
        (0.917, 0.083, 0.000, 0.178),
    ):
        offset = (f - center) / rise
        lobe = np.where(abs(offset) < 1, inset + spread * np.sqrt(np.maximum(0, 1 - offset**2)), 0.0)
        overlap = np.maximum(0.0, 0.022 - abs(width - lobe))
        width = np.maximum(width, lobe) + overlap**2 / 0.088
    width *= 1.0 + 0.014 * np.sin(t * 122.2 + side * 2 + variant) * arc
    if variant == 1:
        width *= 0.86
    if variant == 2:
        width *= 1 + side * 0.09 * np.sin(t * 4.6)
    if variant == 3 and side == 1:
        width *= 1 - 0.48 * np.exp(-((t - 0.555) / 0.024) ** 2)
    return width


def midrib(t, variant):
    scale = 0.10 if variant in (2, 4, 7) else 0.043
    return scale * np.sin(t * np.pi) * np.sin(2.88 * t + 0.33 * variant)


def blade_uv(s, t, index):
    return atlas_uv(0.5 + s * 0.89, 0.065 + t * 0.87, index)


def atlas_uv(s, t, index):
    return ((index % 4 + s) / 4, (index // 4 + t) / 4)


def crinkle(s, t, phase=0):
    return (
        0.5 * np.sin(11.6 * s + 6.1 * t + phase) * np.cos(10.3 * t - 2.2 * s)
        + 0.27 * np.sin(33 * s - 32.5 * t + 0.9 * phase) * np.cos(31.7 * t + 3.9 * s)
        + 0.13 * np.sin(100.8 * s + 68.3 * t - 1.4 * phase) * np.cos(43.7 * s - 51.3 * t)
        + 0.055 * np.sin(262.1 * s + 197 * t) * np.cos(110.2 * t + 143.8 * s)
    )


def blade_fields(s, t, variant):
    d = s - midrib(t, variant)
    width = np.where(d < 0, blade_width(t, -1, variant), blade_width(t, 1, variant))
    shape = np.minimum.reduce((width - np.abs(d), t, 1 - t))
    alpha = np.clip(0.5 + shape * 340, 0, 1)
    if variant == 3:
        alpha *= np.clip((((t - 0.735) / 0.020) ** 2 + ((d + 0.197) / 0.038) ** 2 - 1) * 6, 0, 1)
    vein = np.exp(-((d / 0.017) * (1 + t * 2.2)) ** 2)
    smaller = np.zeros_like(s)
    for i, reach in enumerate([0.19, 0.40, 0.59, 0.76, 0.89]):
        base = reach - (0.10 - i * 0.009)
        flow = (t - base - np.abs(d) * (0.38 - i * 0.028) - 0.32 * d * d)
        smaller = np.maximum(smaller, np.exp(-(flow / 0.0074) ** 2) * np.clip(1 - np.abs(d) * 2.4, 0, 1))
    capillaries = 0.5 + 0.5 * np.sin(331 * t - np.abs(d) * 195 + 2 * np.sin(30 * t + 33 * s))
    capillaries *= 0.5 + 0.5 * np.cos(135 * t + np.abs(d) * 88)
    noise = crinkle(s * 1.18, t, phase=variant * 1.57)
    palette = [(80, 113, 38), (119, 147, 56), (72, 100, 41), (94, 116, 39),
               (99, 111, 39), (61, 87, 32), (104, 126, 42), (111, 78, 36)]
    rgb = np.zeros(s.shape + (3,)) + palette[variant]
    rgb += (noise[..., None] * (22, 27, 13) + vein[..., None] * (32, 26, 5)
            + smaller[..., None] * (15, 14, 2) + capillaries[..., None] * (2.5, 2.8, 1.8))
    edge = 1 - np.clip(shape * 29, 0, 1)
    if variant in (4, 7):
        rgb += (edge * np.clip(0.8 + noise * 1.15, 0, 1))[..., None] * (38, -5, 5)
    lesion = np.clip((noise - 0.39) * 4.2, 0, 0.64) * (0.59 if variant in (3, 4, 7) else 0.17)
    rgb = rgb * (1 - lesion[..., None]) + lesion[..., None] * (94, 59, 29)
    height = 0.4 + vein * 0.34 + smaller * 0.15 + noise * 0.085 + capillaries * 0.028
    roughness = np.clip(0.57 + 0.16 * noise + 0.07 * edge + (0.15 if variant == 7 else 0), 0, 1)
    thickness = np.clip(0.27 + vein * 0.59 + smaller * 0.21 + noise * 0.072, 0, 1)
    return rgb, alpha, height, roughness, thickness


def normal_from_height(height, scale):
    dy, dx = np.gradient(height)
    normal = np.stack((-dx * scale, -dy * scale, np.ones_like(dx)), axis=-1)
    return normal / np.linalg.norm(normal, axis=-1, keepdims=True) * 0.5 + 0.5


def png(path, pixels):
    """Write explicitly encoded PNG channels. The input is bottom-up, like Blender UVs."""
    if not np.issubdtype(pixels.dtype, np.integer):
        pixels = np.rint(np.clip(pixels, 0, 1) * 255).astype(np.uint8)
    height, width, channels = pixels.shape
    rows = pixels[::-1].copy().reshape(height, width * channels)
    filtered = np.empty((height, 1 + width * channels), dtype=np.uint8)
    filtered[:, 0] = 1
    filtered[:, 1:channels + 1] = rows[:, :channels]
    filtered[:, channels + 1:] = rows[:, channels:] - rows[:, :-channels]

    def chunk(tag, content):
        return struct.pack(">I", len(content)) + tag + content + struct.pack(">I", zlib.crc32(tag + content))

    header = struct.pack(">IIBBBBB", width, height, 8, {1: 0, 3: 2, 4: 6}[channels], 0, 0, 0)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                     + chunk(b"IDAT", zlib.compress(filtered.tobytes(), 6)) + chunk(b"IEND", b""))


def spray_texture(x, y, index):
    lean = 0.145 * math.sin(1.9 * index + 0.43)
    stem = 0.50 + lean * np.maximum(0, y - 0.08) ** 1.2
    alpha = np.clip(0.5 + (0.0049 - np.abs(x - stem)) * 460, 0, 1) * (y > 0.083) * (y < 0.876)
    rgb = np.zeros(x.shape + (3,)) + (77, 75, 35)
    height = np.zeros_like(x) + 0.31
    roughness = np.zeros_like(x) + 0.72
    thickness = np.zeros_like(x) + 0.74
    count = 12 if index % 3 != 0 else 11
    for leaf in range(count):
        f = (leaf + 0.55) / count
        origin_y = 0.115 + f * 0.70
        origin_x = 0.50 + lean * max(0, origin_y - 0.08) ** 1.2
        angle = (1.26 - 0.99 * f + 0.29 * math.sin(leaf * 8.41 + index)) * (-1 if leaf % 2 else 1)
        length = (0.34 - f * 0.155 + 0.06 * math.sin(leaf * 3.1 + index)) * (0.92 + 0.06 * (index % 3))
        dx, dy = (x - origin_x) / length, (y - origin_y) / length
        s = (dx * math.cos(angle) - dy * math.sin(angle)) / (0.76 + 0.17 * math.cos(leaf * 0.99))
        t = dx * math.sin(angle) + dy * math.cos(angle)
        variant = (0, 5, 0, 6, 2, 0, 6, 5, 3, 1, 0, 1)[(leaf + index) % 12]
        patch = (abs(s) < 0.60) & (t > -0.02) & (t < 1.02)
        color, coverage, relief, rough, thick = blade_fields(s[patch], t[patch], variant)
        idx = np.where(patch)
        place = coverage >= alpha[idx] * 0.75
        idx = tuple(coord[place] for coord in idx)
        rgb[idx] = color[place]
        height[idx] = relief[place]
        roughness[idx] = rough[place]
        thickness[idx] = thick[place]
        alpha[idx] = np.maximum(alpha[idx], coverage[place])
    return rgb, alpha, height, roughness, thickness


def leaf_atlas(textures):
    print("Build leaf/terminal shoot atlas", flush=True)
    outputs = {
        "BaseColor": np.zeros((4 * TILE, 4 * TILE, 4)),
        "Normal": np.zeros((4 * TILE, 4 * TILE, 3)),
        "Mask": np.zeros((4 * TILE, 4 * TILE, 4)),
        "Thickness": np.zeros((4 * TILE, 4 * TILE, 3)),
    }
    x, y = np.meshgrid((np.arange(TILE) + 0.5) / TILE, (np.arange(TILE) + 0.5) / TILE)
    for tile in range(16):
        if tile < 8:
            t = (y - 0.065) / 0.87
            rgb, alpha, height, roughness, thickness = blade_fields((x - 0.5) / 0.89, t, tile)
        else:
            rgb, alpha, height, roughness, thickness = spray_texture(x, y, tile - 8)
        a, b = tile % 4 * TILE, tile // 4 * TILE
        region = np.s_[b:b + TILE, a:a + TILE]
        outputs["BaseColor"][region] = np.dstack((rgb / 255, alpha))
        outputs["Normal"][region] = normal_from_height(height, 6.0 if tile < 8 else 2.7)
        outputs["Mask"][region] = np.dstack((np.zeros_like(alpha), np.full_like(alpha, 0.93), np.ones_like(alpha), 1 - roughness))
        wet = np.clip(0.79 - thickness * 0.33 + crinkle(x, y) * 0.21, 0, 1)
        outputs["Thickness"][region] = np.dstack((thickness, wet, np.full_like(alpha, 0.80 if tile in (4, 7) else 0.12)))
    for kind, data in outputs.items():
        png(textures / f"T_Oak_Leaf_{kind}.png", data)


def organism_atlas(textures):
    x, y = np.meshgrid((np.arange(1024) + 0.5) / 1024, (np.arange(1024) + 0.5) / 1024)
    for stem, kind in [("Heartwood", 0), ("Habitat", 1)]:
        if kind == 0:
            bend = 0.013 * np.sin(y * math.tau) + crinkle(x * 1.7, y * 0.31) * 0.018
            fibres = np.sin(math.tau * 63 * (x + bend) + 2.4 * np.sin(x * 88))
            split = np.clip(fibres, 0, 1) ** 7 * np.clip(0.6 + crinkle(x * 2.4, y * 0.4), 0, 1)
            pores = 0.5 + 0.5 * np.sin(math.tau * 191 * (x + bend) + 2 * np.sin(y * 67))
            overall = crinkle(x * 1.9, y * 1.22)
            decayed = 0.53 - 0.22 * split + overall * 0.27 + 0.032 * pores
            grain = np.hypot((x - 0.74) * 2.12, (y - 0.5) * 0.96) + 0.017 * np.sin(x * 32) * np.sin(y * 42)
            rings = np.sin(grain * math.tau * 26 + np.sin(grain * 71))
            exposed = 0.57 + 0.077 * rings + overall * 0.19 - split * 0.06
            relief = np.where(x < 0.5, decayed, exposed)
            basis = np.where(x[..., None] < 0.5, (69, 53, 37), (111, 83, 51))
            rgb = basis + (relief - 0.5)[..., None] * (153, 124, 92)
        else:
            relief = 0.5 + crinkle(x * 1.4, y * 1.7) * 0.38
            porosity = 0.5 + 0.5 * np.sin(x * 756.13 + 1.2 * np.cos(y * 931)) * np.cos(y * 942.5)
            relief -= 0.13 * porosity**4
            hue = np.select(np.broadcast_arrays(x < 1 / 3, x < 2 / 3), [0, 1], default=2)
            colors = np.array([(62, 76, 23), (105, 109, 87), (160, 131, 91)])
            band = np.sin(y * math.tau * 14 + crinkle(x, y) * 3.2)
            rgb = colors[hue] + (relief - 0.5)[..., None] * (104, 90, 73)
            rgb += (band * (hue == 2))[..., None] * (20, 24, 18)
        png(textures / f"T_Oak_{stem}_BaseColor.png", rgb / 255)
        png(textures / f"T_Oak_{stem}_Normal.png", normal_from_height(relief, 5.1))
        mask = np.dstack((np.zeros_like(x), 0.78 + 0.16 * relief, np.ones_like(x), 0.14 + 0.25 * relief))
        png(textures / f"T_Oak_{stem}_Mask.png", mask)


def raw_image(path, linear):
    image = bpy.data.images.load(str(path.resolve()), check_existing=True)
    if linear:
        image.colorspace_settings.name = "Non-Color"
    return image


def image_pixels(image):
    width, height = image.size
    data = np.empty(width * height * 4, dtype=np.float32)
    image.pixels.foreach_get(data)
    return data.reshape(height, width, 4)


def prepare_scans(downloads, textures, source):
    textures.mkdir(parents=True, exist_ok=True)
    source.mkdir(parents=True, exist_ok=True)
    for label, stem in [("bark", "Oak_Bark"), ("ground", "Lab_Ground")]:
        print(f"Pack HDRP mask from {label} ARM", flush=True)
        shutil.copyfile(downloads / f"{label}_color.jpg", textures / f"T_{stem}_BaseColor.jpg")
        shutil.copyfile(downloads / f"{label}_normal.png", textures / f"T_{stem}_Normal.png")
        image = raw_image(downloads / f"{label}_arm.png", True)
        arm = image_pixels(image)
        mask = np.empty_like(arm)
        mask[:, :, 0] = 0.0
        mask[:, :, 1] = arm[:, :, 0]
        mask[:, :, 2] = 1.0
        mask[:, :, 3] = 1 - arm[:, :, 1]
        png(textures / f"T_{stem}_Mask.png", mask)
        bpy.data.images.remove(image)
    shutil.copyfile(downloads / "bark_height.png", source / "T_Oak_Bark_Height.png")


def texture_node(material, path, linear, location, label=None):
    node = material.node_tree.nodes.new("ShaderNodeTexImage")
    node.location = location
    node.label = label or path.stem
    node.image = raw_image(path, linear)
    return node


def material_pbr(material_name, stem, textures, normal_scale=1.0, leaf=False, alpha=False):
    material = base_material(material_name, HERO_MATERIALS.get(material_name, (0.18, 0.14, 0.10)))
    nodes, links = material.node_tree.nodes, material.node_tree.links
    principled = nodes.get("Principled BSDF")
    base_path = textures / f"T_{stem}_BaseColor.png"
    if not base_path.exists():
        base_path = base_path.with_suffix(".jpg")
    diffuse = texture_node(material, base_path, False, (-680, 500))
    mask = texture_node(material, textures / f"T_{stem}_Mask.png", True, (-680, -55))
    invert = nodes.new("ShaderNodeMath")
    invert.operation = "SUBTRACT"
    invert.inputs[0].default_value = 1.0
    links.new(mask.outputs["Alpha"], invert.inputs[1])
    links.new(invert.outputs[0], principled.inputs["Roughness"])
    normal = texture_node(material, textures / f"T_{stem}_Normal.png", True, (-680, -365))
    bump = nodes.new("ShaderNodeNormalMap")
    bump.inputs["Strength"].default_value = normal_scale
    links.new(normal.outputs["Color"], bump.inputs["Color"])
    links.new(bump.outputs["Normal"], principled.inputs["Normal"])
    links.new(diffuse.outputs["Color"], principled.inputs["Base Color"])
    if not leaf:
        return material

    output = nodes.get("Material Output")
    geometry = nodes.new("ShaderNodeNewGeometry")
    sides = nodes.new("ShaderNodeMixRGB")
    sides.blend_type = "MULTIPLY"
    sides.inputs[2].default_value = (1.19, 1.26, 1.46, 1)
    links.new(geometry.outputs["Backfacing"], sides.inputs[0])
    links.new(diffuse.outputs["Color"], sides.inputs[1])
    links.new(sides.outputs[0], principled.inputs["Base Color"])
    principled.inputs["Specular IOR Level"].default_value = 0.25
    thickness = texture_node(material, textures / "T_Oak_Leaf_Thickness.png", True, (-680, -690))
    split = nodes.new("ShaderNodeSeparateColor")
    links.new(thickness.outputs["Color"], split.inputs[0])
    spread = nodes.new("ShaderNodeMath")
    spread.operation = "MULTIPLY_ADD"
    spread.inputs[1].default_value = -0.22
    spread.inputs[2].default_value = 0.28
    links.new(split.outputs["Red"], spread.inputs[0])
    transmission = nodes.new("ShaderNodeBsdfTranslucent")
    links.new(diffuse.outputs["Color"], transmission.inputs["Color"])
    mix = nodes.new("ShaderNodeMixShader")
    links.new(spread.outputs[0], mix.inputs[0])
    links.new(principled.outputs[0], mix.inputs[1])
    links.new(transmission.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], output.inputs["Surface"])
    if alpha:
        transparent = nodes.new("ShaderNodeBsdfTransparent")
        cut = nodes.new("ShaderNodeMath")
        cut.operation = "GREATER_THAN"
        cut.inputs[1].default_value = 0.42
        links.new(diffuse.outputs["Alpha"], cut.inputs[0])
        masked = nodes.new("ShaderNodeMixShader")
        links.new(cut.outputs[0], masked.inputs[0])
        links.new(transparent.outputs[0], masked.inputs[1])
        links.new(mix.outputs[0], masked.inputs[2])
        links.new(masked.outputs[0], output.inputs["Surface"])
    return material


def load_materials(textures):
    mat = {}
    for label in HERO_MATERIALS:
        is_leaf = label.startswith("Leaf")
        stem = "Leaf" if is_leaf or label == "Litter" else "Habitat" if label in ("Moss", "Lichen", "Bracket") else label
        scale = 0.82 if label in ("Bark", "Heartwood") else 0.67
        mat[label] = material_pbr(label, f"Oak_{stem}", textures, scale, leaf=is_leaf or label == "Litter", alpha=is_leaf or label == "Litter")
    mat["Ground"] = material_pbr("Ground", "Lab_Ground", textures, 0.61)
    return mat
