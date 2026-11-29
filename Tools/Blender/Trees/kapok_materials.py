"""Original Ceiba surface maps, forward-matched Blender PBR materials and paper-thin leaf lit."""

import struct
import zlib

import bpy
import numpy as np

from oak_review import base_material


def png(path, values):
    """Write RGB/RGBA/gray maps with V increasing upward and exact linear data values."""
    quantized = np.clip(np.rint(np.asarray(values) * 255), 0, 255).astype(np.uint8)
    if quantized.ndim == 2:
        quantized = quantized[:, :, None]
    height, width, channels = quantized.shape

    def chunk(label, payload):
        return struct.pack(">I", len(payload)) + label + payload + struct.pack(">I", zlib.crc32(label + payload))

    raw = b"".join(b"\x00" + row.tobytes() for row in quantized[::-1])
    header = struct.pack(">IIBBBBB", width, height, 8, {1: 0, 3: 2, 4: 6}[channels], 0, 0, 0)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(raw, 5)) + chunk(b"IEND", b""))


def grid(size):
    t = (np.arange(size, dtype=np.float32) + .5) / size
    return np.meshgrid(t, t)


def lattice(rng, nx, ny, u, v):
    values = rng.uniform(-1, 1, (ny, nx)).astype(np.float32)
    tx, ty = u * nx, v * ny
    i, j = np.floor(tx).astype(np.int32), np.floor(ty).astype(np.int32)
    dx, dy = tx - i, ty - j
    dx = dx**2 * (3 - 2 * dx)
    dy = dy**2 * (3 - 2 * dy)
    a = values[j % ny, i % nx] * (1 - dx) + values[j % ny, (i + 1) % nx] * dx
    b = values[(j + 1) % ny, i % nx] * (1 - dx) + values[(j + 1) % ny, (i + 1) % nx] * dx
    return a * (1 - dy) + b * dy


def normal_map(height, strength):
    x = (np.roll(height, 1, axis=1) - np.roll(height, -1, axis=1)) * strength
    y = (np.roll(height, 1, axis=0) - np.roll(height, -1, axis=0)) * strength
    factor = 1 / np.sqrt(1 + x*x + y*y)
    return .5 + .5 * np.stack((x * factor, y * factor, factor), axis=-1)


def mask(occlusion, smoothness):
    return np.stack((np.zeros_like(occlusion), occlusion, np.ones_like(occlusion), smoothness), axis=-1)


def bark_maps(textures, source, rng):
    u, v = grid(2048)
    n = lambda x, y, a=u, b=v: lattice(rng, x, y, a, b)
    large = n(4, 3)
    mid = n(14, 9)
    stains = n(21, 14, u + .024 * large, v + .013 * mid)
    running = n(56, 8, u + .014 * mid + .009 * large, v)
    grain = .51 * n(125, 19, u + .007 * stains, v) + .29 * n(245, 61) + .15 * n(470, 390)
    # Fine interrupted vertical splits and flatter transverse lenticels.
    fissure_warp = u + .008 * mid + .0042 * running
    fissures = np.maximum(0, np.cos(np.pi * 2 * (35 * fissure_warp + .11 * large))) ** 21
    fissures *= np.clip(n(28, 21) * 1.55 + .42, 0, 1) * np.clip(.64 + .55 * running, .05, 1)
    lenticels = np.maximum(0, .89 * n(157, 380) + .45 * n(72, 141) - .69)**1.52 * 2.55
    pores = np.clip((.70 * n(324, 407) + .46 * n(580, 672) - .62) * 2.4, 0, 1)
    wrinkles = np.clip(2.75 * (n(78, 28, u + .013 * large, v) + .49 * n(147, 47) - .43), 0, 1)
    freckles = np.clip((stains * .75 + .39 * mid + .25 * n(112, 101) - .07) * 1.54, 0, .9)
    dull_biofilm = np.clip((n(31, 29) + .44 * n(137, 102) - .63) * 1.65, 0, 1)
    dark = .094 * fissures + .124 * lenticels + .041 * pores
    value = .029 * large + .034 * mid + .028 * stains + .059 * running + .086 * grain + .049 * wrinkles - dark
    color = np.stack((.476 + value + .051 * freckles - .037 * dull_biofilm,
                      .445 + value + .028 * freckles + .011 * dull_biofilm,
                      .381 + 1.05 * value - .037 * freckles - .031 * dull_biofilm), axis=-1)
    height = .50 + .144 * running + .068 * mid + .109 * grain + .106 * wrinkles - .248 * fissures - .124 * lenticels - .066 * pores
    smooth = np.clip(.22 + .062 * large - .127 * fissures - .077 * grain - .035 * pores, .079, .37)
    ao = np.clip(.97 - .20 * fissures - .17 * lenticels - .065 * pores + .042 * grain, .66, 1)
    png(textures / "T_Kapok_Bark_BaseColor.png", color)
    png(textures / "T_Kapok_Bark_Normal.png", normal_map(height, 10.9))
    png(textures / "T_Kapok_Bark_Mask.png", mask(ao, smooth))
    png(source / "T_Kapok_Bark_Height.png", height)


