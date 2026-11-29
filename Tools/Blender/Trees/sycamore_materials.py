"""Generate original sycamore PBR fields without photographic albedo."""

from functools import partial
import math

import numpy as np

from beech_materials import hdrp_mask, noise
from oak_materials import material_pbr, normal_from_height, png, texture_node
from oak_review import base_material


LEAF_LIMITS = (-0.67, 0.67, -0.15, 1.18)
SHOOT_LIMITS = (-0.60, 0.60, -0.15, 1.30)
CENTER = (0.004, 0.345)
PALETTE = np.array(((0.329, 0.453, 0.182), (0.398, 0.518, 0.226),
                    (0.291, 0.404, 0.172), (0.363, 0.452, 0.195)), dtype=np.float32)
LOBES = ((-0.49, 0.18), (-0.55, 0.72), (0.008, 1.035), (0.55, 0.72), (0.49, 0.178))
SOLIDS = {
    "MaplePetiole": ((0.145, 0.097, 0.048), 0.68),
    "MapleBud": ((0.184, 0.240, 0.071), 0.55),
    "MapleFlower": ((0.51, 0.54, 0.176), 0.73),
    "MapleAnther": ((0.45, 0.29, 0.084), 0.71),
    "MapleSamara": ((0.267, 0.338, 0.109), 0.64),
    "MapleDryFruit": ((0.347, 0.205, 0.071), 0.76),
    "MapleDryVein": ((0.177, 0.100, 0.047), 0.68),
    "MapleWood": ((0.38, 0.229, 0.120), 0.79),
    "MapleMoss": ((0.135, 0.169, 0.045), 0.83),
    "MapleMossTip": ((0.227, 0.272, 0.063), 0.80),
    "MapleLichen": ((0.195, 0.212, 0.161), 0.82),
    "MapleLichenRim": ((0.235, 0.249, 0.193), 0.86),
    "MapleFungus": ((0.204, 0.132, 0.085), 0.82),
    "MapleFungusRim": ((0.432, 0.334, 0.215), 0.84),
    "MapleScree": ((0.19, 0.182, 0.161), 0.84),
}


def blade_outline(variant, serrations=False):
    right = [(0, 0), (0.15, -0.052), (0.32, -0.030), (0.445, 0.068), (0.49, 0.178),
             (0.35, 0.258), (0.294, 0.320), (0.425, 0.437), (0.523, 0.575), (0.55, 0.72),
             (0.406, 0.685), (0.292, 0.604), (0.208, 0.542), (0.16, 0.632), (0.17, 0.750),
             (0.112, 0.875), (0.008, 1.035)]
    shape = right + [(-x * (0.973 + 0.052 * math.sin(y * 4.3)), y + 0.021 * x) for x, y in reversed(right[1:-1])]
    points = []
    breadth = (1.0, 0.948, 1.068, 0.972)[variant]
    for x, y in shape:
        sway = 0.025 * math.sin(4.5 * y + variant * 2.1) * y
        depth = 0.04 * math.sin(5.2 * abs(x) + variant * 1.17) * math.sin(math.pi * max(0, y))
        points.append((x * breadth + sway, y + depth))
    if not serrations:
        return points
    result = []
    for i, ((x, y), (nx, ny)) in enumerate(zip(points, points[1:] + points[:1])):
        result.append((x, y))
        span = math.hypot(nx - x, ny - y)
        count = max(1, round(span / 0.063))
        for index in range(count):
            t = (index + 0.72) / count
            tooth = 0.009 + 0.006 * math.sin(i * 2.18 + index + variant)
            result.append((x + (nx - x) * t + (ny - y) * tooth / span,
                           y + (ny - y) * t - (nx - x) * tooth / span))
    return result


