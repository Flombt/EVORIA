"""PBR surfaces for Pinus sylvestris. Source photographs inform the palette, a CC0 scan supplies bark relief."""

import math
from pathlib import Path
import shutil

import bpy
import numpy as np
from mathutils import Vector

from oak_geometry import UP
from oak_materials import normal_from_height, png, texture_node
from oak_review import base_material
from pine_canopy import SPRAY_UV_HEIGHT, needle_curve, spray_parts


PALETTE = np.asarray([(0.284, 0.363, 0.244), (0.344, 0.417, 0.282), (0.292, 0.388, 0.297), (0.422, 0.497, 0.284)], dtype=np.float32)
SURFACES = {
    "PineTrunk": (0.84, 0, False), "PineBasalBark": (0.96, 0, False), "PineUpperBark": (0.69, 0, False),
    "PineNeedles": (0.31, 0.20, False), "PineSpray": (0.33, 0.16, True),
    "PineCone": (0.46, 0, False), "PineFreshCone": (0.37, 0, False), "PineBud": (0.31, 0, False),
    "PineHeartwood": (0.60, 0, False), "PineLichen": (0.42, 0, False), "PineMoss": (0.32, 0, False),
    "PineLitter": (0.48, 0, False), "PinePollen": (0.31, 0, False),
}


def read_map(path, linear=False):
    image = bpy.data.images.load(str(path), check_existing=False)
    if linear:
        image.colorspace_settings.name = "Non-Color"
    values = np.empty(len(image.pixels), dtype=np.float32)
    image.pixels.foreach_get(values)
    result = values.reshape(image.size[1], image.size[0], 4)[:, :, :3].copy()
    bpy.data.images.remove(image)
    return result


def fields(u, v, phase=0):
    return (0.49 * np.sin(u * math.tau * 3 + 1.25 * np.sin(v * math.tau * 2) + phase)
            + 0.26 * np.cos(v * math.tau * 5 + u * math.tau * 12 - phase)
            + 0.16 * np.sin(u * math.tau * 37 + v * math.tau * 17 + phase)
            + 0.09 * np.sin(u * math.tau * 217 - v * math.tau * 64))


def axes(width, height=None):
    return np.arange(width, dtype=np.float32)[None, :] / width, np.arange(height or width, dtype=np.float32)[:, None] / (height or width)


def write(paths, name, color, normal, occlusion, roughness, height=None, thickness=None):
    prefix = paths / ("T_" + name)
    mask = np.stack((np.zeros_like(occlusion), occlusion, np.ones_like(occlusion), 1 - roughness), axis=2)
    maps = {"BaseColor": color, "Normal": normal, "Mask": mask}
    if height is not None:
        maps["Height"] = height[..., None]
    if thickness is not None:
        maps["Thickness"] = thickness[..., None]
    for suffix, data in maps.items():
        png(Path(f"{prefix}_{suffix}.png"), data)


def pine_bark(scans, output, source):
    prefix = scans / "pine_bark"
    diffuse = read_map(Path(f"{prefix}_diff_2k.jpg"), True)
    arm = read_map(Path(f"{prefix}_arm_2k.jpg"), True)
    normal = read_map(Path(f"{prefix}_nor_gl_2k.jpg"), True)
    elevation = read_map(Path(f"{prefix}_disp_2k.jpg"), True)[:, :, 0].copy()
    u, v = axes(elevation.shape[1])
    mottling = fields(u, v)
    # Lower cortex varies from cool grey to umber. Above, broad papery plates expose warm cork.
    gray = np.mean(diffuse, axis=2, keepdims=True)
    lower = np.clip(diffuse * 0.40 + gray * np.asarray([0.64, 0.59, 0.59]) + mottling[..., None] * 0.022, 0.018, 0.82)
    upper = np.clip((diffuse * 0.52 + gray * np.asarray([0.57, 0.34, 0.24])) * np.asarray([1.38, 1.03, 0.78])
                    + (elevation[..., None] - 0.26) * np.asarray([0.17, 0.056, 0.008]) + mottling[..., None] * 0.029, 0.025, 0.87)
    rough = np.clip(arm[:, :, 1] * 0.66 + 0.27, 0.6, 0.96)
    write(output, "PineBasalBark", lower, normal, arm[:, :, 0], rough)
    write(output, "PineUpperBark", upper, normal, 0.37 + 0.63 * arm[:, :, 0], rough * 0.91)
    png(source / "T_PineBark_Height.png", elevation[..., None])

    # A single trunk strip with periodic U. Each cross-section reads the original 2 m scan.
    u, v = axes(1536, 4096)
    z = v * 25.1 - 0.65
    warp = 0.077 * np.sin(z * 0.53) + 0.047 * np.sin(z * 1.42 + u * math.tau)
    px = np.floor(((u + warp) % 1) * elevation.shape[1]).astype(np.int32)
    py = np.floor(((z / 2.17 + np.sin(u * math.tau * 2) * 0.06) % 1) * elevation.shape[0]).astype(np.int32)
    temper = np.clip((z - 3.78) / 8.9 + 0.16 * fields(u, v, 1.22), 0, 1)
    temper = (temper**2 * (3 - 2 * temper))[..., None]
    color = lower[py, px] * (1 - temper) + upper[py, px] * temper
    # Subtle broad disruptions keep the repeated bark scan from repeating in straight bands.
    color *= (0.97 + 0.09 * fields(u, v, 4.38))[..., None]
    write(output, "PineTrunk", color, normal[py, px], arm[py, px, 0], rough[py, px] * (1 - 0.09 * temper[:, :, 0]))
    return elevation


