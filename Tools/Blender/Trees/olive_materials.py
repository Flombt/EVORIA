"""Original procedural wood and leaf maps for the olive, in physical UV units."""

import numpy as np

from beech_materials import hdrp_mask, noise
from oak_materials import material_pbr, normal_from_height, png, texture_node


LEAVES = (
    ("MatureLanceolate", 0.063, 0.187, 0.12, 0.52),
    ("NarrowRecurved", 0.067, 0.148, 0.22, 0.56),
    ("ShortElliptic", 0.047, 0.228, 0.13, 0.48),
    ("YoungUpright", 0.052, 0.185, 0.24, 0.46),
    ("MatureTwisted", 0.073, 0.172, 0.34, 0.53),
)


def leaf_width(t, variant):
    _, _, ratio, _, peak = LEAVES[variant]
    # Narrow base, entire margins and an attenuated, slightly asymmetric tip.
    s = np.clip(t, 0, 1)
    arc = np.sin(np.pi * s ** (np.log(0.5) / np.log(peak)))
    return ratio * 0.5 * np.maximum(0, arc) ** 0.83


def leaf_uv(across, along, tile):
    size = 0.25
    return ((tile % 4) * size + size * (0.5 + 1.79 * across),
            (tile // 4) * size + size * (0.07 + 0.86 * along))


def wood_maps(textures, source, seed):
    size = 2048
    rng = np.random.default_rng(seed)
    u = np.arange(size, dtype=np.float32)[None, :] / size
    v = u.T
    large = noise(size, 6, 4, rng)
    flow = noise(size, 15, 5, rng)
    strips = noise(size, 33, 10, rng)
    cracks = noise(size, 71, 17, rng)
    grain = noise(size, 145, 34, rng)
    pores = noise(size, 270, 236, rng)
    splinters = noise(size, 389, 136, rng)
    pinholes = noise(size, 552, 482, rng)
    warp = u + 0.023 * large + 0.011 * flow + 0.006 * strips + 0.012 * np.sin(2 * np.pi * v + u * 4 * np.pi)
    groove_phase = 27 * warp + 0.16 * strips
    groove_distance = np.abs(groove_phase - np.rint(groove_phase))
    long_cracks = np.exp(-((groove_distance / (0.043 + 0.11 * np.maximum(0, large + 0.18))) ** 1.54))
    long_cracks *= np.clip(0.59 + flow * 1.16 + large * 0.32, 0.05, 1)
    short_phase = 42 * warp - v + strips * 1.12 + 0.22 * cracks
    shorts = np.exp(-((np.abs(short_phase - np.rint(short_phase)) * 13) ** 1.58))
    shorts *= np.clip(1.62 * flow + 0.82 * strips + cracks, 0, 0.83)
    cross = 12 * v + 2 * u + 0.88 * strips + 0.27 * cracks
    faults = np.exp(-((np.abs(cross - np.rint(cross)) * 19) ** 1.45)) * np.clip(0.66 * flow + 0.86 * strips + 0.14, 0, 0.71)
    laminae = 0.5 + 0.14 * large + 0.105 * flow + 0.094 * strips + 0.072 * cracks
    laminae += 0.053 * grain + 0.038 * pores + 0.032 * splinters + 0.023 * pinholes
    bark_height = np.clip(laminae - 0.37 * long_cracks - 0.23 * shorts - 0.21 * faults, 0, 1)
    wood_fibers = np.sin((91 * warp + 0.71 * flow + 0.49 * strips + 0.19 * cracks) * 2 * np.pi)
    dead_height = np.clip(0.50 + 0.20 * large + 0.10 * flow + 0.09 * grain + 0.027 * pores
                          + 0.061 * wood_fibers + 0.049 * splinters + 0.020 * pinholes - 0.21 * long_cracks, 0, 1)
    # Base color carries fiber and mineral deposits. AO is packed separately.
    bark_value = 0.072 * large + 0.046 * flow + 0.052 * strips + 0.046 * cracks
    bark_value += 0.032 * grain + 0.025 * pores + 0.028 * splinters + 0.020 * pinholes
    bark_value -= 0.149 * long_cracks + 0.094 * shorts + 0.075 * faults
    bark_value += 0.042 * np.clip(large + strips, 0, 1)
    bark_rgb = np.array((0.374, 0.345, 0.307), dtype=np.float32) + bark_value[..., None]
    patina = np.clip(large * 0.62 + flow * 0.49 + grain * 0.24 - 0.17, 0, 0.38)[..., None]
    bark_rgb += patina * np.array((0.079, 0.11, 0.101), dtype=np.float32)
    dead_value = 0.085 * large + 0.061 * flow + 0.037 * wood_fibers + 0.031 * grain
    dead_value += 0.029 * pores + 0.048 * splinters + 0.019 * pinholes - 0.21 * long_cracks
    dead_rgb = np.array((0.423, 0.387, 0.340), dtype=np.float32) + dead_value[..., None]
    for section, color, height, ao, smoothness in (
        ("Bark", bark_rgb, bark_height, np.clip(0.97 - 0.41 * long_cracks - 0.23 * shorts, 0.42, 1),
         np.clip(0.21 + grain * 0.048 + large * 0.052 - 0.092 * long_cracks, 0.10, 0.35)),
        ("Heartwood", dead_rgb, dead_height, np.clip(0.96 - 0.31 * long_cracks, 0.56, 1),
         np.clip(0.25 + grain * 0.035 - 0.12 * long_cracks, 0.11, 0.36)),
    ):
        name = f"T_Olive_{section}"
        png(textures / f"{name}_BaseColor.png", color)
        png(textures / f"{name}_Normal.png", normal_from_height(height, 49.0 if section == "Bark" else 30.0))
        png(textures / f"{name}_Mask.png", hdrp_mask(ao, np.ones_like(ao), smoothness))
        png(source / f"{name}_Height.png", height[..., None])

    size = 1024
    strands = noise(size, 162, 19, rng)
    flakes = noise(size, 118, 94, rng)
    pinholes = noise(size, 244, 217, rng)
    pits = np.clip(-flakes * 1.64 + pinholes * 0.57 - 0.65, 0, 1)
    detail = 0.50 + 0.23 * strands + 0.12 * flakes + 0.08 * pinholes - 0.24 * pits
    relief = normal_from_height(detail, 9.4)
    png(textures / "T_Olive_Bark_Detail.png", np.stack((detail, relief[..., 1], 0.53 - pits * 0.38, relief[..., 0]), axis=-1))


def leaf_maps(textures, seed):
    size = 2048
    cell = size // 4
    coord = (np.arange(cell, dtype=np.float32) + 0.5) / cell
    x = (coord[None, :] - 0.50) / 1.79
    y = np.clip((coord[:, None] - 0.07) / 0.86, 0, 1)
    rgb = np.zeros((size, size, 3), dtype=np.float32)
    normals = np.full_like(rgb, (0.5, 0.5, 1))
    mask = np.zeros((size, size, 4), dtype=np.float32)
    thickness = np.zeros_like(rgb)
    rng = np.random.default_rng(seed + 43)
    upper = ((0.292, 0.355, 0.205), (0.241, 0.322, 0.211), (0.341, 0.390, 0.225),
             (0.349, 0.425, 0.245), (0.269, 0.333, 0.200))
    lower = ((0.520, 0.548, 0.456), (0.472, 0.515, 0.459), (0.572, 0.562, 0.458),
             (0.553, 0.592, 0.495), (0.515, 0.539, 0.477))
    for tile in range(11):
        variant = tile % len(LEAVES)
        lower_face, litter = 5 <= tile < 10, tile == 10
        col, row = tile % 4 * cell, tile // 4 * cell
        region = np.s_[row:row + cell, col:col + cell]
        broad = noise(cell, 17, 13, rng)
        wax = noise(cell, 54, 72, rng)
        pelt = noise(cell, 91, 112, rng)
        bend = 0.006 * np.sin(1.37 * np.pi * y + variant * 0.52) * np.sin(np.pi * y)
        offset = np.abs(x - bend)
        vein = np.exp(-((offset * 258) ** 1.65)) * (0.96 - 0.75 * y)
        side_phase = (y - offset * (2.9 - 1.1 * y) + 0.021 * broad) * 13
        cross = np.exp(-((np.abs(side_phase - np.rint(side_phase)) * 13) ** 1.8))
        cross *= np.clip(0.9 - offset * 8.4, 0, 0.76) * np.clip(6.5 * (1 - y), 0, 1)
        edge = np.clip((offset / np.maximum(0.018, leaf_width(y, variant)) - 0.6) * 1.2, 0, 0.7)
        flecks = np.clip(pelt * 2.7 + wax - 1, 0, 1)
        value = broad * 0.039 + wax * 0.023 - 0.025 * edge + 0.020 * np.sin(y * 3.5)
        value += 0.042 * cross + (0.055 if lower_face else 0.087) * vein
        value += flecks * (0.076 if lower_face else 0.031)
        shade = (0.484, 0.379, 0.225) if litter else (lower if lower_face else upper)[variant]
        leaf_height = 0.48 + 0.28 * vein + 0.057 * cross + wax * 0.033 + pelt * (0.036 if lower_face else 0.020)
        rgb[region] = np.array(shade, dtype=np.float32) + value[..., None]
        normals[region] = normal_from_height(leaf_height, 2.5)
        smoothness = (0.34 if lower_face else 0.48) + 0.055 * broad - 0.08 * edge - 0.055 * flecks
        mask[region] = hdrp_mask(0.96 - 0.11 * vein, np.ones_like(vein), smoothness)
        thickness[region] = np.stack((0.33 + 0.59 * vein + 0.16 * cross - 0.14 * edge,
                                      np.clip(0.38 + broad * 0.31 + 0.12 * edge, 0, 1),
                                      np.clip(0.20 + 0.55 * y + 0.14 * broad, 0, 1)), axis=-1)
    for suffix, values in (("BaseColor", rgb), ("Normal", normals), ("Mask", mask), ("Thickness", thickness)):
        png(textures / f"T_Olive_Leaf_{suffix}.png", values)


def spray_maps(textures, seed):
    """Rasterize four separated, decussate clusters in one padded cutout atlas."""
    size = 2048
    tile = size // 2
    axis = (np.arange(tile, dtype=np.float32) + 0.5) / tile
    x, y = axis[None, :], axis[:, None]
    atlas = np.zeros((size, size, 4), dtype=np.float32)
    rng = np.random.default_rng(seed + 71)
    for variant in range(4):
        color = np.zeros((tile, tile, 3), dtype=np.float32) + np.array((0.308, 0.374, 0.222), dtype=np.float32)
        opacity = np.zeros((tile, tile), dtype=np.float32)
        for ray, end in enumerate(((0.44, 0.95), (0.10, 0.76), (0.82, 0.82), (0.96, 0.56), (0.28, 0.68))):
            root = (0.50, 0.045 + 0.075 * ray)
            tip = (end[0] + rng.uniform(-0.035, 0.035), end[1] + rng.uniform(-0.065, 0.035))
            du, dv = tip[0] - root[0], tip[1] - root[1]
            for index in range(5 + (ray == 0)):
                attach = (index + 1.15) / (6.4 + (ray == 0))
                u, v = root[0] + du * attach, root[1] + dv * attach
                for sign in (-1, 1):
                    heading = np.arctan2(dv, du) + sign * rng.uniform(0.55, 1.29)
                    a, b = np.cos(heading), np.sin(heading)
                    length = rng.uniform(0.108, 0.20) * (1.04 - attach * 0.19)
                    along = ((x - u) * a + (y - v) * b) / length
                    across = ((x - u) * -b + (y - v) * a) / length
                    t = np.clip(along, 0, 1)
                    width = leaf_width(t, int(rng.integers(len(LEAVES)))) * rng.uniform(0.72, 1.31)
                    margin = np.abs(across - 0.045 * np.sin(t * np.pi))
                    cover = np.clip((width - margin) * 178, 0, 1) * (along > 0) * (along < 1)
                    target = np.array((0.402, 0.446, 0.347) if rng.random() < 0.29 else (0.291, 0.357, 0.198), dtype=np.float32)
                    value = rng.uniform(-0.040, 0.050) + 0.082 * np.exp(-((margin * 86) ** 2)) * (1 - t)
                    select = cover > 0
                    color[select] = target + value[select, None]
                    opacity = np.maximum(opacity, cover)
            length = du * du + dv * dv
            along = np.clip(((x - root[0]) * du + (y - root[1]) * dv) / length, 0, 1)
            distance = np.hypot(x - root[0] - along * du, y - root[1] - along * dv)
            twig = (distance < 0.0036 - 0.0024 * along) & (opacity < 0.5)
            color[twig] = (0.349, 0.296, 0.194)
            opacity[twig] = 1
        row, col = variant // 2 * tile, variant % 2 * tile
        atlas[row:row + tile, col:col + tile, :3] = color
        atlas[row:row + tile, col:col + tile, 3] = opacity
    png(textures / "T_Olive_Spray_BaseColor.png", atlas)


def fruit_maps(textures, seed):
    rng = np.random.default_rng(seed + 558)
    fine = noise(1024, 251, 232, rng)
    mottling = noise(1024, 31, 36, rng)
    lenticels = np.clip(fine * 1.86 + mottling * 0.68 - 1.24, 0, 1)
    albedo = np.clip(0.81 + 0.082 * mottling + lenticels * 0.12, 0, 1)
    height = 0.5 - lenticels * 0.15 + fine * 0.019 + mottling * 0.049
    png(textures / "T_Olive_Fruit_BaseColor.png", np.repeat(albedo[..., None], 3, axis=2))
    png(textures / "T_Olive_Fruit_Normal.png", normal_from_height(height, 2.3))


def load_materials(textures):
    from oak_review import base_material

    materials = {
        "OliveBark": material_pbr("OliveBark", "Olive_Bark", textures, 0.71),
        "OliveHeartwood": material_pbr("OliveHeartwood", "Olive_Heartwood", textures, 0.68),
        "OliveLeaf": material_pbr("OliveLeaf", "Olive_Leaf", textures, 0.56),
        "OliveLeafDistant": material_pbr("OliveLeafDistant", "Olive_Leaf", textures, 0.42),
        "OliveSpray": base_material("OliveSpray", (0.16, 0.21, 0.08), 0.66),
        "OliveYoungWood": base_material("OliveYoungWood", (0.125, 0.098, 0.051), 0.72),
        "OliveGreenFruit": base_material("OliveGreenFruit", (0.208, 0.230, 0.068), 0.37),
        "OliveVeraison": base_material("OliveVeraison", (0.091, 0.038, 0.052), 0.40),
        "OliveRipeFruit": base_material("OliveRipeFruit", (0.034, 0.021, 0.033), 0.40),
        "OlivePetal": base_material("OlivePetal", (0.80, 0.777, 0.622), 0.68),
        "OlivePollen": base_material("OlivePollen", (0.531, 0.327, 0.082), 0.73),
        "OlivePit": base_material("OlivePit", (0.224, 0.151, 0.085), 0.81),
        "OliveLichenGrey": base_material("OliveLichenGrey", (0.218, 0.239, 0.200), 0.89),
        "OliveLichenOchre": base_material("OliveLichenOchre", (0.311, 0.174, 0.049), 0.88),
        "OliveMoss": base_material("OliveMoss", (0.10, 0.13, 0.051), 0.90),
    }
    leaf = materials["OliveLeaf"]
    nodes, links = leaf.node_tree.nodes, leaf.node_tree.links
    principled = nodes.get("Principled BSDF")
    principled.inputs["Specular IOR Level"].default_value = 0.33
    thickness = texture_node(leaf, textures / "T_Olive_Leaf_Thickness.png", True, (-680, -690))
    channels = nodes.new("ShaderNodeSeparateColor")
    links.new(thickness.outputs["Color"], channels.inputs["Color"])
    spread = nodes.new("ShaderNodeMath")
    spread.operation = "MULTIPLY_ADD"
    spread.inputs[1].default_value = -0.21
    spread.inputs[2].default_value = 0.29
    links.new(channels.outputs["Red"], spread.inputs[0])
    transmitted = nodes.new("ShaderNodeBsdfTranslucent")
    links.new(principled.inputs["Base Color"].links[0].from_socket, transmitted.inputs["Color"])
    mix = nodes.new("ShaderNodeMixShader")
    links.new(spread.outputs[0], mix.inputs[0])
    links.new(principled.outputs[0], mix.inputs[1])
    links.new(transmitted.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], nodes.get("Material Output").inputs["Surface"])
    spray = materials["OliveSpray"]
    nodes, links = spray.node_tree.nodes, spray.node_tree.links
    base = texture_node(spray, textures / "T_Olive_Spray_BaseColor.png", False, (-440, 120))
    principled = nodes.get("Principled BSDF")
    links.new(base.outputs["Color"], principled.inputs["Base Color"])
    cut = nodes.new("ShaderNodeMath")
    cut.operation = "GREATER_THAN"
    cut.inputs[1].default_value = 0.40
    links.new(base.outputs["Alpha"], cut.inputs[0])
    transparent = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    links.new(cut.outputs[0], mix.inputs[0])
    links.new(transparent.outputs[0], mix.inputs[1])
    links.new(principled.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], nodes.get("Material Output").inputs["Surface"])
    for label in ("OliveBark", "OliveHeartwood"):
        material = materials[label]
        nodes, links = material.node_tree.nodes, material.node_tree.links
        bsdf = nodes.get("Principled BSDF")
        coordinates = nodes.new("ShaderNodeTexCoord")
        scale = nodes.new("ShaderNodeVectorMath")
        scale.operation = "SCALE"
        scale.inputs["Scale"].default_value = 4.0
        links.new(coordinates.outputs["UV"], scale.inputs[0])
        detail = texture_node(material, textures / "T_Olive_Bark_Detail.png", True, (-660, -730))
        detail.image.alpha_mode = "CHANNEL_PACKED"
        links.new(scale.outputs["Vector"], detail.inputs["Vector"])
        channels = nodes.new("ShaderNodeSeparateColor")
        links.new(detail.outputs["Color"], channels.inputs[0])
        fine = nodes.new("ShaderNodeBump")
        fine.inputs["Strength"].default_value = 0.39
        fine.inputs["Distance"].default_value = 0.0022
        links.new(bsdf.inputs["Normal"].links[0].from_socket, fine.inputs["Normal"])
        links.new(channels.outputs["Red"], fine.inputs["Height"])
        links.new(fine.outputs["Normal"], bsdf.inputs["Normal"])
        value = nodes.new("ShaderNodeMath")
        value.operation = "MULTIPLY_ADD"
        value.inputs[1].default_value = 0.72
        value.inputs[2].default_value = 0.64
        links.new(channels.outputs["Red"], value.inputs[0])
        multiply = nodes.new("ShaderNodeMixRGB")
        multiply.blend_type = "MULTIPLY"
        multiply.inputs[0].default_value = 1.0
        links.new(bsdf.inputs["Base Color"].links[0].from_socket, multiply.inputs[1])
        links.new(value.outputs[0], multiply.inputs[2])
        links.new(multiply.outputs[0], bsdf.inputs["Base Color"])
    for label in ("OliveGreenFruit", "OliveVeraison", "OliveRipeFruit"):
        material = materials[label]
        nodes, links = material.node_tree.nodes, material.node_tree.links
        bsdf = nodes.get("Principled BSDF")
        albedo = texture_node(material, textures / "T_Olive_Fruit_BaseColor.png", False, (-400, 180))
        multiply = nodes.new("ShaderNodeMixRGB")
        multiply.blend_type = "MULTIPLY"
        multiply.inputs[0].default_value = 1.0
        multiply.inputs[1].default_value = bsdf.inputs["Base Color"].default_value
        links.new(albedo.outputs["Color"], multiply.inputs[2])
        links.new(multiply.outputs[0], bsdf.inputs["Base Color"])
        texture = texture_node(material, textures / "T_Olive_Fruit_Normal.png", True, (-400, -160))
        normal = nodes.new("ShaderNodeNormalMap")
        normal.inputs["Strength"].default_value = 0.36
        links.new(texture.outputs["Color"], normal.inputs["Color"])
        links.new(normal.outputs["Normal"], bsdf.inputs["Normal"])
    return materials
