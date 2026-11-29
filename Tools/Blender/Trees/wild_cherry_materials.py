"""Original axial cherry bark and five anatomical leaf charts for Blender and HDRP."""

import struct
import zlib

import bpy
import numpy as np

from oak_review import base_material


LEAF_SHAPES = (
    (0.253, 0.445, 22, 0.55), (0.219, 0.431, 19, 0.73), (0.273, 0.405, 24, 0.49),
    (0.234, 0.502, 21, 0.62), (0.247, 0.470, 23, 0.69),
)
LEAF_U_SCALE = 0.84
LEAF_V_SCALE = 0.83
LEAF_BORDER = 0.085


def leaf_width(t, variant, serrated=True):
    width, center, teeth, asymmetry = LEAF_SHAPES[variant]
    t = np.clip(t, 0.0, 1.0)
    base = np.power(np.sin(np.pi * np.power(t, 0.78 + center * 0.26)).clip(0.0), 0.66)
    width = width * base * (1.09 - 0.20 * t) * (1.0 - 0.35 * np.maximum(0.0, (t - 0.71) / 0.29))
    if serrated:
        phase = (t * teeth + 0.23 * np.sin(t * 18.5 + asymmetry)) % 1.0
        tooth = np.where(phase < 0.69, (phase / 0.69) ** 1.35, (1.0 - phase) / 0.31)
        width *= 0.95 + 0.098 * tooth
    bias = 0.013 * np.sin(t * 6.1 + asymmetry) * np.sin(np.pi * t)
    return width, bias


def leaf_uv(x, t, variant):
    row, col = divmod(variant, 3)
    return ((col + 0.5 + x * LEAF_U_SCALE) / 3, (row + LEAF_BORDER + t * LEAF_V_SCALE) / 2)


def png(path, array, depth=8):
    count = array.shape[2] if array.ndim == 3 else 1
    dtype = np.uint8 if depth == 8 else '>u2'
    values = (np.clip(array, 0, 1) * ((1 << depth) - 1) + 0.5).astype(dtype)

    def chunk(label, payload):
        return struct.pack('>I', len(payload)) + label + payload + struct.pack('>I', zlib.crc32(label + payload))

    header = struct.pack('>IIBBBBB', array.shape[1], array.shape[0], depth, {1: 0, 3: 2, 4: 6}[count], 0, 0, 0)
    compressor = zlib.compressobj(6)
    scans = [compressor.compress(b'\0' + row.tobytes()) for row in values[::-1]]
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header)
                     + chunk(b'IDAT', b''.join(scans) + compressor.flush()) + chunk(b'IEND', b''))


def field(rng, x, y, nx, ny):
    lattice = rng.random((ny, nx), dtype=np.float32)
    xu, yv = x * nx, y * ny
    xi, yi = np.floor(xu).astype(np.int32), np.floor(yv).astype(np.int32)
    fx, fy = xu - xi, yv - yi
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a = lattice[yi % ny, xi % nx] * (1 - fx) + lattice[yi % ny, (xi + 1) % nx] * fx
    b = lattice[(yi + 1) % ny, xi % nx] * (1 - fx) + lattice[(yi + 1) % ny, (xi + 1) % nx] * fx
    return (a * (1 - fy) + b * fy).astype(np.float32)


def normal_map(relief, spacing, periodic=False):
    if periodic:
        dx = (np.roll(relief, -1, axis=1) - np.roll(relief, 1, axis=1)) / (spacing * 2)
        dy = (np.roll(relief, -1, axis=0) - np.roll(relief, 1, axis=0)) / (spacing * 2)
    else:
        dy, dx = np.gradient(relief, spacing)
    normals = np.stack((-dx, -dy, np.ones_like(relief)), axis=2)
    normals /= np.linalg.norm(normals, axis=2, keepdims=True)
    return normals * 0.5 + 0.5


def packed_mask(ao, roughness, detail=None):
    return np.stack((np.zeros_like(ao), ao, np.ones_like(ao) if detail is None else detail, 1.0 - roughness), axis=2)


