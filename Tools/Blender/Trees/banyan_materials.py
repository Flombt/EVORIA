"""Original bark, leaf, fig and foliage-LOD maps (no photograph pixels)."""

import math
import struct
import zlib

import bpy
import numpy as np


PREFIX = "T_Banyan_"


def grid(size):
    a = (np.arange(size, dtype=np.float32) + .5) / size
    return np.meshgrid(a, a)


def ease(x, a=0., b=1.):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def noise(x, y, sx, sy, rng):
    lattice = rng.random((sy, sx), dtype=np.float32)
    ax, ay = (x * sx) % sx, (y * sy) % sy
    ix, iy = ax.astype(np.intp), ay.astype(np.intp)
    tx, ty = ease(ax - ix), ease(ay - iy)
    nx, ny = (ix + 1) % sx, (iy + 1) % sy
    a = lattice[iy, ix] * (1 - tx) + tx * lattice[iy, nx]
    b = lattice[ny, ix] * (1 - tx) + tx * lattice[ny, nx]
    return a * (1 - ty) + b * ty


def normal(height, width, length, tiled=False):
    if tiled:
        dx = (np.roll(height, -1, 1) - np.roll(height, 1, 1)) * (height.shape[1] / (2 * width))
        dy = (np.roll(height, -1, 0) - np.roll(height, 1, 0)) * (height.shape[0] / (2 * length))
    else:
        dy, dx = np.gradient(height, length / height.shape[0], width / height.shape[1])
    magnitude = np.sqrt(1 + dx**2 + dy**2)
    return .5 + .5 * np.stack((-dx / magnitude, -dy / magnitude, 1 / magnitude), -1)


def rgb(gray, color):
    return gray[..., None] * np.asarray(color, dtype=np.float32)


def color_space(linear):
    return np.where(linear <= .0031308, 12.92 * linear, 1.055 * np.maximum(linear, 0)**(1 / 2.4) - .055)


def mask(smoothness, occlusion, detail):
    return np.stack((np.zeros_like(occlusion), occlusion, np.broadcast_to(detail, occlusion.shape), smoothness), -1)


def save_png(path, data, depth=8):
    channels = 1 if data.ndim == 2 else data.shape[2]
    maximum = (1 << depth) - 1
    pixels = np.rint(np.clip(data, 0, 1) * maximum).astype(np.uint8 if depth == 8 else '>u2')
    # Images are generated in UV order, with the first row at the bottom.
    lines = b''.join(b'\x00' + row.tobytes() for row in pixels[::-1])

    def chunk(tag, content):
        return struct.pack('>I', len(content)) + tag + content + struct.pack('>I', zlib.crc32(tag + content))

    header = struct.pack('>2I5B', data.shape[1], data.shape[0], depth, {1: 0, 3: 2, 4: 6}[channels], 0, 0, 0)
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header) + chunk(b'IDAT', zlib.compress(lines, 4)) + chunk(b'IEND', b''))


def save_set(target, material, maps):
    for key, data in maps.items():
        save_png(target / f"{PREFIX}{material}_{key}.png", data)


def bark_maps(target, sources, seed, size=2048):
    x, y = grid(size)
    rng = np.random.default_rng(seed)
    n = lambda a, b: noise(x, y, a, b, rng)
    broad = n(4, 4) * .53 + n(9, 7) * .29 + n(17, 12) * .18
    speckle = n(163, 213) * .54 + n(447, 525) * .46
    distortion = n(13, 8)
    checks = noise(x + distortion * .011, y, 83, 12, rng)
    faint = ease(checks, .66, .95) * ease(n(25, 16), .48, .83)
    flake_field = n(31, 25) * .64 + n(82, 61) * .24 + n(195, 167) * .12
    flakes = ease(flake_field, .51, .70)
    flake_edge = ease(flake_field, .52, .56) * (1 - ease(flake_field, .56, .63))
    lichen_field = n(7, 8) * .66 + n(39, 31) * .21 + n(183, 151) * .13
    lichen = ease(lichen_field, .61, .76) * (.51 + .49 * n(59, 43))
    freckles = ease(speckle, .72, .94)
    lenticels = ease(noise(x + .004 * distortion, y + .0018 * distortion, 43, 124, rng), .77, .945) * ease(n(14, 14), .45, .8)
    pigment = .064 + broad * .080 + flakes * .034 - faint * .036 - freckles * .028 - lenticels * .035
    color = rgb(pigment, (1.15, .985, .818)) + rgb(lichen * .071, (.94, 1.04, .68))
    color -= rgb(flake_edge * .015, (1., .89, .79))
    height = (broad - .5) * .0061 + flakes * .00155 - faint * .0027 + (speckle - .5) * .00075 - lenticels * .00092
    occlusion = 1 - faint * .19 - flake_edge * .085 - freckles * .06
    save_set(target, "Bark", {"BaseColor": color_space(color), "Normal": normal(height, 1., 1., tiled=True),
                              "Mask": mask(.27 + .13 * broad - .11 * lichen, occlusion, .29 + .63 * lichen)})
    # Signed displacement range is ±9 mm per cycle of the UV pattern.
    save_png(sources / f"{PREFIX}Bark_Height.png", .5 + height / .018, 16)