def needles_maps(output):
    x, v = axes(512)
    local = (x * 4) % 1
    patch = PALETTE[np.floor(x[0] * 4).astype(np.int32)][None, ...]
    stipple = fields(local, v)
    rows = np.cos(local * math.tau * 8) * np.clip(0.5 + 0.5 * np.cos(v * math.tau * 137 + local * 4), 0, 1) ** 4
    stripes = 0.56 + 0.12 * stipple + 0.065 * rows
    color = patch * (0.94 + stipple[..., None] * 0.075) + np.maximum(0, rows[..., None]) * np.asarray([0.035, 0.047, 0.047])
    normal = normal_from_height(stripes, 0.74)
    write(output, "PineNeedles", color, normal, np.full_like(stripes, 0.97), 0.51 + 0.07 * stipple, thickness=0.23 + stripes * 0.29)


def projection(output, profile):
    width, height = 384, 512
    atlas = np.zeros((height, width * 5, 4), np.float32)
    rough = np.full(atlas.shape[:2], 0.60, dtype=np.float32)
    normal = np.tile(np.array([0.5, 0.5, 1.0], dtype=np.float32), (*rough.shape, 1))
    depth = np.full((height, width), -10.0, dtype=np.float32)
    for i in range(5):
        depth.fill(-10)
        zone = atlas[:, i * width:(i+1) * width]
        zone[..., :3] = PALETTE[1]
        right = Vector((math.cos(0.24 + i * 1.31), math.sin(0.24 + i * 1.31), 0))
        view = UP.cross(right)
        branches, pairs = spray_parts(i, profile)

        def write_segment(a, b, radius, rgb):
            a2 = np.array(((0.5 + a.dot(right) / 0.44) * (width - 1), (a.z + 0.013) / SPRAY_UV_HEIGHT * (height - 1)))
            b2 = np.array(((0.5 + b.dot(right) / 0.44) * (width - 1), (b.z + 0.013) / SPRAY_UV_HEIGHT * (height - 1)))
            spread = float(radius) / 0.44 * width + 0.55
            lo = np.maximum(0, np.floor(np.minimum(a2, b2) - spread)).astype(int)
            hi = np.minimum((width - 1, height - 1), np.ceil(np.maximum(a2, b2) + spread)).astype(int)
            if np.any(hi < lo):
                return
            yy, xx = np.mgrid[lo[1]:hi[1]+1, lo[0]:hi[0]+1]
            span = b2 - a2
            t = np.clip(((xx - a2[0]) * span[0] + (yy - a2[1]) * span[1]) / max(1e-8, span @ span), 0, 1)
            dist = (xx - a2[0] - span[0] * t) ** 2 + (yy - a2[1] - span[1] * t) ** 2
            opacity = np.clip(spread - np.sqrt(dist), 0, 1)
            z = a.dot(view) + (b.dot(view) - a.dot(view)) * t
            new = (opacity > 0.09) & ((z >= depth[yy, xx]) | (zone[yy, xx, 3] == 0))
            zone[yy[new], xx[new], :3] = rgb
            zone[yy[new], xx[new], 3] = np.maximum(zone[yy[new], xx[new], 3], opacity[new])
            depth[yy[new], xx[new]] = z[new]

        for a, b, _, r0, _, _ in branches:
            write_segment(a, b, r0 * 0.65, (0.31, 0.24, 0.15))
        for _, _, _, pair in pairs:
            for p, direction, bend, length, radius, tone, _ in pair:
                curve = [needle_curve(p, direction, bend, length, t) for t in (0.0, 0.38, 0.74, 1.0)]
                for k, (a, b) in enumerate(zip(curve, curve[1:])):
                    write_segment(a, b, radius * (1.52 - 0.27 * k), PALETTE[tone])
    write(output, "PineSpray", atlas, normal, np.full_like(rough, 0.93), rough, thickness=np.full_like(rough, 0.35))