def bark_maps(runtime, source):
    size = 2048
    rng = np.random.default_rng(418211)
    x, y = np.meshgrid((np.arange(size, dtype=np.float32) + 0.5) / size,
                       (np.arange(size, dtype=np.float32) + 0.5) / size)
    clouds = field(rng, x, y, 11, 8)
    grain = field(rng, x, y, 34, 161)
    micro = field(rng, x, y, 369, 442)
    tear = field(rng, x, y, 19, 64)
    ripple = field(rng, x, y + 0.011 * (clouds - 0.5), 8, 193)
    band = field(rng, x, y + 0.016 * (clouds - 0.5), 3, 37)
    seam = np.maximum(0, (band - 0.804) / 0.196) ** 1.7 * (0.55 + 0.45 * grain)
    exposed = np.maximum(0, (band - 0.724) / 0.276) * (0.49 + 0.51 * clouds)
    drift = field(rng, x, y, 19, 19) - 0.5
    colonial = field(rng, x, y, 12, 9)
    crevice = np.maximum(0.0, (field(rng, x + 0.028 * drift, y, 57, 9) - 0.79) / 0.21)
    crevice *= np.maximum(0.0, (colonial - 0.46) / 0.54) ** 1.8 * (0.60 + 0.40 * grain)
    lenticel = np.zeros((size, size), np.float32)
    lip = np.zeros_like(lenticel)
    for index in range(322):
        cx, cy = rng.integers(0, size, 2)
        radius = int(6 + 81 * rng.random() ** 2.6)
        thickness = rng.uniform(0.75, 2.9) + radius * rng.uniform(0.005, 0.024)
        if index % 19 == 0:
            radius *= 2
            thickness *= 1.65
        sx = np.arange(-radius - 2, radius + 3)
        sy = np.arange(-int(thickness * 3.0 + 4), int(thickness * 3.0 + 5))
        xx = sx[None, :] / radius
        centerline = rng.uniform(-1.2, 1.2) * xx + rng.uniform(-1.9, 1.9) * xx**2
        centerline += np.sin(xx * rng.uniform(3, 12)) * rng.uniform(0.15, 0.8)
        width = thickness * np.clip(1 - np.abs(xx)**1.6, 0, 1) ** 0.60
        shape = np.clip((width - np.abs(sy[:, None] - centerline)) / 1.35, 0, 1)
        rim = np.clip((width + 1.6 - np.abs(sy[:, None] - centerline - 0.5)) / 1.40, 0, 1) * (1 - shape)
        grain_local = (0.64 + 0.36 * rng.random(shape.shape)) * (1 - np.clip(np.abs(xx) - 0.8, 0, 1))
        sel = np.ix_((cy + sy) % size, (cx + sx) % size)
        lenticel[sel] = np.maximum(lenticel[sel], shape * grain_local * rng.uniform(0.53, 1))
        lip[sel] = np.maximum(lip[sel], rim * grain_local * rng.uniform(0.55, 0.9))
    base = np.empty((size, size, 3), dtype=np.float32)
    tone = 0.73 + 0.42 * clouds + 0.10 * grain + 0.10 * (tear - 0.5)
    warmth = 0.132 * (clouds - 0.46) + 0.031 * (band - 0.5)
    base[:] = np.stack((0.449 * tone + warmth, 0.355 * tone - 0.013 * warmth,
                        0.317 * tone - 0.29 * warmth), axis=2)
    base += ((exposed * 0.13 + seam * 0.024) - lenticel * 0.14 - crevice * 0.26)[..., None]
    base += (lip * 0.24)[..., None] * (1.0, 0.91, 0.77)
    base += (ripple - 0.5)[..., None] * (0.068, 0.055, 0.048)
    base += (micro - 0.5)[..., None] * 0.047 + (grain - 0.5)[..., None] * 0.032
    height = ((clouds - 0.5) * 0.0014 + (tear - 0.5) * 0.00067 + (band - 0.5) * 0.0008
              + (ripple - 0.5) * 0.00032 + (micro - 0.5) * 0.00009
              - 0.0014 * crevice - 0.00056 * lenticel + 0.00082 * lip + 0.00112 * seam)
    rough = np.clip(0.43 + 0.16 * clouds + 0.14 * lenticel + 0.13 * crevice + 0.043 * micro - 0.12 * exposed, 0.34, 0.91)
    ao = np.clip(1.0 - lenticel * 0.23 - crevice * 0.28, 0.55, 1.0)
    png(runtime / 'T_Cherry_Bark_BaseColor.png', base)
    png(runtime / 'T_Cherry_Bark_Normal.png', normal_map(height, 1.20 / size, periodic=True))
    png(runtime / 'T_Cherry_Bark_Mask.png', packed_mask(ao, rough))
    png(source / 'T_Cherry_Bark_Height.png', 0.5 + height / 0.005, depth=16)


