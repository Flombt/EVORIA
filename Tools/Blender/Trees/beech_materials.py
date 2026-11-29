"""Derive Fagus surface fields and explicitly pack HDRP maps."""

import math
from functools import partial

import bpy
import numpy as np

from oak_materials import image_pixels, material_pbr, normal_from_height, png, raw_image, texture_node


LEAVES = ("Young", "Mature", "Folded", "Torn", "Wet", "Aging", "Autumn", "Dead")
PALETTE = np.array(((0.47, 0.62, 0.24), (0.26, 0.40, 0.14), (0.32, 0.45, 0.17), (0.28, 0.42, 0.15),
                    (0.24, 0.36, 0.13), (0.42, 0.48, 0.18), (0.66, 0.38, 0.13), (0.47, 0.29, 0.16)))
CELL = 0.25
PADDING = 0.042


def noise(size, u_count, v_count, rng):
    def indices(count):
        p = np.arange(size, dtype=np.float32) * (count / size)
        whole = p.astype(np.int32)
        f = p - whole
        return whole, (whole + 1) % count, (f * f * (3 - 2 * f)).astype(np.float32)

    grid = rng.uniform(-1, 1, (v_count, u_count)).astype(np.float32)
    x, xx, gx = indices(u_count)
    y, yy, gy = indices(v_count)
    horizontal = grid[:, x] * (1 - gx) + grid[:, xx] * gx
    return (horizontal[y] * (1 - gy[:, None]) + horizontal[yy] * gy[:, None])


def hdrp_mask(ao, detail, smoothness):
    return np.stack((np.zeros_like(ao), ao, detail, smoothness), axis=-1)


def photo_grain(reference, size):
    image = raw_image(reference, True)
    pixels = image_pixels(image)
    height, width = pixels.shape[:2]
    # Trunk at right of the reference. Keep only a softly windowed chromatic residual.
    u = np.linspace(0.79 * width, 0.956 * width, size, dtype=np.float32)
    v = np.linspace(0.30 * height, 0.48 * height, size, dtype=np.float32)
    x, y = u.astype(np.int32), v.astype(np.int32)
    fx, fy = (u - x).astype(np.float32), (v - y).astype(np.float32)
    gray = pixels[..., :3].mean(axis=2)
    horizontal = gray[:, x] * (1 - fx) + gray[:, x + 1] * fx
    color = horizontal[y] * (1 - fy[:, None]) + horizontal[y + 1] * fy[:, None]
    interval = size // 100
    mean = sum(np.roll(np.roll(color, dy, 0), dx, 1)
               for dy, dx in ((0, 0), (0, interval), (interval, 0), (0, -interval), (-interval, 0))) * 0.2
    pos = np.linspace(0, 1, size, dtype=np.float32)
    feather = np.clip(10 * np.minimum(pos, 1 - pos), 0, 1)
    bpy.data.images.remove(image)
    return np.clip((color - mean) * 0.52, -0.023, 0.023) * feather * feather[:, None]


def bark(textures, source, reference):
    rng = np.random.default_rng(812476)
    size = 4096
    layer = partial(noise, size, rng=rng)
    broad = layer(4, 5) * 0.68 + layer(11, 9) * 0.35
    streaks = layer(52, 8) * 0.66 + layer(121, 21) * 0.34
    middle = layer(43, 52) * 0.62 + layer(132, 115) * 0.38
    grains = layer(371, 295) * 0.56 + layer(1019, 937) * 0.30 + layer(1732, 1010) * 0.14
    scars = np.zeros((size, size), dtype=np.float32)
    for _ in range(336):
        u, v = rng.random(2)
        span = rng.uniform(0.0016, 0.013)
        x = np.arange(int((u - 4 * span) * size), int((u + 4 * span) * size))
        y = np.arange(int((v - 0.021) * size), int((v + 0.021) * size))
        ux = (x / size - u) / span
        vy = y[:, None] / size - v
        bend = np.clip(ux * ux, 0, 4) * rng.uniform(0.0003, 0.0016)
        scar = np.exp(-ux * ux * 1.8 - ((vy - bend) / rng.uniform(0.00048, 0.0023)) ** 2)
        region = np.ix_(y % size, x % size)
        scars[region] = np.maximum(scars[region], scar * rng.uniform(0.25, 0.91))
    moisture = np.clip((streaks * 0.50 + broad * 0.55 + middle * 0.19 - 0.04) * 2.5, 0, 1)
    film = np.clip((broad * 0.76 + middle * 0.27 - 0.18) * 1.4, 0, 1)
    dust = np.clip((-broad * 0.60 + grains * 0.18 - 0.22) * 1.6, 0, 1)
    base = 0.55 + 0.064 * broad + 0.063 * streaks + 0.045 * middle + 0.061 * grains - 0.175 * scars
    if reference:
        base += photo_grain(reference, size)
    png(textures / "T_Beech_Bark_BaseColor.png", np.stack((base + 0.022 + 0.047 * dust - 0.054 * film,
        base + 0.009 + 0.018 * dust - 0.008 * film, base - 0.029 - 0.018 * dust - 0.068 * film), axis=-1))
    height = 0.52 + 0.072 * broad + 0.065 * middle + 0.065 * grains + 0.055 * streaks - 0.18 * scars
    h = height[::2, ::2]
    png(source / "T_Beech_Bark_Height.png", (np.clip(height, 0, 1) * 255).astype(np.uint8)[..., None])
    png(textures / "T_Beech_Bark_Normal.png", normal_from_height(h, 9.8))
    ao = 0.97 - 0.19 * scars - 0.10 * np.clip(-middle, 0, 1)
    png(textures / "T_Beech_Bark_Mask.png", hdrp_mask(ao[::2, ::2], np.full_like(h, 0.78), (0.37 + 0.07 * film - 0.10 * scars)[::2, ::2]))
    png(textures / "T_Beech_Bark_Coat.png", moisture[::2, ::2, None])
    png(source / "T_Beech_Bark_Layers.png", np.stack((film, dust, moisture), axis=-1)[::2, ::2])
    detail = noise(1024, 244, 175, rng) * 0.66 + noise(1024, 477, 321, rng) * 0.34
    dy, dx = np.gradient(detail)
    png(textures / "T_Beech_Bark_Detail.png", np.stack((0.5 + detail * 0.14, 0.5 - dy * 0.14,
                                                       0.5 + detail * 0.08, 0.5 - dx * 0.14), axis=-1))


