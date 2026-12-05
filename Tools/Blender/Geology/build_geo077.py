"""Build the editable GEO-077 source, metric FBX exports and bakes in Blender.

blender -b -t 12 --python-exit-code 1 --python build_geo077.py -- REPOSITORY [--render]
Pass a staging repository with the same AssetProfile.json for a non-destructive rebuild.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
import struct
import sys
import zlib

import bpy
import numpy as np
from mathutils import Vector


SPLIT = 2.03
CHARTS = ((0.425, 0.545, 0.355), (0.849, 0.179, 0.105))
ATLAS_SIZE = 1024
PATCH_SIZE = 512
BED_COLS, BED_ROWS = 33, 23
CLAST_NORMAL_STRENGTH = 0.82
VERSION = "1.0"


def write_png(path, pixels, *, srgb=False, depth=8):
    """Write linear data or explicitly encoded sRGB with an unambiguous bit depth."""
    pixels = np.asanyarray(pixels)
    if pixels.ndim == 2:
        pixels = pixels[..., None]
    if srgb:
        pixels = np.where(pixels < 0.0031308, pixels * 12.92,
                          1.055 * np.maximum(pixels, 0) ** (1 / 2.4) - 0.055)
    maximum = (1 << depth) - 1
    array = np.rint(np.clip(pixels[::-1], 0, 1) * maximum).astype(
        np.uint8 if depth == 8 else ">u2"
    )
    codec = {1: 0, 3: 2, 4: 6}[array.shape[2]]
    scanlines = b"".join(b"\0" + row.tobytes() for row in array)

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as file:
        file.write(b"\x89PNG\r\n\x1a\n")
        file.write(chunk(b"IHDR", struct.pack(">IIBBBBB", array.shape[1], array.shape[0],
                                             depth, codec, 0, 0, 0)))
        if srgb:
            file.write(chunk(b"sRGB", b"\0"))
        file.write(chunk(b"IDAT", zlib.compress(scanlines, 6)))
        file.write(chunk(b"IEND", b""))


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def smoothstep(start, end, value):
    t = np.clip((value - start) / (end - start), 0, 1)
    return t * t * (3 - 2 * t)


def normalized(vector):
    return vector / np.maximum(1e-12, np.linalg.norm(vector, axis=-1, keepdims=True))


def blend(a, b, weight):
    return np.asarray(a) + (np.asarray(b) - np.asarray(a)) * weight[..., None]


def noise(p, frequency, seed):
    """Three-dimensional value noise. Input is in metres, frequency in m^-1."""
    xyz = p * frequency
    cell = np.floor(xyz)
    fraction = xyz - cell
    x, y, z = np.moveaxis(fraction * fraction * (3 - 2 * fraction), -1, 0)
    key = cell @ np.array([161.9, 87.37, 293.55]) + seed * 0.712
    total = np.zeros_like(x)
    for i in range(8):
        offset = (161.9 if i & 1 else 0) + (87.37 if i & 2 else 0) + (293.55 if i & 4 else 0)
        value = np.sin(key + offset) * 43758.5453
        total += (value - np.floor(value)) * (x if i & 1 else 1 - x) * (
            y if i & 2 else 1 - y
        ) * (z if i & 4 else 1 - z)
    return total


def soft_min(a, b, radius):
    return np.minimum(a, b) - np.maximum(radius - np.abs(a - b), 0) ** 2 / (4 * radius)


def sphere(theta, phi):
    return np.stack((np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)), axis=-1)


class Pebble:
    def __init__(self, index, info, seed):
        self.index = index
        self.key = info["key"]
        self.mm = np.array(info["dimensions_mm"], dtype=float)
        self.seed = int(hashlib.sha256(f"GEO-077:{VERSION}:{seed}:{self.key}".encode()).hexdigest()[:7], 16)
        self.phase = (self.seed % 10000) / 10000 * math.tau
        theta, phi = np.meshgrid(np.linspace(0, math.pi, 151),
                                 np.linspace(0, math.tau, 288, endpoint=False))
        samples = self.outline(sphere(theta, phi))
        self.low = samples.min(axis=(0, 1))
        self.high = samples.max(axis=(0, 1))

    def outline(self, direction, sculpt=1):
        """Unequal dome, softened fracture across one shoulder and a worn lower pan."""
        nx, ny, nz = np.moveaxis(direction, -1, 0)
        phi = np.arctan2(ny, nx)
        angular = [0.86, 0.91, 0.98][self.index]
        surface = np.sign(direction) * np.abs(direction) ** angular
        x, y, z = np.moveaxis(surface, -1, 0)
        breadth = 1 + .083 * np.sin(3 * phi + self.phase) * (1 - nz * nz) + .065 * nx * nz
        x = x * breadth - .11 * nz + .055 * ny * nz
        y = y * breadth + .102 * nx * nz - .052 * nx * nx
        z = z + .119 * nx - .093 * ny + .062 * nx * ny + .065 * np.cos(4 * phi - .8) * (1 - nz * nz)

        # A tiny curved break truncates the shoulder; farther away the stone stays rolled.
        face_weight = smoothstep(-.40, .40, nx) * smoothstep(.60, -.33, ny)
        chip_plane = .46 - .35 * nx + .19 * ny + .27 * ny * ny
        chip_radius = [.064, .22, .134][self.index]
        z += (soft_min(z, chip_plane, chip_radius) - z) * .69 * face_weight
        side_limit = .835 + .20 * z - .095 * x
        y = y + (soft_min(y, side_limit, .17) - y) * smoothstep(-.72, .53, nx) * .72

        # Wear pockets are individual and shallow, with no regular cellular pattern.
        for center, width, depth in (
            ((-.46, -.39, .80), .155, .083),
            ((.42, .61, .66), .135, .068),
            ((.64, -.69, .36), .103, .052),
            ((-.73, .50, .47), .186, .042),
        ):
            center = np.roll(center, self.index) if self.index else center
            center = normalized(np.array(center))
            pit = np.exp(-np.sum((direction - center) ** 2, axis=-1) / (2 * width * width))
            strength = depth * (.63 + .37 * sculpt)
            x -= strength * pit * nx
            y -= strength * pit * ny
            z -= strength * pit * nz

        foot = [-.67, -.59, -.71][self.index] + .065 * x - .037 * y + .021 * np.sin(4 * y + .5)
        z = -soft_min(-z, -foot, .093)
        return np.stack((x, y, z), axis=-1)

    def point(self, direction, sculpt=1):
        local = (self.outline(direction, sculpt) - self.low) / (self.high - self.low)
        return (local - [.5, .5, 0]) * self.mm * .001

    def uv(self, theta, phi, lower):
        cx, cy, radius = CHARTS[lower]
        angle = math.pi - theta if lower else theta
        limit = math.pi - SPLIT if lower else SPLIT
        rho = math.tan(angle * .5) / math.tan(limit * .5)
        u = cx + radius * rho * math.cos(phi)
        v = cy + (-1 if lower else 1) * radius * rho * math.sin(phi)
        return ((u + self.index % 2) * .5, (v + self.index // 2) * .5)

    def mesh(self, segments, hemisphere_rings, sculpt):
        top_angles = np.linspace(0, SPLIT, hemisphere_rings[0] + 1)[1:]
        bottom_angles = np.linspace(SPLIT, math.pi, hemisphere_rings[1] + 1)[1:-1]
        angles = np.concatenate((top_angles, bottom_angles))
        azimuth = np.linspace(0, math.tau, segments, endpoint=False)
        theta, phi = np.meshgrid(angles, azimuth, indexing="ij")
        points = self.point(sphere(theta, phi), sculpt).reshape(-1, 3).tolist()
        points += [self.point(np.array(axis), sculpt).tolist() for axis in ((0, 0, 1), (0, 0, -1))]
        vertices = np.array(points)
        minimum, maximum = vertices.min(axis=0), vertices.max(axis=0)
        vertices = (vertices - minimum) / (maximum - minimum) * self.mm * .001 - self.mm * [.0005, .0005, 0]
        uvs = []
        triangles = []

        def triangle(indices, lower):
            triangles.append(indices)
            values = []
            for index in indices:
                if index >= cap:
                    values.append(self.uv(math.pi if index == cap + 1 else 0, 0, lower))
                else:
                    values.append(self.uv(angles[index // segments], azimuth[index % segments], lower))
            uvs.append(values)

        cap = len(vertices) - 2
        for column in range(segments):
            next_column = (column + 1) % segments
            triangle((cap, column, next_column), False)
            for row in range(len(angles) - 1):
                a, b = row * segments + column, row * segments + next_column
                c, d = (row + 1) * segments + column, (row + 1) * segments + next_column
                lower = row >= len(top_angles) - 1
                triangle((a, c, d), lower)
                triangle((a, d, b), lower)
            triangle((cap + 1, (len(angles) - 1) * segments + next_column,
                      (len(angles) - 1) * segments + column), True)
        return vertices, np.array(triangles), np.array(uvs)


def quartz_fields(pebble, positions):
    seed = pebble.seed % 10000
    broad = noise(positions, 115, seed)
    cloudy = noise(positions * [1.0, 1.63, 1.9], 235, seed + 9)
    crystals = noise(positions * [1.2, 1, 1.1], 840, seed + 15)
    fine = noise(positions, 2350, seed + 22)
    fines = smoothstep(.44, .75, .73 * fine + .27 * crystals)
    sparks = smoothstep(.69, .85, noise(positions * [1, 1.45, .90], 3600, seed + 39))
    skins = smoothstep(.43, .73, noise(positions * [1, 1.8, .83], 139, seed + 18))
    oxide = skins * smoothstep(.29, .71, cloudy)
    light = smoothstep(.27, .79, .53 * broad + .30 * cloudy + .17 * crystals)
    light = np.clip(light + [0.02, -.10, .22][pebble.index], 0, 1)
    color = blend([.266, .253, .233], [.59, .578, .544], light)
    color = blend(color, [0.267, .208, .15], .49 * oxide)
    color *= (.85 + .14 * crystals + .19 * fines + .095 * sparks)[..., None]
    roughness = np.clip(.655 + .131 * skins - .114 * light + .074 * crystals - .053 * sparks, .50, .79)
    microheight = (.00018 * (crystals - .5) + .000098 * (fines - .5)
                   + .00013 * (cloudy - .5)) * (1 - light * .33)
    ao = .98 - .14 * smoothstep(.52, .78, (1 - crystals) * .63 + skins * .37)
    return color, roughness, microheight, ao


def bake_clasts(pebbles, master_dir, game_dir):
    base = np.full((ATLAS_SIZE, ATLAS_SIZE, 3), .345)
    normal = np.empty_like(base)
    normal[:] = (.5, .5, 1)
    roughness = np.full(base.shape[:2], .67)
    height = np.zeros(base.shape[:2])
    ao = np.full_like(roughness, .98)

    for pebble in pebbles:
        for lower, (cx, cy, radius) in enumerate(CHARTS):
            cx, cy = ((cx + pebble.index % 2) / 2, (cy + pebble.index // 2) / 2)
            radius *= .5
            padding = 12 / ATLAS_SIZE
            area = tuple(slice(math.floor((coord - radius - padding) * ATLAS_SIZE),
                               math.ceil((coord + radius + padding) * ATLAS_SIZE)) for coord in (cy, cx))
            yy, xx = np.mgrid[area[0], area[1]]
            u, v = (xx + .5) / ATLAS_SIZE - cx, (yy + .5) / ATLAS_SIZE - cy
            dist = np.hypot(u, v)
            extend = radius / np.maximum(radius, dist)
            u, v = u * extend, v * extend
            valid = dist <= radius + padding

            def point(chart_u, chart_v):
                angle = 2 * np.arctan(np.hypot(chart_u, chart_v) / radius
                                      * math.tan((math.pi - SPLIT if lower else SPLIT) * .5))
                theta = math.pi - angle if lower else angle
                phi = np.arctan2(-chart_v if lower else chart_v, chart_u)
                return pebble.point(sphere(theta, phi))

            pos = point(u, v)
            du = 1 / ATLAS_SIZE
            pu, pv = point(u + du, v), point(u, v + du)
            t = normalized(pu - pos)
            n = normalized(np.cross(pu - pos, pv - pos))
            b = normalized(np.cross(n, t))
            c, r, h, a = quartz_fields(pebble, pos)
            huv_x = quartz_fields(pebble, pu)[2] - h
            huv_y = quartz_fields(pebble, pv)[2] - h
            slope_x = -huv_x / np.maximum(1e-8, np.linalg.norm(pu - pos, axis=-1))
            slope_y = -(huv_y + slope_x * np.sum((pv - pos) * t, axis=-1)) / np.maximum(
                1e-8, np.sum((pv - pos) * b, axis=-1)
            )
            bump = normalized(np.stack((slope_x, slope_y, np.ones_like(slope_x)), axis=-1))
            base[area][valid], roughness[area][valid] = c[valid], r[valid]
            normal[area][valid], height[area][valid], ao[area][valid] = .5 + .5 * bump[valid], h[valid], a[valid]

    for key, data, srgb, depth in (
        ("BaseColor", base, True, 8), ("Normal", normal, False, 8),
        ("Roughness", roughness, False, 8), ("MicroHeight", .5 + height / .00036, False, 16),
        ("AO", ao, False, 8),
    ):
        write_png(master_dir / f"Clasts_{key}.png", data, srgb=srgb, depth=depth)

    write_runtime_maps(game_dir, "Clasts", base, normal, ao, roughness)
    return base, roughness, ao


def write_runtime_maps(folder, key, base, normal, ao, roughness):
    write_png(folder / f"T_GEO077_{key}_BaseColor.png", base, srgb=True)
    write_png(folder / f"T_GEO077_{key}_Normal.png", normal)
    mask = np.stack((np.zeros_like(ao), ao, np.zeros_like(ao), 1 - roughness), axis=-1)
    write_png(folder / f"T_GEO077_{key}_Mask.png", mask)


def bed_height(x, y):
    return .031 * y + .0021 * np.sin(18 * x + 7 * y) + .0013 * np.sin(28 * y - 9 * x)


def exported_bed_height(x, y, layout):
    sx, sy = layout["width_m"], layout["depth_m"]
    dx, dy = sx / (BED_COLS - 1), sy / (BED_ROWS - 1)
    low_x = np.floor((x + sx / 2) / dx) * dx - sx / 2
    low_y = np.floor((y + sy / 2) / dy) * dy - sy / 2
    u, v = (x - low_x) / dx, (y - low_y) / dy
    a, d = bed_height(low_x, low_y), bed_height(low_x + dx, low_y + dy)
    b, c = bed_height(low_x + dx, low_y), bed_height(low_x, low_y + dy)
    return np.where(u >= v, (1-u)*a + (u-v)*b + v*d, (1-v)*a + (v-u)*c + u*d)


def field_values(u, v):
    edge = .48 + .087 * np.sin(6.7 * u - 1.4) + .05 * np.sin(15 * u + .3)
    flow = np.clip(.08 + .9 * smoothstep(.49, .03, v - edge + .22), 0, 1)
    pockets = (.48 * np.exp(-((u - .25) / .17)**2 - ((v - .49) / .28)**2)
               + .65 * np.exp(-((u - .69) / .24)**2 - ((v - .63) / .20)**2)
               + .12 * (.5 + .5 * np.sin(20 * u + 7 * v)))
    deposition = np.clip(pockets * (1 - .5 * flow) + .07, 0, 1)
    wet = smoothstep(edge + .22, edge - .19, v)
    buffer = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v))
    allowable = smoothstep(.05, .14, buffer)
    return np.stack((flow, deposition, wet, allowable), axis=-1)


def wet_tint(value):
    return 1 - .236 * value


def place(layout, pebbles, meshes, seed, fields):
    rng = np.random.default_rng(seed)
    width, length = layout["width_m"], layout["depth_m"]
    result = []
    min_b, max_b = 100.0, 0.0
    for _ in range(22000):
        u, v = rng.uniform(.048, .952, 2)
        i, j = np.minimum((np.array([v, u]) * fields.shape[0]).astype(int), fields.shape[0] - 1)
        flow, deposit, wet, access = fields[i, j]
        if rng.random() > access * deposit**1.32 * (1 - .73 * flow):
            continue
        index = int(rng.choice(len(pebbles), p=[.46, .32, .22]))
        pebble = pebbles[index]
        scale = np.interp(deposit, [0, .73], [layout["scale_range"][0], 1.0]) + rng.uniform(-.10, .10)
        scale = np.clip(scale, *layout["scale_range"])
        intermediate = float(pebble.mm[1] * scale)
        if not 16 <= intermediate < 32:
            continue
        x, y = (u - .5) * width, (v - .5) * length
        yaw = rng.uniform(-math.pi, math.pi)
        if deposit > .40 and rng.random() < .32:
            yaw = rng.normal(.18, .5) + rng.integers(2) * math.pi
        s, c = math.sin(yaw), math.cos(yaw)
        vertices, triangles, uv = meshes[index]
        rotated = vertices * scale @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
        # Match the local tangent plane and push the broad worn foot into the fine matrix.
        bed = float(bed_height(x, y))
        dhx = (bed_height(x + .0001, y) - bed) / .0001
        dhy = (bed_height(x, y + .0001) - bed) / .0001
        burial = .00135 + .0031 * deposit + rng.uniform(0, .0009)
        rotated[:, 2] += rotated[:, 0] * dhx + rotated[:, 1] * dhy
        xy = rotated[:, :2]
        position = np.array([x, y])
        reach = float(np.max(np.linalg.norm(xy, axis=1)))
        clear = True
        for stone in result:
            displacement = stone["position"] - position
            distance = np.linalg.norm(displacement)
            if distance > reach + stone["reach"] + .008:
                continue
            axis = displacement / max(distance, 1e-9)
            gap = distance - float(max(xy @ axis)) - float(max(stone["xy"] @ -axis))
            if gap < .00065:
                clear = False
                break
        if not clear:
            continue
        if abs(x) + reach > width / 2 or abs(y) + reach > length / 2:
            continue
        rotated = rotated + [x, y, bed - burial]
        uv_mid = layout["wet_thresholds"]
        wet_index = 0 if wet < uv_mid[0] else (1 if wet < uv_mid[1] else 2)
        depths = exported_bed_height(rotated[:, 0], rotated[:, 1], layout) - rotated[:, 2]
        result.append(dict(
            index=index, key=pebble.key, position=position, reach=reach, xy=xy,
            rotated=rotated, triangles=triangles, uv=uv, b=intermediate, yaw=yaw,
            flow=flow, deposit=deposit, wet=wet, wet_index=wet_index, scale=scale,
            burial=burial, support_vertices=int(np.count_nonzero(depths > 0)),
            submerged_min=float(depths.min()), submerged_max=float(depths.max()),
        ))
        min_b, max_b = min(min_b, intermediate), max(max_b, intermediate)
        if len(result) == layout["desired_count"]:
            break
    if len(result) != layout["desired_count"] or any(s["support_vertices"] < 6 for s in result):
        raise RuntimeError(f"Placement or support incomplete, {len(result)} stones")
    return result, [min_b, max_b]


def raster_pebbles(stones, layout):
    """Top projection of the actually exported triangles and UVs, with a depth test."""
    size = PATCH_SIZE
    depth = np.full((size, size), -np.inf)
    uv_out = np.zeros((size, size, 2))
    wet_out = np.zeros((size, size), dtype=np.int16)
    for stone in stones:
        xy = (stone["rotated"][:, :2] / [layout["width_m"], layout["depth_m"]] + .5) * size - .5
        for face, face_uv in zip(stone["triangles"], stone["uv"]):
            a, b, c = xy[face]
            ax, ay = np.maximum(0, np.ceil(np.min((a, b, c), axis=0))).astype(int)
            bx, by = np.minimum(size - 1, np.floor(np.max((a, b, c), axis=0))).astype(int)
            if bx < ax or by < ay:
                continue
            ab, ac = b - a, c - a
            denominator = ab[0] * ac[1] - ab[1] * ac[0]
            if denominator <= 1e-9:
                continue
            yy, xx = np.mgrid[ay:by+1, ax:bx+1]
            qx, qy = xx - a[0], yy - a[1]
            w1 = (qx * ac[1] - qy * ac[0]) / denominator
            w2 = (ab[0] * qy - ab[1] * qx) / denominator
            w0 = 1 - w1 - w2
            weights = np.stack((w0, w1, w2), axis=-1)
            z = weights @ stone["rotated"][face, 2]
            area = np.s_[ay:by+1, ax:bx+1]
            filter_mask = (weights.min(axis=-1) >= -1e-8) & (depth[area] < z)
            depth[area][filter_mask] = z[filter_mask]
            uv_out[area][filter_mask] = (weights @ face_uv)[filter_mask]
            wet_out[area][filter_mask] = stone["wet_index"]
    return depth, uv_out, wet_out


def section_evidence(stones, layout):
    """Intersect the actual LOD0 triangles with one cross section through the deposit."""
    candidates = np.linspace(-.11, .11, 33)
    spans = [(stone["rotated"][:, 1].min(), stone["rotated"][:, 1].max()) for stone in stones]
    y = float(max(candidates, key=lambda plane: sum(lo < plane < hi for lo, hi in spans)))
    lines = []
    for stone, (lo, hi) in zip(stones, spans):
        if not lo < y < hi:
            continue
        segments = []
        for face in stone["rotated"][stone["triangles"]]:
            points = []
            for a, b in zip(face, np.roll(face, -1, axis=0)):
                if (a[1] > y) != (b[1] > y):
                    p = a + (b - a) * (y - a[1]) / (b[1] - a[1])
                    points.append([float(p[0]), float(p[2])])
            if len(points) == 2:
                segments.append(points)
        if segments:
            lines.append({"variant": stone["key"], "wetness_state": stone["wet_index"],
                          "segments_xz_m": segments})
    xs = np.linspace(-layout["width_m"] / 2, layout["width_m"] / 2, 501)
    return {
        "section_y_m": y, "axes": "Blender X / Z in meters", 
        "bed_xz_m": np.stack((xs, exported_bed_height(xs, y, layout)), axis=-1).tolist(),
        "clasts": lines,
    }


def normal_from_height(height, x_spacing, y_spacing):
    dy, dx = np.gradient(height, y_spacing, x_spacing)
    normal = normalized(np.stack((-dx, -dy, np.ones_like(height)), axis=-1))
    return .5 + .5 * normal


def bake_patch(stones, layout, atlas, out, masters):
    size = PATCH_SIZE
    y, x = np.mgrid[0:size, 0:size]
    u, v = (x + .5) / size, (y + .5) / size
    sx, sy = layout["width_m"], layout["depth_m"]
    scene_x, scene_y = (u - .5) * sx, (v - .5) * sy
    surface = exported_bed_height(scene_x, scene_y, layout)
    uv3 = np.stack((scene_x, scene_y, np.zeros_like(u)), axis=-1)
    coarse = noise(uv3, 83, 295)
    grain = noise(uv3, 498, 62)
    sand = smoothstep(.1, .9, .3 * coarse + .70 * grain)
    dust = .45 + .55 * field_values(u, v)[..., 1]
    bank_wet = field_values(u, v)[..., 2]
    base = blend([.154, .134, .109], [.301, .266, .212], sand)
    base *= ((.93 + .14 * dust) * (1 - .225 * bank_wet))[..., None]
    roughness = .79 + .10 * coarse - .10 * bank_wet
    ao = .95 + .05 * coarse
    detail = .00036 * (grain - .5) + .00052 * (coarse - .5)
    normal = normal_from_height(detail, sx / size, sy / size)
    write_runtime_maps(out, "Matrix", base, normal, ao, roughness)

    depth, stone_uv, wet_state = raster_pebbles(stones, layout)
    visible = depth > surface
    local_relief = np.maximum(0, depth - surface)
    uv_pixel = np.minimum(ATLAS_SIZE - 1, np.floor(stone_uv * ATLAS_SIZE).astype(int))
    axs = uv_pixel[visible, 1], uv_pixel[visible, 0]
    wet = np.array(layout["wet_states"])[wet_state[visible]]
    clast_base, clast_roughness, clast_ao = atlas
    base[visible] = clast_base[axs] * wet_tint(wet[:, None])
    roughness[visible] = clast_roughness[axs] * (1 - .236 * wet)
    ao[visible] = clast_ao[axs]
    # Suppress the sharp, sub-pixel silhouette in the relief representation.
    padded = np.pad(local_relief, 2, mode="edge")
    relief = sum(padded[j:j + size, i:i + size] * a * b
                 for j, a in enumerate([1, 4, 6, 4, 1])
                 for i, b in enumerate([1, 4, 6, 4, 1])) / 256
    normal = normal_from_height(relief * .36 + detail * .48, sx / size, sy / size)
    write_runtime_maps(out, "Relief", base, normal, ao, roughness)
    write_png(masters / "Patch_ReliefHeight.png", relief / .025, depth=16)
    return float(visible.mean())


def collection(scene, name):
    col = bpy.data.collections.new(name)
    scene.collection.children.link(col)
    return col


def mesh_object(name, vertices, faces, col, material=None, uv=None, smooth=True):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    assert not mesh.validate(verbose=True), name
    if uv is not None:
        layer = mesh.uv_layers.new(name="UV0")
        layer.data.foreach_set("uv", np.asarray(uv, dtype=np.float32).reshape(-1))
    if material:
        mesh.materials.append(material)
    for polygon in mesh.polygons:
        polygon.use_smooth = smooth
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    return obj


def copy_object(obj, name, col, location):
    clone = obj.copy()
    clone.name = name
    clone.location = location
    col.objects.link(clone)
    return clone


def simple_material(name, color, roughness):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1)
    material.use_nodes = True
    shader = material.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Roughness"].default_value = roughness
    return material


def quartz_material(name, paths, wetness):
    material = simple_material(name, (.37, .34, .31), .65)
    tree = material.node_tree
    shader = tree.nodes.get("Principled BSDF")
    shader.location = (370, 175)
    shader.inputs["IOR"].default_value = 1.46
    shader.inputs["Coat Weight"].default_value = 0
    tree.nodes.get("Material Output").location = (710, 175)

    def texture(key, x, y, data=False):
        node = tree.nodes.new("ShaderNodeTexImage")
        node.label = key
        node.location = (x, y)
        node.image = bpy.data.images.load(str(paths / f"Clasts_{key}.png"), check_existing=True)
        if data:
            node.image.colorspace_settings.name = "Non-Color"
        return node

    base = texture("BaseColor", -625, 245).outputs["Color"]
    rough = texture("Roughness", -625, -45, data=True).outputs["Color"]
    wet = tree.nodes.new("ShaderNodeValue")
    wet.name = wet.label = "Wetness (laboratory 0–1)"
    wet.location = (-590, -590)
    wet.outputs[0].default_value = wetness

    def wet_response(base_value, coefficient, y):
        multiply = tree.nodes.new("ShaderNodeMath")
        multiply.operation = "MULTIPLY_ADD"
        multiply.inputs[1].default_value = coefficient
        multiply.inputs[2].default_value = base_value
        multiply.location = (-355, y)
        tree.links.new(wet.outputs[0], multiply.inputs[0])
        return multiply.outputs[0]

    tint = tree.nodes.new("ShaderNodeMixRGB")
    tint.blend_type = "MULTIPLY"
    tint.inputs[0].default_value = 1
    tint.location = (30, 246)
    tree.links.new(base, tint.inputs[1])
    tree.links.new(wet_response(1, -.236, 220), tint.inputs[2])
    tree.links.new(tint.outputs[0], shader.inputs["Base Color"])

    roughness = tree.nodes.new("ShaderNodeMath")
    roughness.operation = "ADD"
    roughness.location = (30, -10)
    roughness.use_clamp = True
    tree.links.new(rough, roughness.inputs[0])
    tree.links.new(wet_response(0, -.178, -10), roughness.inputs[1])
    tree.links.new(roughness.outputs[0], shader.inputs["Roughness"])

    normal = tree.nodes.new("ShaderNodeNormalMap")
    normal.location = (30, -250)
    normal.inputs["Strength"].default_value = CLAST_NORMAL_STRENGTH
    tree.links.new(texture("Normal", -625, -320, data=True).outputs["Color"], normal.inputs["Color"])
    tree.links.new(normal.outputs[0], shader.inputs["Normal"])
    return material


def patch_material(name, key, folder):
    material = simple_material(name, (.23, .21, .17), .83)
    tree = material.node_tree
    shader = tree.nodes.get("Principled BSDF")
    for which, data, y in (("BaseColor", False, 220), ("Normal", True, -80)):
        node = tree.nodes.new("ShaderNodeTexImage")
        node.label = which
        node.location = (-560, y)
        node.image = bpy.data.images.load(str(folder / f"T_GEO077_{key}_{which}.png"), check_existing=True)
        if data:
            node.image.colorspace_settings.name = "Non-Color"
            normal = tree.nodes.new("ShaderNodeNormalMap")
            tree.links.new(node.outputs["Color"], normal.inputs["Color"])
            tree.links.new(normal.outputs[0], shader.inputs["Normal"])
        else:
            tree.links.new(node.outputs["Color"], shader.inputs["Base Color"])
    return material


def bed_mesh(layout):
    cols, rows = BED_COLS, BED_ROWS
    u, v = np.meshgrid(np.linspace(0, 1, cols), np.linspace(0, 1, rows))
    x, y = (u - .5) * layout["width_m"], (v - .5) * layout["depth_m"]
    vertices = np.stack((x, y, bed_height(x, y)), axis=-1).reshape(-1, 3)
    uv = np.stack((u, v), axis=-1).reshape(-1, 2)
    triangles = []
    for row in range(rows - 1):
        for col in range(cols - 1):
            a = row * cols + col
            triangles.extend(((a, a + 1, a + cols + 1), (a, a + cols + 1, a + cols)))
    triangles = np.array(triangles)
    return vertices, triangles, uv[triangles]


def group_mesh(stones):
    vertices, triangles, uv = [], [], []
    offset = 0
    for entry in stones:
        vertices.append(entry["rotated"])
        triangles.append(entry["triangles"] + offset)
        uv.append(entry["uv"])
        offset += len(entry["rotated"])
    return np.concatenate(vertices), np.concatenate(triangles), np.concatenate(uv)


def export_fbx(path, objects):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.hide_set(False)
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    selected = list(bpy.context.selected_objects)
    assert set(objects) == set(selected) and all(o.type == "MESH" for o in selected)
    path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=str(path), use_selection=True, object_types={"MESH"},
        global_scale=1, apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS",
        axis_forward="-Z", axis_up="Y", use_mesh_modifiers=True,
        add_leaf_bones=False, bake_anim=False, use_tspace=True,
        mesh_smooth_type="OFF", path_mode="STRIP",
    )
    return [{"name": obj.name, "triangles": len(obj.data.polygons),
             "blender_xyz_mm": [round(float(axis) * 1000, 4) for axis in obj.dimensions],
             "pivot_m": list(obj.location), "material_slots": len(obj.material_slots)}
            for obj in objects]


def verify_fbx(path, expected, parent_scene):
    imported_scene = bpy.data.scenes.new("FBX round trip")
    window = bpy.context.window
    window.scene = imported_scene
    bpy.ops.import_scene.fbx(filepath=str(path), use_custom_normals=True)
    found = {obj.name.rsplit(".", 1)[0]: obj for obj in imported_scene.objects}
    if set(found) != {item["name"] for item in expected} or any(obj.type != "MESH" for obj in found.values()):
        raise RuntimeError(f"Unexpected objects after reopening {path.name}: {list(found)}")
    measured = []
    for item in expected:
        obj = found[item["name"]]
        bpy.context.view_layer.update()
        xyz_mm = [1000 * float(axis) for axis in obj.dimensions]
        if max(abs(x - y) for x, y in zip(xyz_mm, item["blender_xyz_mm"])) > .075:
            raise RuntimeError(f"Scale mismatch after reopening {obj.name}: {xyz_mm}, {item}")
        if len(obj.data.polygons) != item["triangles"] or len(obj.data.uv_layers) != 1:
            raise RuntimeError(f"Geometry/UV mismatch after reopening {obj.name}")
        measured.append(dict(item, reimport_xyz_mm=[round(v, 4) for v in xyz_mm]))
    window.scene = parent_scene
    for obj in list(imported_scene.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.scenes.remove(imported_scene)
    return measured


def flat_quad(name, col, center, size, material):
    x, y, z = center
    a, b = size[0] / 2, size[1] / 2
    return mesh_object(name, [(x-a,y-b,z), (x+a,y-b,z), (x+a,y+b,z), (x-a,y+b,z)],
                       [(0,1,2,3)], col, material, smooth=False)


def point_at(obj, focal_point, axis="-Z", up="Y"):
    obj.rotation_euler = (Vector(focal_point) - obj.location).to_track_quat(axis, up).to_euler()


def camera(col, name, location, look, ortho):
    data = bpy.data.cameras.new(name)
    data.type = "ORTHO"
    data.ortho_scale = ortho
    data.clip_start, data.clip_end = .001, 12
    obj = bpy.data.objects.new(name, data)
    col.objects.link(obj)
    obj.location = location
    point_at(obj, look)
    return obj


def light(col, name, position, power, size, target):
    data = bpy.data.lights.new(name, "AREA")
    data.energy, data.shape, data.size = power, "DISK", size
    obj = bpy.data.objects.new(name, data)
    col.objects.link(obj)
    obj.location = position
    point_at(obj, target)
    return obj


def ruler(col, left, y, matte, ink):
    flat_quad("Ruler 0–50 mm", col, (left + .025, y, .00004), (.053, .0045), matte)
    for i in range(51):
        length = .00245 if i % 10 == 0 else (.0016 if i % 5 == 0 else .00083)
        flat_quad(f"Ruler tick {i:02} mm", col, (left + i * .001, y + .0018 - length / 2, .0001),
                  (.00017, length), ink)
        if i % 10 == 0:
            text = bpy.data.curves.new(f"Ruler label {i}", "FONT")
            text.body = str(i)
            text.align_x, text.size = "CENTER", .00125
            text.materials.append(ink)
            obj = bpy.data.objects.new(f"Ruler label {i}", text)
            obj.location = left + i * .001, y - .00151, .00012
            col.objects.link(obj)


def render_options(scene):
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.length_unit = "MILLIMETERS"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 5
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x, scene.render.resolution_y = 1400, 950
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0
    scene.render.film_transparent = False
    world = bpy.data.worlds.new("Neutral white studio")
    scene.world = world
    world.use_nodes = True
    tree = world.node_tree
    ambient = tree.nodes["Background"]
    ambient.inputs["Color"].default_value = (1, 1, 1, 1)
    ambient.inputs["Strength"].default_value = .76
    camera_ray = tree.nodes.new("ShaderNodeLightPath")
    backdrop = tree.nodes.new("ShaderNodeBackground")
    backdrop.inputs["Color"].default_value = (1, 1, 1, 1)
    backdrop.inputs["Strength"].default_value = 1
    mix = tree.nodes.new("ShaderNodeMixShader")
    tree.links.new(camera_ray.outputs["Is Camera Ray"], mix.inputs[0])
    tree.links.new(ambient.outputs[0], mix.inputs[1])
    tree.links.new(backdrop.outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], tree.nodes["World Output"].inputs["Surface"])


def studio_scene(low, high, dry):
    scene = bpy.data.scenes.new("GEO-077 White Studio")
    render_options(scene)
    setup = collection(scene, "STUDIO")
    base_col = collection(scene, "STUDIO_PLATE")
    group = collection(scene, "STUDIO_VARIANTS")
    guide = collection(scene, "STUDIO_SCALE")
    matte = simple_material("Studio white matte", (.94, .94, .94), .93)
    ink = simple_material("Scale markings", (.04, .039, .035), .9)
    flat_quad("White matte plate", base_col, (0, 0, -.00018), (2, 2), matte)
    ruler(guide, -.025, -.026, matte, ink)
    hero = copy_object(high[0], "Studio quartz pebble", setup, (0, 0, 0))
    alt_locations = ((-.049, .002, 0), (0, -.005, 0), (.048, .007, 0))
    for obj, loc, turn in zip(high, alt_locations, (.16, -.29, .25)):
        child = copy_object(obj, f"Studio {obj.name}", group, loc)
        child.rotation_euler.z = turn
    wire = copy_object(low[0], "Studio LOD0 topology", setup, (0, 0, 0))
    key = light(setup, "Diffuse key", (-.11, -.09, .19), .235, .22, (0, 0, 0))
    fill = light(setup, "Diffuse fill", (.11, .05, .13), .068, .20, (0, 0, 0))
    skim = light(setup, "Raking key", (-.135, -.043, .033), .093, .072, (0, 0, .006))
    skim.hide_render = True
    cameras = {
        "three-quarter": camera(setup, "01 Three-quarter", (.079, -.125, .095), (0, 0, .0065), .068),
        "top": camera(setup, "02 Top a/b", (0, -.008, .22), (0, -.008, 0), .068),
        "front": camera(setup, "03 Profile a/c", (0, -.22, .0085), (0, 0, .0085), .062),
        "side": camera(setup, "04 Side b/c", (.23, 0, .010), (0, 0, .010), .050),
        "rear": camera(setup, "05 Rear", (-.065, .14, .055), (0, 0, .008), .060),
        "bottom": camera(setup, "06 Support from below", (.035, -.075, -.113), (0, 0, .006), .058),
        "macro": camera(setup, "07 Macro", (.028, -.090, .060), (.0015, -.008, .005), .063),
        "variants": camera(setup, "08 Variants", (.032, -.22, .24), (0, 0, .009), .154),
    }
    scene.camera = cameras["three-quarter"]
    clay = simple_material("Matte neutral gray clay", (.30, .30, .30), .88)
    clay.use_fake_user = True
    wire_mat = simple_material("LOD0 triangulation", (.37, .37, .37), .9)
    tree = wire_mat.node_tree
    edges = tree.nodes.new("ShaderNodeWireframe")
    edges.use_pixel_size, edges.inputs["Size"].default_value = True, .95
    mix = tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (.44, .44, .44, 1)
    mix.inputs[2].default_value = (.025, .030, .034, 1)
    tree.links.new(edges.outputs[0], mix.inputs[0])
    tree.links.new(mix.outputs[0], tree.nodes["Principled BSDF"].inputs["Base Color"])

    def settings(which, *, state=0, rake=False, mode="material", scale=False, variants=False):
        scene.camera = cameras[which]
        hero.hide_render = mode == "wireframe" or variants
        wire.hide_render = mode != "wireframe"
        guide.hide_render = not scale
        group.hide_render = not variants
        base_col.hide_render = which == "bottom"
        key.hide_render, fill.hide_render, skim.hide_render = rake, rake, not rake
        scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = .61 if rake else .76
        dry.node_tree.nodes["Wetness (laboratory 0–1)"].outputs[0].default_value = state
        hero.material_slots[0].link = "OBJECT"
        hero.material_slots[0].material = clay if mode == "clay" else dry
        wire.material_slots[0].link = "OBJECT"
        wire.material_slots[0].material = wire_mat

    settings("three-quarter")
    for obj in [wire, *group.objects, *guide.objects]:
        obj.hide_set(True, view_layer=scene.view_layers[0])
    scene["protocol"] = "LGT-035 studio diffus / LGT-036 rasant. Cotes millimétriques, exposition fixe."
    return scene, settings, cameras


def render_studio(scene, settings, cameras, destination):
    destination.mkdir(parents=True, exist_ok=True)
    bpy.context.window.scene = scene
    try:
        cycles = bpy.context.preferences.addons["cycles"].preferences
        cycles.compute_device_type = "OPTIX"
        cycles.refresh_devices()
        for device in cycles.devices:
            device.use = device.type == "OPTIX"
        if any(device.use for device in cycles.devices):
            scene.cycles.device = "GPU"
    except (AttributeError, RuntimeError, TypeError):
        pass
    cases = [
        ("01_Studio_Dry", "three-quarter", {}),
        ("02_Profile_Top", "top", {"scale": True}),
        ("03_Profile_Front", "front", {}),
        ("04_Profile_Side", "side", {}),
        ("05_Rear", "rear", {}),
        ("06_Support", "bottom", {"mode": "clay"}),
        ("07_Macro_Ruler", "macro", {"scale": True}),
        ("08_Variants", "variants", {"variants": True}),
        ("09_Clay", "three-quarter", {"mode": "clay"}),
        ("10_Wireframe", "three-quarter", {"mode": "wireframe"}),
        ("11_Diffuse_Wet", "three-quarter", {"state": 1}),
        ("12_Raking_Dry", "three-quarter", {"rake": True}),
        ("13_Raking_Wet", "three-quarter", {"rake": True, "state": 1}),
    ]
    metadata = {}
    for filename, view, kwargs in cases:
        settings(view, **kwargs)
        scene.render.filepath = str(destination / f"{filename}.png")
        bpy.ops.render.render(write_still=True)
        cam = cameras[view]
        metadata[filename] = dict(camera=cam.name, position_m=list(cam.location), rotation_rad=list(cam.rotation_euler),
                                  ortho_width_m=cam.data.ortho_scale, resolution=[1400, 950],
                                  exposure_ev=0, view_transform="Standard", **kwargs)
    dump(destination / "StudioCameras.json", metadata)


def make_reglet():
    scene = bpy.data.scenes.new("Export scale check")
    bpy.context.window.scene = scene
    col = collection(scene, "Benchmark reference geometry")
    vertices = [(0,0,0),(1,0,0),(1,.11,0),(.71,.11,0),(.71,.31,0),(0,.31,0),
                (0,0,.17),(1,0,.17),(1,.11,.17),(.71,.11,.17),(.71,.31,.17),(0,.31,.17)]
    faces = [(0,5,4),(0,4,3),(0,3,1),(3,2,1),(6,9,10),(6,10,11),(6,7,9),(9,7,8)]
    for i in range(6):
        j = (i + 1) % 6
        faces.extend(((i,j,j+6),(i,j+6,i+6)))
    uv = [[(.1,.1),(.89,.1),(.1,.89)] for _ in faces]
    return scene, mesh_object("ScaleCheck_1m", vertices, faces, col, uv=uv, smooth=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--blend-output", type=Path, help="Chemin de travail du fichier Blender")
    parser.add_argument("--evidence", type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    root = args.root
    source = root / "ArtSource/Geology/GEO-077"
    output = args.blend_output
    if output is None:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from evoria_asset_output import rebuild_output
        output = rebuild_output("Rocks", root, source / "GEO077_SmallSiliceousPebble.blend")
    elif output.exists():
        parser.error("--blend-output doit désigner un fichier neuf.")
    masters = source / "Bakes"
    game = root / "Assets/_Project/Environment/Geology/RiverStones/GEO077"
    evidence = args.evidence or root / "docs/art/geology/GEO-077/Studio"
    profile = json.loads((source / "AssetProfile.json").read_text(encoding="utf-8"))
    controls = json.loads((source / "ProductionSettings.json").read_text(encoding="utf-8"))
    layout = controls["patch"]
    seed = profile["generator"]["seed"]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    author = bpy.context.scene
    author.name = "GEO-077 Metric Source and Export"
    author.unit_settings.system = "METRIC"
    author.unit_settings.length_unit = "MILLIMETERS"
    high_col = collection(author, "GEO_EDITS")
    clast_col = collection(author, "GEO_EXPORT_CLASTS")
    patch_col = collection(author, "GEO_PATCH")
    patch_far_col = collection(author, "GEO_PATCH_RELIEF")

    pebbles = [Pebble(i, info, seed) for i, info in enumerate(controls["variants"])]
    atlas = bake_clasts(pebbles, masters, game / "Textures")
    dry, damp, wet = [quartz_material(f"GEO-051 Quartz {key}", masters, w)
                      for key, w in zip(("Dry", "Damp", "Wet"), layout["wet_states"])]
    lows, highs, meshes = [], [], []
    for pebble in pebbles:
        mesh = pebble.mesh(22, (7, 4), .30)
        meshes.append(mesh)
        for key, target, col, data in (
            ("Sculpt", highs, high_col, pebble.mesh(96, (37, 22), 1)),
            ("LOD0", lows, clast_col, mesh),
        ):
            vertices, faces, uv = data
            obj = mesh_object(f"GEO077_{pebble.key}_{key}", vertices, faces, col, dry, uv)
            obj["geo_id"] = "GEO-077"
            obj["parent_id"] = "GEO-051"
            obj["axes_mm"] = pebble.mm.tolist()
            obj["variant_seed"] = pebble.seed
            target.append(obj)
    size = layout["tiles"]
    yy, xx = np.mgrid[0:size, 0:size]
    fields = np.rint(field_values((xx + .5) / size, (yy + .5) / size) * 255) / 255
    write_png(source / "LaboratoryFields.png", fields)
    stones, interval = place(layout, pebbles, meshes, seed, fields)
    coverage = bake_patch(stones, layout, atlas, game / "Textures", masters)
    matrix = patch_material("GEO-077 Bank Matrix", "Matrix", game / "Textures")
    relief = patch_material("GEO-077 Bank Relief", "Relief", game / "Textures")
    bed_vertices, bed_faces, bed_uv = bed_mesh(layout)
    bed = mesh_object("GEO077_Patch_Bed", bed_vertices, bed_faces, patch_col, matrix, bed_uv)
    groups = []
    for i, (state, mat) in enumerate(zip(("Dry", "Damp", "Wet"), (dry, damp, wet))):
        verts, faces, uv = group_mesh([stone for stone in stones if stone["wet_index"] == i])
        groups.append(mesh_object(f"GEO077_Patch_Clasts{state}", verts, faces, patch_col, mat, uv))
    mesh_object("GEO077_Patch_ReliefPreview", bed_vertices, bed_faces, patch_far_col, relief, bed_uv)

    bpy.context.view_layer.update()
    exports = {}
    for filename, objects in (("SM_GEO077_Clasts.fbx", lows), ("SM_GEO077_BankPatch.fbx", [bed, *groups])):
        path = game / "Models" / filename
        exports[filename] = verify_fbx(path, export_fbx(path, objects), author)
    scale_scene, scale_object = make_reglet()
    bpy.context.view_layer.update()
    scale_path = source / "ScaleCheck_1m.fbx"
    scale = verify_fbx(scale_path, export_fbx(scale_path, [scale_object]), scale_scene)
    bpy.context.window.scene = author
    bpy.data.scenes.remove(scale_scene)

    instance_fields = ["key", "b", "yaw", "flow", "deposit", "wet", "wet_index", "scale",
                       "burial", "support_vertices", "submerged_min", "submerged_max"]
    dump(source / "SupportSection.json", section_evidence(stones, layout))
    dump(source / "PatchPlacement.json", {
        "geo_id": "GEO-077", "source": "laboratory", "seed": seed, "b_range_mm": interval,
        "visible_pebble_area_fraction": coverage, "max_intermediate_axis_m": interval[1] / 1000,
        "minimum_conservative_horizontal_gap_m": .00065,
        "placements": [dict({key: stone[key] for key in instance_fields},
                           center_xy_m=stone["position"].tolist()) for stone in stones],
    })
    dump(source / "ExportInventory.json", {
        "blender": bpy.app.version_string, "preset": "meters; FBX units; -Z forward / Y up; tangents; selected mesh",
        "sources": exports, "isolated_scale_check": scale,
    })
    stage, frame, cameras = studio_scene(lows, highs, dry)
    for obj in [*highs, *lows]:
        obj.hide_set(True, view_layer=author.view_layers[0])
    patch_far_col.hide_viewport = True
    patch_far_col.hide_render = True
    bpy.context.window.scene = stage
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"
                area.spaces.active.clip_start = .001
    bpy.data.orphans_purge(do_recursive=True)
    bpy.ops.file.pack_all()
    bpy.context.preferences.filepaths.save_version = 0
    output.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    if args.render:
        render_studio(stage, frame, cameras, evidence)


if __name__ == "__main__":
    main()