def leaf_maps(runtime, source):
    size = 1536
    data = dict(base=np.zeros((size, size, 4), np.float32), fall=np.zeros((size, size, 4), np.float32),
                relief=np.zeros((size, size), np.float32), thickness=np.ones((size, size), np.float32),
                rough=np.full((size, size), 0.63, np.float32))
    rng = np.random.default_rng(194205)
    for variant in range(len(LEAF_SHAPES)):
        row, col = divmod(variant, 3)
        w, h = size // 3, size // 2
        selected = np.s_[h * row:h * (row + 1), w * col:w * (col + 1)]
        u, t = np.meshgrid(((np.arange(w, dtype=np.float32) + 0.5) / w - 0.5) / LEAF_U_SCALE,
                           ((np.arange(h, dtype=np.float32) + 0.5) / h - LEAF_BORDER) / LEAF_V_SCALE)
        spread, bias = leaf_width(t, variant)
        distance = np.abs(u - bias)
        alpha = np.clip((spread - distance) * w * 1.2 + 0.46, 0, 1) * (t >= 0) * (t <= 1)
        medium = field(rng, u, t, 15, 21)
        fine = field(rng, u, t, 103, 131)
        cells = field(rng, u + 0.023 * medium, t, 162, 183)
        primary = np.exp(-distance**2 / (0.0043 - 0.0026 * t)**2)
        network = np.zeros_like(u)
        reticule = np.zeros_like(u)
        for v in range(1, 13):
            base = 0.045 + v * rng.uniform(0.063, 0.068)
            run = distance / 0.25
            line = base + (0.052 + 0.08 * base) * run + (0.019 + 0.057 * base) * run**2
            line += np.where(u < 0, 0.011, -0.010) * np.sin(v * 2.38)
            strength = np.exp(-((t - line) / (0.0032 - 0.0015 * run))**2) * np.clip(1.0 - 0.37 * run, 0, 1)
            network = np.maximum(network, strength)
            for fork in (0.36, 0.63, 0.81):
                branch = line + (run - fork) * (0.11 + 0.13 * fork)
                detail = np.exp(-((t - branch) / 0.0015)**2) * (run > fork) * np.clip(1 - (run - fork) * 1.6, 0, 1)
                reticule = np.maximum(reticule, detail * 0.58)
        shade = (medium - 0.5) * 0.082 + (fine - 0.5) * 0.034 + (cells - 0.5) * 0.019
        shape_edge = np.clip(distance / np.maximum(spread, 0.001), 0, 1)
        seasonal = np.array([(0.27, 0.418, 0.136), (0.265, 0.420, 0.155), (0.229, 0.358, 0.131),
                             (0.306, 0.455, 0.140), (0.245, 0.392, 0.151)][variant])
        green = np.maximum(0.0, seasonal + shade[..., None] * (0.91, 1.14, 0.68))
        green += (primary * 0.16 + network * 0.049 + reticule * 0.018)[..., None] * (0.9, 0.90, 0.51)
        green -= (shape_edge**4 * 0.023)[..., None] * (0.68, 1.06, 0.84)
        data['base'][selected] = np.dstack((green, alpha))
        autumn = np.array([(0.633, 0.375, 0.091), (0.676, 0.418, 0.104), (0.523, 0.239, 0.088),
                           (0.648, 0.501, 0.114), (0.579, 0.284, 0.082)][variant])
        red = autumn + (shade * 1.64 - 0.095 * shape_edge**3)[..., None] * (0.93, 0.68, 0.37)
        red += (primary * 0.13 + network * 0.052 + reticule * 0.012)[..., None] * (0.89, 0.60, 0.34)
        data['fall'][selected] = np.dstack((red, alpha))
        data['relief'][selected] = (primary * 0.00012 + network * 0.000048 + reticule * 0.000018
                                    + (medium - 0.5) * 0.000071 + (fine - 0.5) * 0.000023) * (alpha > 0)
        data['rough'][selected] = 0.49 + medium * 0.16 + primary * 0.08
        data['thickness'][selected] = np.clip(0.31 + 0.13 * medium + 0.16 * primary + 0.072 * network
                                             - 0.11 * shape_edge, 0, 1)
    png(runtime / 'T_Cherry_Leaf_BaseColor.png', data['base'])
    png(runtime / 'T_Cherry_Leaf_Autumn_BaseColor.png', data['fall'])
    png(runtime / 'T_Cherry_Leaf_Normal.png', normal_map(data['relief'], 0.13 / (size // 2)))
    png(runtime / 'T_Cherry_Leaf_Mask.png', packed_mask(np.full((size, size), 0.96), data['rough']))
    png(runtime / 'T_Cherry_Leaf_Thickness.png', data['thickness'])
    png(source / 'T_Cherry_Leaf_Height.png', 0.5 + data['relief'] / 0.00046, depth=16)


def build_maps(runtime, source):
    runtime.mkdir(parents=True)
    source.mkdir(parents=True)
    print('Generating 2K directional bark maps', flush=True)
    bark_maps(runtime, source)
    print('Generating five leaf charts and seasonal pigments', flush=True)
    leaf_maps(runtime, source)


def load_materials(runtime, source):
    mats = {}
    finishes = {
        'Bark': ((0.196, 0.122, 0.095), 0.54), 'Twig': ((0.212, 0.096, 0.052), 0.51),
        'Stem': ((0.139, 0.169, 0.051), 0.56), 'Gland': ((0.34, 0.064, 0.027), 0.48),
        'Leaf': ((0.06, 0.15, 0.025), 0.53), 'Autumn': ((0.40, 0.16, 0.024), 0.57),
        'Petal': ((0.92, 0.91, 0.83), 0.69), 'Calyx': ((0.24, 0.184, 0.062), 0.64),
        'Anther': ((0.78, 0.51, 0.106), 0.62), 'Bud': ((0.24, 0.088, 0.046), 0.53),
        'FruitRipe': ((0.152, 0.014, 0.013), 0.35), 'FruitGreen': ((0.42, 0.29, 0.083), 0.40),
        'Gum': ((0.39, 0.105, 0.013), 0.24), 'Wound': ((0.174, 0.097, 0.068), 0.74),
        'Lichen': ((0.24, 0.254, 0.194), 0.92), 'Moss': ((0.099, 0.128, 0.030), 0.87),
        'Soil': ((0.152, 0.122, 0.084), 0.92), 'Loam': ((0.118, 0.086, 0.057), 0.89),
    }
    for key, (color, roughness) in finishes.items():
        mats[key] = base_material('Cherry_' + key, color, roughness)

    def tex(material, path, linear=False):
        img = bpy.data.images.load(str(path.resolve()), check_existing=True)
        if linear:
            img.colorspace_settings.name = 'Non-Color'
        image = material.node_tree.nodes.new('ShaderNodeTexImage')
        image.image = img
        image.label = path.stem
        return image

    for key in ('Bark', 'Twig', 'Leaf', 'Autumn'):
        material = mats[key]
        bark = key in ('Bark', 'Twig')
        group = 'Bark' if bark else 'Leaf'
        nodes, links = material.node_tree.nodes, material.node_tree.links
        shader = nodes.get('Principled BSDF')
        base_name = 'Leaf_Autumn' if key == 'Autumn' else group
        color = tex(material, runtime / f'T_Cherry_{base_name}_BaseColor.png')
        normal = tex(material, runtime / f'T_Cherry_{group}_Normal.png', True)
        mask = tex(material, runtime / f'T_Cherry_{group}_Mask.png', True)
        color.location, normal.location, mask.location = (-620, 270), (-620, -30), (-620, -345)
        conversion = nodes.new('ShaderNodeNormalMap')
        conversion.inputs['Strength'].default_value = 0.83 if bark else 0.52
        conversion.location = (-280, -30)
        links.new(normal.outputs['Color'], conversion.inputs['Color'])
        links.new(conversion.outputs['Normal'], shader.inputs['Normal'])
        invert = nodes.new('ShaderNodeMath')
        invert.operation = 'SUBTRACT'
        invert.inputs[0].default_value = 1.0
        invert.location = (-260, -295)
        links.new(mask.outputs['Alpha'], invert.inputs[1])
        links.new(invert.outputs[0], shader.inputs['Roughness'])
        if key == 'Twig':
            tint = nodes.new('ShaderNodeMixRGB')
            tint.blend_type, tint.inputs[0].default_value = 'MULTIPLY', 0.53
            tint.inputs[2].default_value = (1.0, 0.63, 0.43, 1.0)
            links.new(color.outputs['Color'], tint.inputs[1])
            links.new(tint.outputs[0], shader.inputs['Base Color'])
        elif not bark:
            tint = nodes.new('ShaderNodeMixRGB')
            tint.blend_type = 'MULTIPLY'
            tint.inputs[2].default_value = (1.34, 1.49, 1.21, 1.0)
            geometry = nodes.new('ShaderNodeNewGeometry')
            links.new(geometry.outputs['Backfacing'], tint.inputs[0])
            links.new(color.outputs['Color'], tint.inputs[1])
            links.new(tint.outputs[0], shader.inputs['Base Color'])
            links.new(color.outputs['Alpha'], shader.inputs['Alpha'])
            transmission = nodes.new('ShaderNodeBsdfTranslucent')
            links.new(color.outputs['Color'], transmission.inputs['Color'])
            mix = nodes.new('ShaderNodeMixShader')
            mix.inputs[0].default_value = 0.25
            output = nodes.get('Material Output')
            links.new(shader.outputs['BSDF'], mix.inputs[1])
            links.new(transmission.outputs['BSDF'], mix.inputs[2])
            opacity = nodes.new('ShaderNodeMixShader')
            transparent = nodes.new('ShaderNodeBsdfTransparent')
            links.new(color.outputs['Alpha'], opacity.inputs[0])
            links.new(transparent.outputs['BSDF'], opacity.inputs[1])
            links.new(mix.outputs['Shader'], opacity.inputs[2])
            links.new(opacity.outputs['Shader'], output.inputs['Surface'])
            shader.inputs['Alpha'].default_value = 1.0
            links.remove(shader.inputs['Alpha'].links[0])
        else:
            links.new(color.outputs['Color'], shader.inputs['Base Color'])
    for key, transmission in (('Gum', 0.43), ('Petal', 0.0), ('FruitRipe', 0.0), ('FruitGreen', 0.0)):
        shader = mats[key].node_tree.nodes.get('Principled BSDF')
        shader.inputs['Transmission Weight'].default_value = transmission
        shader.inputs['Coat Weight'].default_value = 0.28 if key != 'Petal' else 0.0
        shader.inputs['Subsurface Weight'].default_value = 0.12 if key == 'Petal' else 0.047
        shader.inputs['Subsurface Scale'].default_value = 0.00055
    for key in ('Soil', 'Loam', 'Lichen', 'Moss'):
        material = mats[key]
        nodes, links = material.node_tree.nodes, material.node_tree.links
        shader = nodes.get('Principled BSDF')
        noise = nodes.new('ShaderNodeTexNoise')
        coords = nodes.new('ShaderNodeTexCoord')
        links.new(coords.outputs['Object'], noise.inputs['Vector'])
        noise.inputs['Scale'].default_value = 5.4 if key in ('Soil', 'Loam') else 99
        noise.inputs['Detail'].default_value = 4.6
        ramp = nodes.new('ShaderNodeValToRGB')
        color = finishes[key][0]
        ramp.color_ramp.elements[0].color = tuple(value * 0.42 for value in color) + (1.0,)
        ramp.color_ramp.elements[1].color = tuple(value * 1.20 for value in color) + (1.0,)
        links.new(noise.outputs['Fac'], ramp.inputs[0])
        links.new(ramp.outputs['Color'], shader.inputs['Base Color'])
        bump = nodes.new('ShaderNodeBump')
        bump.inputs['Distance'].default_value = 0.048 if key in ('Soil', 'Loam') else 0.006
        bump.inputs['Strength'].default_value = 0.28
        links.new(noise.outputs['Fac'], bump.inputs['Height'])
        links.new(bump.outputs['Normal'], shader.inputs['Normal'])
    height_path = source / 'T_Cherry_Bark_Height.png'
    height = bpy.data.images.load(str(height_path.resolve()), check_existing=True)
    height.colorspace_settings.name = 'Non-Color'
    displace = bpy.data.textures.new('Original cherry bark relief (meters)', type='IMAGE')
    displace.image = height
    return mats, displace