def blade_width(t, side, variant):
    t = np.clip(t, 0, 1)
    base = 0.306 * (np.maximum(0, np.sin(t * math.pi)) ** 0.79) * (1.16 - 0.39 * t)
    base *= 1 + 0.044 * np.sin(13 * math.pi * t + side * 0.81 + variant * 0.28) + side * 0.047 * np.sin(t * math.pi)
    if variant == 3 and side == 1:
        base -= 0.135 * np.exp(-((t - 0.64) / 0.027)**2)
    return np.maximum(base, 0)


def blade_uv(x, y, cell):
    pad = PADDING
    return ((cell % 4 + pad + (1 - 2 * pad) * x) * CELL,
            (cell // 4 + pad + (1 - 2 * pad) * y) * CELL)


def blade_fields(s, t, variant):
    curve = 0.018 * np.sin(t * math.pi) * ((variant % 3) - 1)
    signed = s - 0.5 - curve
    lateral = np.abs(signed)
    width = np.where(signed > 0, blade_width(t, 1, variant), blade_width(t, -1, variant))
    alpha = np.clip((width - lateral) * 155 + 0.5, 0, 1) * (t > 0) * (t < 1)
    rib = np.exp(-(lateral / (0.006 + 0.007 * np.clip(1 - t, 0, 1))) ** 2)
    shifted = (t - lateral * (0.79 + t * 0.18) + lateral ** 2 * 0.48) * 8.3
    laterals = np.exp(-((shifted - np.rint(shifted)) * (15 + lateral * 29)) ** 2) * np.clip(1 - lateral, 0, 1)
    laterals *= np.clip((t - 0.12) * 26, 0, 1) * np.clip((0.91 - t) * 18, 0, 1)
    minor = 0.45 * np.sin(t * 303 + np.sin(s * 133) + lateral * 212) * np.cos(s * 288 - t * 48)
    pigment = 0.088 * np.sin(17.0 * t + np.cos(s * 18 + variant * 1.4)) + 0.056 * np.cos(26 * (s - t * 0.3)) + minor * 0.043
    fine = np.clip(lateral / np.maximum(0.004, width), 0, 1)
    fade = (0.018 if variant < 5 else 0.082) * fine**7
    base = PALETTE[variant] + (pigment - fade)[..., None] * (0.78, 0.89, 0.48)
    base += (rib * 0.15 + laterals * 0.075)[..., None] * (1.0, 0.99, 0.59)
    texture = rib * 0.20 + laterals * 0.12 + 0.022 * np.cos(shifted * math.tau) + 0.011 * minor
    smooth = np.full_like(t + s, (0.44, 0.46, 0.43, 0.41, 0.73, 0.33, 0.32, 0.24)[variant]) - rib * 0.13
    thickness = (0.24, 0.41, 0.45, 0.42, 0.48, 0.58, 0.64, 0.79)[variant] + rib * 0.48 + laterals * 0.25
    return base, alpha, texture, smooth, np.clip(thickness, 0, 1)


def shoot_layout(index):
    lean = math.sin(index * 1.76 + 0.19) * 0.15
    for j in range(12):
        row = 0.14 + 0.059 * j
        side = (1 if j % 2 else -1) * (1 if index % 2 else -1)
        center = 0.50 + lean * row * row
        direction = (side * (0.75 + 0.19 * math.sin(index + 0.40 * j)), 0.49 + 0.019 * j)
        characteristic = (1, 2, 0, 3, 0, 5, 6, 7)[index % 8]
        variant = characteristic if (index >= 4 or j % 4 != 2) else 1
        yield j, center, row, side, direction, (0.230 - 0.007 * j) * (1 + 0.16 * math.sin(j * 1.67 + index)), variant


def atlas(textures):
    size = 2048
    tile = size // 4
    coord = (np.linspace(0, 1, tile, dtype=np.float32) - PADDING) / (1 - 2 * PADDING)
    u, v = np.meshgrid(coord, coord)
    base = np.empty((size, size, 4), dtype=np.float32)
    normal = np.full((size, size, 3), (0.50, 0.50, 1), dtype=np.float32)
    mask = np.zeros_like(base)
    thick = np.zeros((size, size, 1), dtype=np.float32)
    for cell in range(16):
        if cell < 8:
            color, alpha, height, smooth, thickness = blade_fields(u, v, cell)
        else:
            index = cell - 8
            center = 0.5 + math.sin(index * 1.76 + 0.19) * 0.15 * v * v
            color = np.full((tile, tile, 3), PALETTE[(1, 2, 0, 1, 0, 5, 6, 7)[index]], dtype=np.float32)
            alpha = np.clip((0.004 - np.abs(u - center)) * 420 + 0.5, 0, 1) * (v > 0.085) * (v < 0.877)
            color[alpha > 0] = (0.37, 0.28, 0.19)
            height, smooth, thickness = alpha * 0.075, alpha * 0.35, alpha * 0.76
            for _, start, row, side, (dx, dy), length, variant in shoot_layout(index):
                dl = math.hypot(dx, dy)
                dx, dy = dx / dl, dy / dl
                along = (u - start) * dx + (v - row) * dy
                across = (u - start) * dy - (v - row) * dx
                twig = (np.abs(across) < 0.0018) & (along > 0) & (along < 0.034)
                alpha[twig], color[twig], thickness[twig] = 1, (0.40, 0.31, 0.22), 0.80
                rgb, blade, relief, sheen, density = blade_fields(0.5 + across / length * 0.86, (along - 0.025) / length, variant)
                draw = blade > 0.025
                color[draw], alpha[draw], height[draw], smooth[draw], thickness[draw] = rgb[draw], np.maximum(alpha[draw], blade[draw]), relief[draw], sheen[draw], density[draw]
        row, column = divmod(cell, 4)
        selection = np.s_[row * tile:(row + 1) * tile, column * tile:(column + 1) * tile]
        base[selection] = np.dstack((color, alpha))
        normal[selection] = normal_from_height(height, 2.0 if cell < 8 else 0.85)
        mask[selection] = hdrp_mask(np.full_like(height, 0.95), np.zeros_like(height), smooth)
        thick[selection] = thickness[..., None]
    for label, values in (("BaseColor", base), ("Normal", normal), ("Mask", mask), ("Thickness", thick)):
        png(textures / f"T_Beech_Leaf_{label}.png", values)


def accessory_maps(textures):
    size = 512
    rng = np.random.default_rng(71402)
    schemes = {
        "Wood": ((0.55, 0.413, 0.30), 0.34),
        "Moss": ((0.24, 0.35, 0.12), 0.29),
        "Lichen": ((0.54, 0.56, 0.47), 0.22),
        "Algae": ((0.30, 0.37, 0.22), 0.36),
        "Fungus": ((0.55, 0.41, 0.27), 0.41),
        "Bud": ((0.43, 0.26, 0.17), 0.48),
        "Flower": ((0.55, 0.56, 0.23), 0.33),
        "Cupule": ((0.50, 0.35, 0.21), 0.29),
    }
    horizontal = {"Moss": 173, "Lichen": 88, "Algae": 53, "Wood": 7, "Fungus": 39, "Bud": 118, "Flower": 135, "Cupule": 132}
    for label, (color, smooth) in schemes.items():
        coarse = noise(size, 13, 17, rng)
        fine = noise(size, horizontal[label], 71 if label != "Wood" else 164, rng)
        field = 0.48 + 0.35 * coarse + 0.21 * fine
        rgb = np.asarray(color) + (field - 0.5)[..., None] * (0.28, 0.24, 0.18)
        png(textures / f"T_Beech_{label}_BaseColor.png", rgb)
        png(textures / f"T_Beech_{label}_Normal.png", normal_from_height(field, 2.4))
        png(textures / f"T_Beech_{label}_Mask.png", hdrp_mask(0.88 + 0.12 * field, np.zeros_like(field), smooth + 0.08 * field))


def build_maps(textures, source, reference):
    textures.mkdir(parents=True, exist_ok=True)
    source.mkdir(parents=True, exist_ok=True)
    print("Baking silver-gray bark fields and local moisture mask", flush=True)
    bark(textures, source, reference)
    print("Baking the eight blade and eight shoot cells", flush=True)
    atlas(textures)
    accessory_maps(textures)


def leaf_material(label, textures, cutout):
    material = material_pbr(label, "Beech_Leaf", textures, 0.72)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    pbr = nodes.get("Principled BSDF")
    pbr.inputs["Specular IOR Level"].default_value = 0.28
    base = next(node for node in nodes if node.type == "TEX_IMAGE" and node.label.endswith("BaseColor"))
    back = nodes.new("ShaderNodeNewGeometry")
    sides = nodes.new("ShaderNodeMixRGB")
    sides.blend_type = "MULTIPLY"
    sides.inputs[2].default_value = (1.23, 1.20, 1.13, 1)
    links.new(back.outputs["Backfacing"], sides.inputs[0])
    links.new(base.outputs["Color"], sides.inputs[1])
    links.new(sides.outputs[0], pbr.inputs["Base Color"])
    smoother = nodes.new("ShaderNodeMath")
    smoother.operation = "MULTIPLY_ADD"
    smoother.inputs[1].default_value = 0.082
    links.new(back.outputs["Backfacing"], smoother.inputs[0])
    links.new(pbr.inputs["Roughness"].links[0].from_socket, smoother.inputs[2])
    links.new(smoother.outputs[0], pbr.inputs["Roughness"])
    density = texture_node(material, textures / "T_Beech_Leaf_Thickness.png", True, (-710, -660))
    inverse = nodes.new("ShaderNodeMath")
    inverse.operation = "MULTIPLY_ADD"
    inverse.inputs[1].default_value = -0.46
    inverse.inputs[2].default_value = 0.53
    links.new(density.outputs["Color"], inverse.inputs[0])
    scattering = nodes.new("ShaderNodeBsdfTranslucent")
    links.new(base.outputs["Color"], scattering.inputs["Color"])
    mixing = nodes.new("ShaderNodeMixShader")
    links.new(inverse.outputs[0], mixing.inputs[0])
    links.new(pbr.outputs["BSDF"], mixing.inputs[1])
    links.new(scattering.outputs[0], mixing.inputs[2])
    result = mixing.outputs[0]
    if cutout:
        cut = nodes.new("ShaderNodeMath")
        cut.operation = "GREATER_THAN"
        cut.inputs[1].default_value = 0.44
        links.new(base.outputs["Alpha"], cut.inputs[0])
        clipped = nodes.new("ShaderNodeMixShader")
        links.new(cut.outputs[0], clipped.inputs[0])
        links.new(nodes.new("ShaderNodeBsdfTransparent").outputs[0], clipped.inputs[1])
        links.new(result, clipped.inputs[2])
        result = clipped.outputs[0]
    links.new(result, nodes.get("Material Output").inputs["Surface"])
    return material


def load_materials(textures, lab_textures):
    mat = {label: material_pbr(f"Beech_{label}", f"Beech_{label}", textures, 0.78)
           for label in ("Bark", "Wood", "Moss", "Lichen", "Algae", "Fungus", "Bud", "Flower", "Cupule")}
    mat["Blade"] = leaf_material("Beech_Blade", textures, False)
    mat["Shoot"] = leaf_material("Beech_Shoot", textures, True)
    bark_mat = mat["Bark"]
    nodes, links = bark_mat.node_tree.nodes, bark_mat.node_tree.links
    uv = nodes.new("ShaderNodeTexCoord")
    scale = nodes.new("ShaderNodeVectorMath")
    scale.operation = "SCALE"
    scale.inputs["Scale"].default_value = 3.45
    links.new(uv.outputs["UV"], scale.inputs[0])
    detail = texture_node(bark_mat, textures / "T_Beech_Bark_Detail.png", True, (-680, -630))
    links.new(scale.outputs[0], detail.inputs[0])
    pbr = nodes.get("Principled BSDF")
    split = nodes.new("ShaderNodeSeparateColor")
    links.new(detail.outputs["Color"], split.inputs[0])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.30
    bump.inputs["Distance"].default_value = 0.003
    links.new(split.outputs["Red"], bump.inputs["Height"])
    links.new(pbr.inputs["Normal"].links[0].from_socket, bump.inputs["Normal"])
    links.new(bump.outputs[0], pbr.inputs["Normal"])
    mat["Ground"] = material_pbr("Tree laboratory ground", "Lab_Ground", lab_textures, 0.55)
    return mat