def leaf_maps(textures, source, rng):
    u, v = grid(1024)
    x = 2 * u - 1
    d = np.abs(x)
    n = lambda a, b: lattice(rng, a, b, u, v)
    cellular = .029 * n(87, 122) + .016 * n(243, 190)
    broad = n(10, 19)
    midrib = np.exp(-d**2 * (4700 + 5600 * v)) * (.75 - .4 * v)
    guide = (v - d * (.105 + .13 * v) + .025 * d**2) * 13.3 + .07 * broad
    vein = np.maximum(0, np.cos(guide * np.pi * 2))**38 * (.78 - d * .58)
    vein *= np.clip(1.1 - v, 0, .82)
    network = np.maximum(0, n(71, 106) - .71) * .17
    vein_tint = .33 * midrib + .13 * vein + .068 * network
    gradient = .035 * (1 - d*d) + .043 * broad + cellular - .041 * (v**4)
    color = np.stack((.204 + .83 * gradient + 1.0 * vein_tint, .346 + gradient + .73 * vein_tint,
                      .097 + .71 * gradient + .39 * vein_tint), axis=-1)
    thickness = np.clip(.245 + .33 * midrib + .087 * vein + .10 * (1 - d) + .042 * broad, .14, .68)
    relief = .52 + .176 * midrib + .105 * vein + .39 * cellular + network
    png(textures / "T_Kapok_Leaf_BaseColor.png", color)
    png(textures / "T_Kapok_Leaf_Normal.png", normal_map(relief, 3.3))
    png(textures / "T_Kapok_Leaf_Mask.png", mask(.93 + .049 * broad, .38 + .052 * broad))
    png(textures / "T_Kapok_Leaf_Thickness.png",
        np.stack((thickness, .48 + .21 * broad, .29 + .16 * broad), axis=-1))
    png(source / "T_Kapok_Leaf_Height.png", relief)
    return color


ORGAN_SWATCHES = (
    (.79, .716, .617), (.65, .46, .219), (.293, .322, .152), (.324, .402, .176),
    (.294, .177, .100), (.726, .677, .581), (.201, .127, .085), (.409, .370, .211),
)