def leaf_width(t, variant):
    t = np.clip(t, 0, 1)
    rounded = (0.57, 0.65, .55, .58, .53)[variant]
    fullness = (1.19, 1.03, 1.25, 1.09, 1.19)[variant]
    return np.maximum(0, np.sin(math.pi * t)) ** rounded * (fullness - (2 * fullness - 2) * t)


def leaf_tile(size, variant, width, length, underside, rng, dry=False, juvenile=False):
    x, y = grid(size)
    u = (x - .5) / .385
    t = (y - .082) / .836
    along = np.clip(t, 0, 1)
    waviness = .019 * np.sin(t * 8.5 - variant) + .017 * np.sin(t * 17.4 + variant * 1.5)
    u = u - waviness
    across = np.abs(u)
    mid = np.exp(-((u + .013 * np.sin(along * math.pi)) / (.038 - .029 * along)) ** 2)
    sides = np.zeros_like(t)
    ribs = np.zeros_like(t)
    for k, start in enumerate((.018, .043, .164, .30, .425, .55, .67, .77, .86)):
        offset = np.where(u < 0, .014 * np.cos(k + variant * .87), 0)
        bend = (.44 if k < 2 else .20 - .009 * k) * across ** .91 + .048 * across**4
        fade = 1 - ease(across, (.72 if k < 2 else .79) * leaf_width(along, variant), leaf_width(along, variant) + .025)
        band = k < (8 if variant == 1 else 9)
        s = (t - (start + bend + offset)) / (.0078 - .00055 * k)
        sides = np.maximum(sides, np.exp(-s * s) * fade * (.94 - .052 * k) * band)
        ribs = np.maximum(ribs, np.exp(-s * s * .087) * fade * (.8 - .035 * k))
    fine = noise(x, y, 77, 66, rng)
    reticulum = (1 - ease(np.abs(fine - .49), .023, .114)) * .63 + noise(x, y, 131, 149, rng) * .37
    mottle = noise(x, y, 8, 10, rng) * .59 + noise(x, y, 39, 37, rng) * .41
    margin = ease(across / np.maximum(.15, leaf_width(along, variant)), .79, 1.10)
    pores = ease(noise(x, y, 179, 203, rng), .73, .96)
    if dry:
        base = (.122, .055, .021)
        vein_color = (.051, .038, .011)
    elif underside:
        base = (.096, .166, .055)
        vein_color = (.133, .164, .093)
    elif juvenile:
        base = (.151, .131, .045)
        vein_color = (.094, .091, .024)
    else:
        base = ((.092, .157, .031), (.051, .116, .020), (.049, .119, .022), (.061, .122, .025), (.040, .098, .018))[variant]
        vein_color = (.105, .122, .038)
    vein_amount = (.58 if underside else .49) * sides + (.92 if underside else .81) * mid
    diffuse = rgb(.83 + mottle * .31 + reticulum * .07 - margin * .11, base) + rgb(vein_amount, vein_color)
    diffuse += rgb(pores * .022, (.92, .92, .65))
    lesion = ease(noise(x, y, 37, 25, rng), .874, .975) * ease(margin, .18, .82)
    diffuse = diffuse * (1 - lesion[..., None] * .75) + rgb(lesion * .062, (1.06, .74, .35))
    height = .00019 * mid + (.00020 if underside else -.00011) * sides + .00014 * ribs + .000072 * reticulum
    n = normal(height, width / .77, length / .836)
    sm = (.28 if dry else .36 if underside else .59) + mottle * .12 - (sides + margin) * .072
    thickness = np.stack((.27 + .34 * mid + .17 * sides + mottle * .064,
                          .33 + ribs * .39, .19 + lesion * .68 + margin * .13), -1)
    return color_space(diffuse), n, mask(sm, .93 + mottle * .064 - ribs * .05, 1.), thickness