def accessory_maps(output):
    u, v = axes(384)
    grain = fields(u, v)
    for name, color, roughness in (
        ("PineCone", (0.351, 0.254, 0.168), 0.77), ("PineFreshCone", (0.418, 0.466, 0.282), 0.68),
        ("PineBud", (0.371, 0.248, 0.151), 0.74), ("PineHeartwood", (0.575, 0.469, 0.344), 0.73),
        ("PineLichen", (0.479, 0.508, 0.420), 0.86), ("PineMoss", (0.313, 0.367, 0.158), 0.80),
        ("PinePollen", (0.669, 0.523, 0.227), 0.71), ("PineLitter", (0.412, 0.278, 0.141), 0.76),
    ):
        if name == "PineHeartwood":
            r = np.sqrt((u - 0.5)**2 + (v - 0.5)**2)
            height = 0.53 + grain * 0.065 + 0.062 * np.sin(270 * r + 0.7 * grain) + 0.029 * np.cos(465 * u + 3 * v)
        elif name in {"PineCone", "PineFreshCone", "PineBud"}:
            height = 0.50 + 0.12 * grain + 0.1 * np.cos(u * math.tau * 33 + 1.4 * np.sin(v * math.tau * 3))
            height += 0.082 * np.exp(-45 * ((u - 0.49)**2 + (v - 0.65)**2))
        else:
            height = 0.56 + grain * 0.116 + 0.04 * np.cos((u * 49 + v * 3.74) * math.tau)
        rgb = np.asarray(color)[None, None, :] * (0.76 + 0.44 * height[..., None] + 0.08 * grain[..., None])
        write(output, name, rgb, normal_from_height(height, 1.7), np.clip(0.82 + height * 0.19, 0, 1), roughness + grain * 0.063)


def mats(output):
    result = {}
    for name, (normal_scale, transmission, alpha) in SURFACES.items():
        material = base_material(name, (0.26, 0.23, 0.18))
        links = material.node_tree.links
        nodes = material.node_tree.nodes
        bsdf = nodes.get("Principled BSDF")
        color = texture_node(material, output / f"T_{name}_BaseColor.png", False, (-560, 160))
        normal = texture_node(material, output / f"T_{name}_Normal.png", True, (-560, -240))
        packed = texture_node(material, output / f"T_{name}_Mask.png", True, (-560, -40))
        invert = nodes.new("ShaderNodeMath")
        invert.operation = "SUBTRACT"
        invert.inputs[0].default_value = 1.0
        invert.location = (-220, 15)
        bump = nodes.new("ShaderNodeNormalMap")
        bump.location = (-215, -230)
        bump.inputs["Strength"].default_value = normal_scale
        for a, b in ((color.outputs["Color"], bsdf.inputs["Base Color"]), (packed.outputs["Alpha"], invert.inputs[1]),
                     (invert.outputs[0], bsdf.inputs["Roughness"]), (normal.outputs["Color"], bump.inputs["Color"]),
                     (bump.outputs["Normal"], bsdf.inputs["Normal"])):
            links.new(a, b)
        if transmission:
            bsdf.inputs["Subsurface Weight"].default_value = transmission
            bsdf.inputs["Subsurface Radius"].default_value = (0.45, 0.77, 0.30)
            bsdf.inputs["Subsurface Scale"].default_value = 0.0021
        if alpha:
            links.new(color.outputs["Alpha"], bsdf.inputs["Alpha"])
        if name in {"PineTrunk", "PineBasalBark", "PineUpperBark"}:
            xyz = nodes.new("ShaderNodeTexCoord")
            stretch = nodes.new("ShaderNodeVectorMath")
            stretch.operation = "MULTIPLY"
            stretch.inputs[1].default_value = (1.0, 1.0, 0.32)
            noise = nodes.new("ShaderNodeTexNoise")
            noise.inputs["Detail"].default_value = 3
            noise.inputs["Scale"].default_value = 146
            grain = nodes.new("ShaderNodeBump")
            grain.inputs["Distance"].default_value = 0.00195
            grain.inputs["Strength"].default_value = 0.42
            links.new(xyz.outputs["Object"], stretch.inputs[0])
            links.new(stretch.outputs[0], noise.inputs["Vector"])
            links.new(noise.outputs["Fac"], grain.inputs["Height"])
            links.new(bump.outputs["Normal"], grain.inputs["Normal"])
            links.new(grain.outputs["Normal"], bsdf.inputs["Normal"])
        result[name] = material
    return result


def prepare(output, profile, scans, prepared=None):
    textures, source = output / "Textures", output / "TextureSource"
    if prepared:
        shutil.copytree(prepared / "Textures", textures)
        shutil.copytree(prepared / "TextureSource", source)
        return mats(textures), read_map(source / "T_PineBark_Height.png", True)[:, :, 0].copy()
    for path in (textures, source):
        path.mkdir(parents=True, exist_ok=True)
    height = pine_bark(scans, textures, source)
    needles_maps(textures)
    projection(textures, profile)
    accessory_maps(textures)
    u, v = axes(512)
    grain = fields(u, v, 3.11) + 0.18 * np.cos(math.tau * (u * 97 + v * 11) + np.sin(v * math.tau * 7))
    tangent = normal_from_height(grain, 0.48)
    detail = np.stack((0.5 + 0.14 * grain, tangent[..., 1], 0.5 - grain * 0.082, tangent[..., 0]), axis=2)
    png(textures / "T_PineBark_Detail.png", detail)
    return mats(textures), height