def organ_uv(index, u, v):
    return ((index % 4 + .065 + .87 * u) / 4, (index // 4 + .065 + .87 * v) / 2)


def accessory_maps(textures, rng):
    u, v = grid(1024)
    x, y = np.mod(u * 4, 1), np.mod(v * 2, 1)
    tile = np.floor(u * 4).astype(np.int32) + 4 * np.floor(v * 2).astype(np.int32)
    mottling = .085 * lattice(rng, 22, 22, x, y) + .038 * lattice(rng, 115, 90, x, y)
    ribs = lattice(rng, 65, 9, x, y)
    strand = .015 * np.sin(2 * np.pi * (37 * x + 1.5 * y + .31 * ribs))
    palette = np.array(ORGAN_SWATCHES, dtype=np.float32)
    amplitude = np.asarray((.34, .32, .75, .62, .87, .31, .43, .60))[tile]
    colors = palette[tile] + (mottling * amplitude + strand)[:, :, None]
    blush = np.maximum(0, .7 - y) * (tile == 0)
    colors += blush[:, :, None] * np.array((.023, -.09, -.044))
    relief = .49 + mottling * .45 + 2.9 * strand
    png(textures / "T_Kapok_Organ_BaseColor.png", colors)
    png(textures / "T_Kapok_Organ_Normal.png", normal_map(relief, 2.4))
    png(textures / "T_Kapok_Organ_Mask.png", mask(.95 + mottling * .20, .24 + mottling))

    n = lattice(rng, 28, 38, u, v) * .085 + lattice(rng, 151, 141, u, v) * .047
    moss = np.stack((.25 + n, .32 + n, .11 + n * .57), axis=-1)
    lichen = np.stack((.44 + n, .45 + n, .367 + n), axis=-1)
    assembly = np.where((u < .5)[:, :, None], moss, lichen)
    png(textures / "T_Kapok_Habitat_BaseColor.png", assembly)
    png(textures / "T_Kapok_Habitat_Normal.png", normal_map(.5 + n, 4.5))
    png(textures / "T_Kapok_Habitat_Mask.png", mask(.89 + n, .17 + n * .3))


def maps(textures, source, seed):
    rng = np.random.default_rng(seed)
    bark_maps(textures, source, rng)
    leaf = leaf_maps(textures, source, rng)
    accessory_maps(textures, rng)
    return leaf


def texture(material, path, linear=False):
    image = bpy.data.images.load(str(path.resolve()), check_existing=True)
    image.colorspace_settings.name = "Non-Color" if linear else "sRGB"
    node = material.node_tree.nodes.new("ShaderNodeTexImage")
    node.image = image
    node.label = path.stem
    return node


def surface(textures, label, abbr, roughness, normal_strength=1):
    material = base_material("Kapok_" + label, (.28, .31, .20), roughness)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes.get("Principled BSDF")
    color = texture(material, textures / f"T_Kapok_{abbr}_BaseColor.png")
    links.new(color.outputs["Color"], shader.inputs["Base Color"])
    normals = nodes.new("ShaderNodeNormalMap")
    normals.inputs["Strength"].default_value = normal_strength
    links.new(texture(material, textures / f"T_Kapok_{abbr}_Normal.png", True).outputs["Color"], normals.inputs["Color"])
    links.new(normals.outputs["Normal"], shader.inputs["Normal"])
    masked = texture(material, textures / f"T_Kapok_{abbr}_Mask.png", True)
    inverse = nodes.new("ShaderNodeMath")
    inverse.operation = "SUBTRACT"
    inverse.inputs[0].default_value = 1
    links.new(masked.outputs["Alpha"], inverse.inputs[1])
    links.new(inverse.outputs[0], shader.inputs["Roughness"])
    return material


def leaf_material(textures, card=False):
    material = (base_material("Kapok_LeafCard", (.16, .27, .075), .62) if card
                else surface(textures, "Leaf", "Leaf", .61, .82))
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes.get("Principled BSDF")
    color = (texture(material, textures / "T_Kapok_LeafCard_BaseColor.png") if card
             else next(node for node in nodes if node.label == "T_Kapok_Leaf_BaseColor"))
    face = nodes.new("ShaderNodeNewGeometry")
    under = nodes.new("ShaderNodeMixRGB")
    links.new(face.outputs["Backfacing"], under.inputs[0])
    links.new(color.outputs["Color"], under.inputs[1])
    tint = nodes.new("ShaderNodeMixRGB")
    tint.blend_type = "MULTIPLY"
    tint.inputs[0].default_value = 1
    tint.inputs[2].default_value = (.82, 1.02, 1.43, 1)
    links.new(color.outputs["Color"], tint.inputs[1])
    links.new(tint.outputs[0], under.inputs[2])
    links.new(under.outputs[0], shader.inputs["Base Color"])
    shader.inputs["IOR"].default_value = 1.43
    shader.inputs["Specular IOR Level"].default_value = .285
    if card:
        links.new(color.outputs["Alpha"], shader.inputs["Alpha"])
    translucent = nodes.new("ShaderNodeBsdfTranslucent")
    links.new(under.outputs[0], translucent.inputs["Color"])
    mix = nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = .23 if not card else .19
    if not card:
        thick = texture(material, textures / "T_Kapok_Leaf_Thickness.png", True)
        factor = nodes.new("ShaderNodeMapRange")
        links.new(thick.outputs["Color"], factor.inputs["Value"])
        factor.inputs["From Min"].default_value = .10
        factor.inputs["From Max"].default_value = .65
        factor.inputs["To Min"].default_value = .31
        factor.inputs["To Max"].default_value = .15
        links.new(factor.outputs["Result"], mix.inputs[0])
    links.new(shader.outputs[0], mix.inputs[1])
    links.new(translucent.outputs[0], mix.inputs[2])
    output = mix.outputs[0]
    if card:
        alpha = nodes.new("ShaderNodeMath")
        alpha.operation = "GREATER_THAN"
        alpha.inputs[1].default_value = .42
        links.new(color.outputs["Alpha"], alpha.inputs[0])
        cut = nodes.new("ShaderNodeMixShader")
        links.new(alpha.outputs[0], cut.inputs[0])
        links.new(nodes.new("ShaderNodeBsdfTransparent").outputs[0], cut.inputs[1])
        links.new(output, cut.inputs[2])
        output = cut.outputs[0]
        shader.inputs["Alpha"].default_value = 1
        links.remove(shader.inputs["Alpha"].links[0])
    links.new(output, nodes.get("Material Output").inputs["Surface"])
    return material