def atlas_uv(x, y, cell):
    xmin, xmax, ymin, ymax = LEAF_LIMITS if cell < 4 else SHOOT_LIMITS
    return (cell % 4 + (x - xmin) / (xmax - xmin)) / 4, (cell // 4 + (y - ymin) / (ymax - ymin)) / 2


def shoot_layout(cell):
    for node, distance in enumerate((0.17, 0.39, 0.62, 0.79)):
        for side in (-1, 1):
            phase = (cell - 4) * 1.83 + node * 1.29 + side * 0.58
            yield (side * (0.112 - 0.011 * node), distance + 0.011 * math.cos(phase),
                   side * (1.18 - 0.19 * node + 0.19 * math.sin(phase)),
                   0.34 - 0.026 * node + 0.035 * math.sin(phase), (cell + node + side) % 4)


def segment(x, y, start, end):
    vx, vy = end[0] - start[0], end[1] - start[1]
    t = np.clip(((x - start[0]) * vx + (y - start[1]) * vy) / (vx * vx + vy * vy), 0, 1)
    return (x - start[0] - t * vx) ** 2 + (y - start[1] - t * vy) ** 2, t


def fields(x, y, variant):
    boundary = blade_outline(variant, True)
    inside = np.zeros(x.shape, dtype=np.bool_)
    for (a, b), (c, d) in zip(boundary, boundary[1:] + boundary[:1]):
        if abs(b - d) > 0.000001:
            inside ^= ((y > b) != (y > d)) & (x < (c - a) * (y - b) / (d - b) + a)
    veins = np.zeros(x.shape, dtype=np.float32)
    venules = np.zeros_like(veins)
    for lobe, tip in enumerate(LOBES):
        distance, t = segment(x, y, (0, -0.012), tip)
        width = (0.007 if lobe == 2 else 0.0053) * (1 - 0.67 * t)
        veins = np.maximum(veins, np.exp(-distance / width ** 2) * (1 - 0.34 * t))
        for i in range(3 if lobe in (0, 4) else 6):
            s = 0.21 + i * 0.113
            p = (tip[0] * s, tip[1] * s)
            for side in (-1, 1):
                q = (p[0] + 0.29 * side * (1.06 - s) + tip[0] * 0.19,
                     p[1] + 0.19 * (1.0 - s) - 0.105 * side * tip[0])
                distance, t = segment(x, y, p, q)
                venules = np.maximum(venules, np.exp(-distance / (0.0027 - 0.0017 * t) ** 2) * (1 - 0.79 * t))
    cloudy = (np.sin(25 * x + 8 * y) * np.sin(21 * y - 4 * x)
              + 0.73 * np.sin(46 * x - 37 * y) * np.sin(49 * y + 3 * x))
    cells = np.sin(157 * x + 22 * y) * np.cos(199 * y + 26 * x)
    micro = np.cos(543 * y + 310 * x) * np.cos(421 * x - 88 * y)
    scars = np.clip((cloudy + 0.7 * cells + 0.35 * micro - 1.90) * 0.43, 0, 0.5)
    if variant == 3:
        for cx, cy, radius in ((-0.235, 0.478, 0.020), (-0.187, 0.401, 0.010), (0.402, 0.570, 0.013)):
            d = ((x - cx) ** 2 + 1.42 * (y - cy) ** 2) ** 0.5
            inside &= d > radius * (0.76 + 0.10 * np.sin(211 * y))
            scars = np.maximum(scars, np.exp(-((d - radius) / 0.008) ** 2))
    hue = 0.023 * cloudy + 0.014 * cells + 0.005 * micro + 0.091 * veins + 0.061 * venules
    color = PALETTE[variant] + hue[..., None] * np.array((1.08, 1.0, 0.58), dtype=np.float32)
    color += scars[..., None] * np.array((0.037, -0.074, -0.025), dtype=np.float32)
    height = 0.46 + 0.085 * cloudy + 0.036 * cells + 0.018 * micro + 0.23 * veins + 0.14 * venules
    smooth = np.clip(0.349 + 0.041 * cloudy - 0.074 * veins - 0.063 * scars, 0.14, 0.53)
    thickness = np.clip(0.22 + 0.53 * veins + 0.17 * venules + 0.062 * cloudy, 0, 1)
    return color, inside, height, smooth, thickness


def leaf_maps(textures):
    size = 512
    shape = (size * 2, size * 4)
    colors, normals, masks, layers = [np.empty((*shape, n), dtype=np.float32) for n in (4, 3, 4, 3)]
    for index in range(8):
        xmin, xmax, ymin, ymax = LEAF_LIMITS if index < 4 else SHOOT_LIMITS
        x, y = np.meshgrid(np.linspace(xmin, xmax, size, dtype=np.float32),
                           np.linspace(ymin, ymax, size, dtype=np.float32))
        if index < 4:
            base, cover, height, smooth, thickness = fields(x, y, index)
        else:
            cover = (np.abs(x - 0.012 * np.sin(y * 7)) < 0.006) & (0 < y) & (y < 0.99)
            base = np.broadcast_to(np.array((0.337, 0.379, 0.146)), (*x.shape, 3)).copy()
            height, smooth, thickness = [np.full(x.shape, n, dtype=np.float32) for n in (0.46, 0.36, 0.56)]
            for cx, cy, angle, scale, variety in shoot_layout(index):
                ca, sa = math.cos(angle), math.sin(angle)
                lx = ((x - cx) * ca - (y - cy) * sa) / scale
                ly = ((x - cx) * sa + (y - cy) * ca) / scale
                nearby = (np.abs(lx) < 0.67) & (ly > -0.13) & (ly < 1.14)
                painted, alpha, relief, gloss, tissue = fields(lx[nearby], ly[nearby], variety)
                selected = tuple(axis[alpha] for axis in np.nonzero(nearby))
                base[selected], height[selected] = painted[alpha], relief[alpha]
                smooth[selected], thickness[selected] = gloss[alpha], tissue[alpha]
                line, _ = segment(x, y, (0, cy - 0.036), (cx, cy))
                cover |= line < 0.0047 ** 2
                cover[selected] = True
            fringe = cover.copy()
            for _ in range(5):
                for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                    neighbor = np.roll(fringe, (dy, dx), axis=(0, 1))
                    new = neighbor & ~fringe
                    base[new] = np.roll(base, (dy, dx), axis=(0, 1))[new]
                    fringe |= neighbor
        u, v = index % 4 * size, index // 4 * size
        region = np.s_[v:v + size, u:u + size]
        colors[region] = np.dstack((base, cover))
        normals[region] = normal_from_height(height, 1.75 if index < 4 else 0.38)
        masks[region] = hdrp_mask(np.full_like(height, 0.98), np.ones_like(height), smooth)
        layers[region] = np.dstack((thickness, 0.4 + 0.30 * y.clip(0, 1), 1.0 - thickness * 0.81))
    for label, pixels in (("BaseColor", colors), ("Normal", normals), ("Mask", masks), ("Thickness", layers)):
        png(textures / f"T_Sycamore_Leaf_{label}.png", pixels)


def plates(size, rng):
    f = np.arange(size, dtype=np.float32) / size
    ux = f[None, :] * 9 + 0.42 * noise(size, 17, 16, rng) + 0.19 * noise(size, 39, 33, rng)
    vy = f[:, None] * 8 + 0.57 * noise(size, 12, 19, rng) + 0.16 * noise(size, 41, 43, rng)
    u0, v0 = np.floor(ux).astype(np.int32), np.floor(vy).astype(np.int32)
    seed_u = rng.uniform(0.13, 0.87, (8, 9)).astype(np.float32)
    seed_v = rng.uniform(0.10, 0.90, (8, 9)).astype(np.float32)
    labels = rng.uniform(-1, 1, (8, 9)).astype(np.float32)
    closest, second, chosen = [np.full(ux.shape, x, dtype=np.float32) for x in (99, 99, 0)]
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            u, v = (u0 + dx) % 9, (v0 + dy) % 8
            d = (ux - u0 - dx - seed_u[v, u]) ** 2 + (vy - v0 - dy - seed_v[v, u]) ** 2
            replaces = d < closest
            second = np.where(replaces, closest, np.minimum(second, d))
            closest = np.minimum(closest, d)
            chosen = np.where(replaces, labels[v, u], chosen)
    return np.sqrt(second) - np.sqrt(closest), chosen


def bark_maps(textures, source, young):
    size = 1024 if young else 2048
    rng = np.random.default_rng(10417 if young else 81579)
    layer = partial(noise, size, rng=rng)
    broad = layer(4, 4) * 0.69 + layer(12, 9) * 0.36
    reed = layer(63, 16) * 0.74 + layer(161, 33) * 0.26
    torn = layer(34, 41) * 0.51 + layer(112, 121) * 0.36
    pores = layer(339, 248) * 0.54 + layer(599, 561) * 0.28 + layer(991, 619) * 0.16
    lenticel = np.zeros((size, size), dtype=np.float32)
    for _ in range(245 if young else 660):
        cx, cy = rng.random(2)
        width = rng.uniform(0.0012, 0.008)
        ix = np.arange(int((cx - width * 2.8) * size), int((cx + width * 2.8) * size) + 1)
        iy = np.arange(int((cy - 0.006) * size), int((cy + 0.006) * size) + 1)
        x = (ix[None, :] / size - cx) / width
        y = (iy[:, None] / size - cy - 0.0010 * x) / rng.uniform(0.00039, 0.0016)
        region = np.ix_(iy % size, ix % size)
        lenticel[region] = np.maximum(lenticel[region], np.exp(-x*x - y*y) * rng.uniform(0.36, 0.79))
    edge, tint = plates(size, rng)
    splits = np.clip((reed * 0.66 + torn * 0.51 - 0.25) * 1.85, 0, 0.73)
    crack = (1 - np.clip((edge + torn * 0.071) * 40, 0, 1)) * np.clip(0.41 + broad + torn * 0.64 + tint * 0.31, 0, 1)
    flake = np.clip((edge + torn * 0.17) * 10, 0, 1) * np.clip(0.45 + tint * 0.39 + broad * 0.77, 0, 1)
    exposed = np.clip((tint * 0.68 + broad * 0.71 + torn * 0.54 - 0.39) * 2.9, 0, 0.88) * flake
    film = np.clip((broad - 0.19 + torn * 0.55 + reed * 0.23) * 2.10, 0, 0.78)
    if young:
        crack *= 0.14
        exposed *= 0.18
        flake *= 0.16
    base = (0.454 if young else 0.391) + broad * 0.069 + reed * 0.048 + torn * 0.091 + pores * 0.047
    base += tint * (0.008 if young else 0.012) - crack * 0.115 - lenticel * 0.110 - splits * 0.043
    colors = np.stack((base + exposed * 0.136 - film * 0.035, base - 0.014 + exposed * 0.088 - film * 0.010,
                       base - 0.043 + exposed * 0.042 - film * 0.031), axis=-1)
    height = 0.45 + 0.19 * flake + 0.165 * torn + 0.093 * reed + 0.11 * pores - 0.18 * crack - 0.067 * lenticel - 0.058 * splits
    height -= 0.10 * exposed
    ao = np.clip(0.99 - 0.40 * crack - 0.15 * lenticel - 0.14 * np.maximum(0, -torn), 0.44, 1)
    gloss = np.clip(0.245 + 0.069 * reed + 0.071 * exposed - 0.11 * crack + (0.075 if young else 0), 0.12, 0.47)
    label = "T_Sycamore_Young" if young else "T_Sycamore_Bark"
    png(textures / f"{label}_BaseColor.png", colors)
    png(textures / f"{label}_Normal.png", normal_from_height(height, 3.5 if young else 8.5))
    png(textures / f"{label}_Mask.png", hdrp_mask(ao, 0.78 + 0.16 * flake, gloss))
    if not young:
        png(source / f"{label}_Height.png", height[..., None])
        png(source / f"{label}_Layers.png", np.dstack((film, exposed, 0.52 + broad * 0.21 - flake * 0.16)))


def build_maps(textures, source):
    textures.mkdir(parents=True)
    source.mkdir()
    print("Generating original sycamore PBR bark, young wood and foliage atlas", flush=True)
    bark_maps(textures, source, False)
    bark_maps(textures, source, True)
    leaf_maps(textures)


def leaf_material(label, textures, dry=False):
    material = material_pbr(label, "Sycamore_Leaf", textures, normal_scale=0.47)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Specular IOR Level"].default_value = 0.27
    diffuse = next(n for n in nodes if n.label == "T_Sycamore_Leaf_BaseColor")
    geometry = nodes.new("ShaderNodeNewGeometry")
    sides = nodes.new("ShaderNodeMixRGB")
    sides.blend_type = "MULTIPLY"
    sides.inputs[2].default_value = (1.50, 1.48, 1.88, 1)
    links.new(geometry.outputs["Backfacing"], sides.inputs[0])
    links.new(diffuse.outputs["Color"], sides.inputs[1])
    links.new(sides.outputs[0], bsdf.inputs["Base Color"])
    natural = bsdf.outputs[0]
    if dry:
        stain = nodes.new("ShaderNodeMixRGB")
        stain.blend_type = "MULTIPLY"
        stain.inputs[0].default_value = 1.0
        stain.inputs[2].default_value = (2.33, 0.69, 0.32, 1.0)
        links.new(sides.outputs[0], stain.inputs[1])
        links.new(stain.outputs[0], bsdf.inputs["Base Color"])
    else:
        thickness = texture_node(material, textures / "T_Sycamore_Leaf_Thickness.png", True, (-650, -770))
        rgb = nodes.new("ShaderNodeSeparateColor")
        links.new(thickness.outputs["Color"], rgb.inputs[0])
        leak = nodes.new("ShaderNodeMath")
        leak.operation = "MULTIPLY_ADD"
        leak.inputs[1].default_value = -0.28
        leak.inputs[2].default_value = 0.31
        links.new(rgb.outputs["Red"], leak.inputs[0])
        translucent = nodes.new("ShaderNodeBsdfTranslucent")
        links.new(diffuse.outputs["Color"], translucent.inputs["Color"])
        blend = nodes.new("ShaderNodeMixShader")
        links.new(leak.outputs[0], blend.inputs[0])
        links.new(bsdf.outputs[0], blend.inputs[1])
        links.new(translucent.outputs[0], blend.inputs[2])
        natural = blend.outputs[0]
    clip = nodes.new("ShaderNodeMath")
    clip.operation = "GREATER_THAN"
    clip.inputs[1].default_value = 0.42
    links.new(diffuse.outputs["Alpha"], clip.inputs[0])
    clear = nodes.new("ShaderNodeBsdfTransparent")
    output = nodes.new("ShaderNodeMixShader")
    links.new(clip.outputs[0], output.inputs[0])
    links.new(clear.outputs[0], output.inputs[1])
    links.new(natural, output.inputs[2])
    links.new(output.outputs[0], nodes.get("Material Output").inputs["Surface"])
    material.diffuse_color = (0.23, 0.31, 0.12, 1)
    return material


def load_materials(textures, shared):
    result = {name: base_material(name, color, roughness) for name, (color, roughness) in SOLIDS.items()}
    result["MapleBark"] = material_pbr("MapleBark", "Sycamore_Bark", textures, 0.96)
    result["MapleYoung"] = material_pbr("MapleYoung", "Sycamore_Young", textures, 0.73)
    result["MapleLeaf"] = leaf_material("MapleLeaf", textures)
    result["MapleLitter"] = leaf_material("MapleLitter", textures, dry=True)
    result["ReviewGround"] = material_pbr("ReviewGround", "Lab_Ground", shared, 0.63)
    return result