def leaf_atlas(target, leaves, seed):
    rng = np.random.default_rng(seed + 2)
    size = 512
    atlas = [np.zeros((size * 4, size * 4, n), dtype=np.float32) for n in (3, 3, 4, 3)]
    for index in range(16):
        variant = index % 8 if index % 8 < 5 else 2
        length, width, _ = leaves[variant]
        maps = leaf_tile(size, variant, width, length, index >= 8, rng, dry=index in (6, 14), juvenile=index % 8 == 7)
        u, v = (index % 4) * size, (index // 4) * size
        for whole, tile in zip(atlas, maps):
            whole[v:v + size, u:u + size] = tile
    save_set(target, "Leaf", dict(zip(("BaseColor", "Normal", "Mask", "Thickness"), atlas)))
    return atlas


def sprig_atlas(target, leaves, leaf, seed):
    """Project overlapping species leaf silhouettes into a small, padded atlas."""
    rng = np.random.default_rng(seed + 3)
    size = 256
    x, y = grid(size)
    base = np.zeros((size * 2, size * 4, 4), dtype=np.float32)
    maps = [np.zeros((size * 2, size * 4, n), dtype=np.float32) for n in (3, 4, 3)]
    for index in range(8):
        color = np.broadcast_to((.30, .41, .15, 0.), (size, size, 4)).copy()
        tex = [np.broadcast_to(initial, (size, size, len(initial))).copy()
               for initial in ((.5, .5, 1.), (0, 1, 0, .45), (.36, .6, .27))]
        for j in range(9):
            variant = (j + index) % 5
            side = -1 if (j + index) % 2 else 1
            origin_y = .10 + .080 * j
            theta = side * rng.uniform(.33, 1.28) if j < 8 else rng.uniform(-.29, .29)
            ct, st = math.cos(theta), math.sin(theta)
            radius = rng.uniform(.89, 1.23)
            base_x = .5 + side * (.036 + .021 * radius) + .019 * math.sin(j * .67 + index)
            length, width, _ = leaves[variant]
            u = ((x - base_x) * ct - (y - origin_y) * st) / (width * 2.18 * radius)
            t = ((x - base_x) * st + (y - origin_y) * ct) / (length * 2.03 * radius)
            warp = .019 * np.sin(t * 8.5 - variant) + .017 * np.sin(t * 17.4 + variant * 1.5)
            edge = np.minimum(np.minimum(t, 1 - t), (leaf_width(t, variant) - np.abs(u - warp)) * .49)
            alpha = ease(edge, -.008, .012)
            px = np.intp(np.clip((.5 + u * .385) * 512, 0, 511)) + (variant % 4) * 512
            py = np.intp(np.clip((.082 + t * .836) * 512, 0, 511)) + (variant // 4) * 512
            silhouette = alpha > .005
            # Keep leaf color in transparent pixels near the contour for filtered mips.
            border = (edge > -.046) & (color[..., 3] < .005)
            color[silhouette | border, :3] = leaf[0][py[silhouette | border], px[silhouette | border]]
            color[..., 3] = np.maximum(color[..., 3], alpha)
            for out, src in zip(tex, leaf[1:]):
                out[silhouette] = src[py[silhouette], px[silhouette]]
        row, col = divmod(index, 4)
        roi = (slice(row * size, (row + 1) * size), slice(col * size, (col + 1) * size))
        base[roi] = color
        for out, tile in zip(maps, tex):
            out[roi] = tile
    save_set(target, "Sprig", dict(zip(("BaseColor", "Normal", "Mask", "Thickness"), [base, *maps])))


def fig_maps(target, seed):
    rng = np.random.default_rng(seed + 4)
    x, y = grid(512)
    blotch = noise(x, y, 8, 6, rng) * .66 + noise(x, y, 29, 37, rng) * .34
    lenticels = ease(noise(x, y, 95, 63, rng), .74, .94)
    stem = ease(y, .24, 0.) * .85
    eye = ease(y, .913, .996)
    red = rgb(.64 + blotch * .55, (.215, .043, .016)) + rgb(lenticels * .17, (.81, .59, .24))
    red = red * (1 - stem[..., None]) + rgb(stem, (.143, .11, .049))
    red *= 1 - .68 * eye[..., None]
    save_set(target, "Fig", {"BaseColor": color_space(red), "Normal": normal(lenticels * .00014, .060, .020, tiled=True),
                             "Mask": mask(.39 + blotch * .14, .96 - eye * .19, .46)})


def make_textures(runtime, source, profile):
    runtime.mkdir(parents=True)
    source.mkdir(parents=True)
    print("Banyan: generating original PBR maps", flush=True)
    bark_maps(runtime, source, profile["seed"])
    atlas = leaf_atlas(runtime, profile["leaves"], profile["seed"])
    sprig_atlas(runtime, profile["leaves"], atlas, profile["seed"])
    fig_maps(runtime, profile["seed"])


def material(name, stem, directory, *, tint=(1., 1., 1.), foliage=False, clip=False, two_surfaces=False):
    result = bpy.data.materials.new("M_Banyan_" + name)
    result.use_nodes = True
    nodes = result.node_tree.nodes
    link = result.node_tree.links.new
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["IOR"].default_value = 1.42 if foliage else 1.47
    bsdf.inputs["Specular IOR Level"].default_value = .34 if foliage else .27
    uv = nodes.new("ShaderNodeUVMap")
    uv.uv_map = "SurfaceUV"
    coordinates = uv.outputs["UV"]
    if two_surfaces:
        facing = nodes.new("ShaderNodeNewGeometry")
        shift = nodes.new("ShaderNodeVectorMath")
        shift.operation = "SCALE"
        shift.inputs[0].default_value = (0, .5, 0)
        link(facing.outputs["Backfacing"], shift.inputs["Scale"])
        add = nodes.new("ShaderNodeVectorMath")
        add.operation = "ADD"
        link(coordinates, add.inputs[0])
        link(shift.outputs[0], add.inputs[1])
        coordinates = add.outputs[0]

    def tex(key, linear=False):
        node = nodes.new("ShaderNodeTexImage")
        node.label = key
        node.image = bpy.data.images.load(str(directory / f"{PREFIX}{stem}_{key}.png"), check_existing=True)
        if linear:
            node.image.colorspace_settings.name = "Non-Color"
        link(coordinates, node.inputs["Vector"])
        return node

    color = tex("BaseColor")
    multiplied = nodes.new("ShaderNodeMixRGB")
    multiplied.blend_type = 'MULTIPLY'
    multiplied.inputs[0].default_value = 1.
    multiplied.inputs[2].default_value = (*tint, 1.)
    link(color.outputs["Color"], multiplied.inputs[1])
    link(multiplied.outputs[0], bsdf.inputs["Base Color"])
    if clip:
        link(color.outputs["Alpha"], bsdf.inputs["Alpha"])
    smooth = tex("Mask", True)
    invert = nodes.new("ShaderNodeMath")
    invert.operation = "SUBTRACT"
    invert.inputs[0].default_value = 1.
    link(smooth.outputs["Alpha"], invert.inputs[1])
    link(invert.outputs[0], bsdf.inputs["Roughness"])
    normal_node = nodes.new("ShaderNodeNormalMap")
    normal_node.uv_map = "SurfaceUV"
    normal_node.inputs["Strength"].default_value = .79 if foliage else .68
    link(tex("Normal", True).outputs[0], normal_node.inputs["Color"])
    link(normal_node.outputs[0], bsdf.inputs["Normal"])
    if foliage and not clip:
        trans = nodes.new("ShaderNodeBsdfTranslucent")
        link(multiplied.outputs[0], trans.inputs["Color"])
        mix = nodes.new("ShaderNodeMixShader")
        mix.inputs[0].default_value = .18
        link(bsdf.outputs[0], mix.inputs[1])
        link(trans.outputs[0], mix.inputs[2])
        link(mix.outputs[0], nodes.get("Material Output").inputs["Surface"])
    return result


def materials(path):
    return {
        "bark": material("Bark", "Bark", path),
        "young": material("Aerial", "Bark", path, tint=(.88, .50, .29)),
        "twig": material("Twig", "Bark", path, tint=(.75, .77, .40)),
        "leaf": material("Leaf", "Leaf", path, foliage=True, two_surfaces=True),
        "study": material("LeafDetail", "Leaf", path, foliage=True),
        "sprig": material("Sprig", "Sprig", path, foliage=True, clip=True),
        "fig": material("Fig", "Fig", path),
        "immature": material("FigGreen", "Fig", path, tint=(.25, 2.64, .50)),
        "fern": material("Fern", "Leaf", path, foliage=True, tint=(.71, 1.02, .55)),
        "moss": material("Moss", "Leaf", path, foliage=True, tint=(.50, .52, .24)),
        "litter": material("Litter", "Leaf", path, foliage=True),
    }
