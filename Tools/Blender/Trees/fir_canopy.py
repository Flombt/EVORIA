"""Ramules, separate needles, bi-directional atlas projection and canopy LODs."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Matrix, Vector

from fir_growth import FirMesh, UP, sweep
from fir_materials import NEEDLE_VARIANTS, blade_fields, needle_uv, png
from oak_geometry import Axis


X = Vector((1, 0, 0))
Y = Vector((0, 1, 0))
LENGTHS = (0.275, 0.294, 0.248, 0.230, 0.262)
ATLAS_CELL = 512
ATLAS_INNER = 496
MARGIN = (ATLAS_CELL - ATLAS_INNER) // 2


@dataclass
class Module:
    high: FirMesh
    game: FirMesh
    outline: list
    bounds: tuple
    length: float


def blade(data, p, forward, side, length, width, variant, rng, detailed):
    up = forward.cross(side).normalized()
    bend = rng.uniform(-.16, .25) * length
    skew = rng.uniform(-.13, .13) * length
    if detailed:
        stations = ((0, .36), (.12, .78), (.38, 1), (.73, .96), (.92, .77), (1, .45))
        strips = (0.0, 0.5, 1.0)
    else:
        stations = ((0, .35), (.58, 1), (1, .49))
        strips = (0.0, 1.0)
    count = len(strips)
    for reverse in (False, True):
        start = len(data.vertices)
        for t, taper in stations:
            origin = p + forward * length * t + up * (bend * t**1.7) + side * (skew * t**1.47)
            for u in strips:
                f = (u - .5) * 2
                arch = (1 - abs(f)**2) * .20 * width
                # A shallow bifid margin on shaded distal tips is visible in the close study.
                notch = 0.00046 * (1 - abs(f)) if t == 1 and variant < 3 else 0.0
                data.add(origin + side * (f * taper * width * 0.5) -
                         forward * notch + up * ((-0.12 + arch / width) if reverse else (0.12 + arch / width)) * width)
        for row in range(len(stations) - 1):
            for col in range(count - 1):
                here = start + row * count + col
                ids = (here, here + count, here + count + 1, here + 1)
                v0, v1 = stations[row][0], stations[row + 1][0]
                u0, u1 = strips[col:col + 2]
                uv = tuple(needle_uv(u, v, variant, reverse) for u, v in ((u0, v0), (u0, v1), (u1, v1), (u1, v0)))
                data.face(ids[::-1] if reverse else ids, uv[::-1] if reverse else uv, 0)
    # The sub-millimetre side walls are reserved for the editable high-definition model.
    if not detailed:
        return
    offset = len(stations) * count
    for col in (0, count - 1):
        for row in range(len(stations) - 1):
            here = start - offset + row * count + col
            face = (here, here + offset, here + offset + count, here + count)
            u = strips[col]
            v0, v1 = stations[row][0], stations[row + 1][0]
            uv = tuple(needle_uv(a, b, variant, False) for a, b in (
                (u, v0), (.5 + (u - .5) * .88, v0), (.5 + (u - .5) * .88, v1), (u, v1)))
            data.face(face[::-1] if col != 0 else face, uv[::-1] if col != 0 else uv, 0)
    for end in (False, True):
        edge = start - offset + ((len(stations) - 1) * count if end else 0)
        for col in range(count - 1):
            here = edge + col
            face = (here, here + offset, here + offset + 1, here + 1)
            uv = tuple(needle_uv(u, (0.999 if end else .001) if inside else float(end), variant, False)
                       for u, inside in ((strips[col], False), (strips[col], True),
                                         (strips[col + 1], True), (strips[col + 1], False)))
            data.face(face if end else face[::-1], uv if end else uv[::-1], 0)


def add_axis(data, start, end, amplitude, size, variant, rng, detailed, primary):
    base = (end - start).length
    ahead = (end - start).normalized()
    cross = UP.cross(ahead).normalized()
    stem = Axis.make("Ramule", 3, [(*start, size), (*(start.lerp(end, .43) + UP * amplitude), size * .64),
                                   (*end, .00055)], phase=rng.random())
    sweep(data, stem, 5 if detailed else 4, 1, material=1)
    light = variant >= 3
    length_mm = (21.8, 25.2, 19.1, 17.6, 21.0)[variant]
    n = max(6, int(base / (0.0088 if light else .0075)))
    for j in range(n):
        t = .15 + .85 * (j + rng.uniform(-.12, .23)) / max(1, n - 1)
        point, tangent, attach = stem.at(t)
        for sign in (-1, 1):
            azimuth = rng.uniform(0.83, 1.36)
            tilt = rng.uniform(-.09, .32) if not light else rng.uniform(.11, .84)
            direction = (tangent * math.cos(azimuth) + cross * math.sin(azimuth) * sign + UP * tilt).normalized()
            origin = point + cross * (sign * attach * .78) + UP * (attach * rng.uniform(-.35, .43))
            length = (length_mm * .001 + rng.uniform(-.0027, .003)) * (1 - .11 * t**5)
            width = (.00178 if not light else .00163) * rng.uniform(.87, 1.17)
            blade(data, origin, direction, UP.cross(direction).normalized(),
                  length, width, variant, rng, detailed)
        if light and (j % 2 == 0 or primary):
            direction = (tangent * .8 + cross * rng.uniform(-.52, .52) + UP * rng.uniform(.54, .96)).normalized()
            blade(data, point + UP * attach * .86, direction, UP.cross(direction).normalized(),
                  length_mm * .00089, .00164, variant, rng, detailed)


def make_module(variant, detailed):
    rng = random.Random(83942 + variant * 171)
    data = FirMesh()
    length = LENGTHS[variant]
    tip = Vector((length, .015 * math.sin(variant * 2), .018 + variant * .005))
    count = (7, 7, 6, 5, 6)[variant]
    segments = [(Vector((0, 0, 0)), tip, .010, .0027, True)]
    for i in range(count):
        t = .23 + (i + rng.uniform(-.19, .15)) * .69 / count
        base = tip * t + UP * .009 * math.sin(t * math.pi)
        sign = -1 if (i + variant) % 2 == 0 else 1
        run = length * (1.04 - t) * rng.uniform(.26, .62)
        angle = rng.uniform(.60, 1.11)
        rise = rng.uniform(-.012, .025) if variant < 3 else rng.uniform(0, .047)
        extent = Vector((math.cos(angle) * run, math.sin(angle) * sign * run, rise))
        segments.append((base, base + extent, rng.uniform(-.004, .006), .0018, False))
        if i in (1, 3) and variant in (0, 1, 4):
            start = base + extent * .47
            end = start + extent * .27 + X * .029 + Y * (sign * .018)
            segments.append((start, end, .005, .00135, False))
    for i, (start, end, amplitude, size, primary) in enumerate(segments):
        add_axis(data, start, end, amplitude, size, variant,
                 random.Random(variant * 701 + i * 251), detailed, primary)
    return data


def modules():
    result = []
    for variant, length in enumerate(LENGTHS):
        high, game = make_module(variant, True), make_module(variant, False)
        points = np.asarray(high.vertices)
        x0, y0 = points[:, :2].min(axis=0) - 0.004
        x1, y1 = points[:, :2].max(axis=0) + 0.004
        outlines = []
        positions = np.linspace(x0, x1, 7)
        for x in positions:
            mask = np.abs(points[:, 0] - x) < (x1 - x0) * 0.181
            ys = points[mask, 1]
            outlines.append((x, max(y0, min(ys) - .005), min(y1, max(ys) + .005)))
        result.append(Module(high, game, outlines, (x0, y0, x1, y1), length))
    return result


def atlas_cell(variant, reverse):
    slot = variant + (8 if reverse else 0)
    return (slot % 4) * ATLAS_CELL, (slot // 4) * ATLAS_CELL


def raster_module(module, variant, reverse):
    """Orthographic projection of the actual editable needles and wood, using a depth buffer."""
    n = ATLAS_INNER
    x0, y0, x1, y1 = module.bounds
    coords = np.asarray(module.high.vertices, dtype=np.float32)
    projected = coords.copy()
    projected[:, :2] = (coords[:, :2] - (x0, y0)) / (x1 - x0, y1 - y0) * n
    depth = np.full((n, n), -1e6, np.float32)
    base = np.zeros((n, n, 4), np.float32)
    normal = np.full((n, n, 3), .5, np.float32)
    normal[:, :, 2] = 1
    values = np.zeros((n, n, 2), np.float32)
    color_offset = 0
    z_sign = -1 if reverse else 1
    for face, surface in zip(module.high.faces, module.high.materials):
        face_uv = module.high.uvs[color_offset:color_offset + len(face)]
        color_offset += len(face)
        for i in range(1, len(face) - 1):
            ids = (face[0], face[i], face[i + 1])
            a, b, c = projected[list(ids)]
            u1, u2 = b - a, c - a
            det = u1[0] * u2[1] - u1[1] * u2[0]
            if abs(det) < .02:
                continue
            x_min, y_min = np.maximum(0, np.floor(np.min((a[:2], b[:2], c[:2]), axis=0)).astype(int))
            x_max, y_max = np.minimum(n - 1, np.floor(np.max((a[:2], b[:2], c[:2]), axis=0)).astype(int))
            if x_max < x_min or y_max < y_min:
                continue
            gy, gx = np.mgrid[y_min:y_max + 1, x_min:x_max + 1].astype(np.float32)
            dx, dy = gx + .5 - a[0], gy + .5 - a[1]
            wa = (dx * u2[1] - dy * u2[0]) / det
            wb = (dy * u1[0] - dx * u1[1]) / det
            z = z_sign * (a[2] + wa * u1[2] + wb * u2[2])
            d = depth[y_min:y_max + 1, x_min:x_max + 1]
            hit = (wa >= -.0001) & (wb >= -.0001) & (wa + wb <= 1.0001) & (z > d)
            if not hit.any():
                continue
            d[hit] = z[hit]
            aa, bb, cc = np.asarray(face_uv)[[0, i, i + 1]]
            u, v = (aa + wa[hit, None] * (bb - aa) + wb[hit, None] * (cc - aa)).T
            if surface == 0:
                blade_reverse = v > .5
                u = np.clip((u * 5 - variant - .07) / .86, 0, 1)
                v = np.clip((v * 2 % 1 - .08) / .84, 0, 1)
                color, smooth, thick = blade_fields(u, v, variant, bool(blade_reverse[0]))
            else:
                color = np.full((len(u), 3), (.362, .318, .221)) + (.029 * np.sin(u * 38 + v * 87))[..., None]
                smooth, thick = .31, .86
            p, q, r = coords[list(ids)]
            inward = np.cross(q - p, r - p)
            inward /= max(1e-12, np.linalg.norm(inward))
            # Keep oriented perturbations, but soften normals from a curved shoot onto its plane.
            inward = (inward if inward[2] * z_sign > 0 else -inward) * z_sign
            perturbation = inward * .42 + np.array((0, 0, .58))
            perturbation /= np.linalg.norm(perturbation)
            rgb = base[y_min:y_max + 1, x_min:x_max + 1]
            rgb[hit, :3], rgb[hit, 3] = color, 1
            normal[y_min:y_max + 1, x_min:x_max + 1][hit] = perturbation * .5 + .5
            val = values[y_min:y_max + 1, x_min:x_max + 1]
            val[hit, 0], val[hit, 1] = smooth, thick
    filled = base[:, :, 3] > 0
    # Extend colour and material values around each cutout without expanding coverage.
    for _ in range(5):
        for direction in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            source = np.roll(filled, direction, axis=(0, 1))
            targets = source & ~filled
            rgb = base[:, :, :3]
            rgb[targets] = np.roll(rgb, direction, axis=(0, 1))[targets]
            normal[targets] = np.roll(normal, direction, axis=(0, 1))[targets]
            values[targets] = np.roll(values, direction, axis=(0, 1))[targets]
            filled[targets] = True
    return base, normal, values


def bake_atlas(folder, library):
    size = ATLAS_CELL * 4
    base = np.zeros((size, size, 4), np.float32)
    normal = np.full((size, size, 3), (0.5, 0.5, 1), np.float32)
    mask = np.full((size, size, 4), (0, 1, 0, .34), np.float32)
    thick = np.zeros((size, size, 1), np.float32)
    coverage = {}
    for variant, module in enumerate(library):
        for reverse in (False, True):
            x, y = atlas_cell(variant, reverse)
            sx, sy = slice(x + MARGIN, x + MARGIN + ATLAS_INNER), slice(y + MARGIN, y + MARGIN + ATLAS_INNER)
            color, normals, values = raster_module(module, variant, reverse)
            base[sy, sx], normal[sy, sx] = color, normals
            mask[sy, sx, 3], thick[sy, sx, 0] = values[:, :, 0], values[:, :, 1]
            coverage[f"{variant}:{'underside' if reverse else 'top'}"] = round(float(color[:, :, 3].mean()), 4)
    for suffix, data in (("BaseColor", base), ("Normal", normal), ("Mask", mask), ("Thickness", thick)):
        png(folder / f"T_Fir_Sprays_{suffix}.png", data)
    return coverage


def shoot_basis(shoot, module, large=False):
    forward = shoot.forward * (shoot.length / module.length)
    side = shoot.side * min(1.35, math.sqrt(shoot.length / module.length)) * (1.12 if large else 1)
    up = shoot.forward.cross(shoot.side).normalized() * min(1.22, math.sqrt(shoot.length / module.length))
    return forward, side, up


def append_module(data, shoot, module):
    forward, side, up = shoot_basis(shoot, module)
    offset = len(data.vertices)
    for (x, y, z) in module.game.vertices:
        data.add(shoot.position + forward * x + side * y + up * z, shoot.family, shoot.branch_fraction,
                 flex=.78 if x / module.length > .44 else .58)
    color_offset = 0
    for face, surface in zip(module.game.faces, module.game.materials):
        uv = module.game.uvs[color_offset:color_offset + len(face)]
        color_offset += len(face)
        data.face(tuple(index + offset for index in face), uv, surface)


def card(data, shoot, module, lod):
    forward, side, up = shoot_basis(shoot, module, lod == 2)
    x0, y0, x1, y1 = module.bounds
    stations = (0, 1, 3, 5, 6) if lod == 0 else (0, 2, 4, 6)
    outline = [module.outline[i] for i in stations]
    for reverse in (False, True):
        ox, oy = atlas_cell(shoot.variant, reverse)

        def uv(x, y):
            return ((ox + MARGIN + (x - x0) / (x1 - x0) * ATLAS_INNER) / (ATLAS_CELL * 4),
                    (oy + MARGIN + (y - y0) / (y1 - y0) * ATLAS_INNER) / (ATLAS_CELL * 4))

        start = len(data.vertices)
        for x, lo, hi in outline:
            bow = .014 * math.sin(math.pi * x / module.length) + .068 * max(0, x)**1.2
            for y in (lo, hi):
                point = shoot.position + forward * x + side * y + up * (bow - (0.0006 if reverse else 0))
                data.add(point, shoot.family, shoot.branch_fraction, flex=.66, wet=.83 if not reverse else 0)
        for index, ((ax, a0, a1), (bx, b0, b1)) in enumerate(zip(outline, outline[1:])):
            p = start + index * 2
            face = (p, p + 2, p + 3, p + 1)
            uvs = (uv(ax, a0), uv(bx, b0), uv(bx, b1), uv(ax, a1))
            data.face(face[::-1] if reverse else face, uvs[::-1] if reverse else uvs)


def geometric_shoot(index, shoot):
    return shoot.near and (index * 7 + shoot.family * 11) % 19 < 3


def foliage_meshes(shoots, modules_by_type, lod, owners, materials):
    cards = [FirMesh() for _ in range(4 if lod < 2 else 2)]
    needles = [FirMesh() for _ in range(4)]
    for i, shoot in enumerate(shoots):
        if lod == 2 and not shoot.season_tip and (i * 13 + shoot.family * 3) % 11 >= 6:
            continue
        module = modules_by_type[shoot.variant]
        if lod == 0 and geometric_shoot(i, shoot):
            append_module(needles[shoot.family % len(needles)], shoot, module)
        else:
            card(cards[shoot.family % len(cards)], shoot, module, lod)
    result = [(part.object(f"Fir_Sprays_{i + 1:02}", [materials["Sprays"]], owners), part)
              for i, part in enumerate(cards) if part.vertices]
    result.extend((part.object(f"Fir_Needles_{i + 1:02}", [materials["Needles"], materials["YoungBark"]], owners), part)
                  for i, part in enumerate(needles) if part.vertices)
    return result


def instance_library(tree_owner, model_owner, shoots, modules_by_type, materials):
    """Each point cloud remains editable and reuses one detailed, uninstantiated source ramule."""
    for variant, module in enumerate(modules_by_type):
        obj = module.high.object(f"FirRamule_{variant + 1:02}", [materials["Needles"], materials["YoungBark"]],
                                 model_owner, smooth=False)
        obj.asset_mark()
        obj["length_m"] = module.length
        obj["exposure"] = "Shade" if variant < 3 else "Sun"
        parent = [shoot for shoot in shoots if shoot.variant == variant]
        mesh = bpy.data.meshes.new(f"RamulePlacements_{variant + 1:02}")
        mesh.from_pydata([s.position for s in parent], [], [])
        points = bpy.data.objects.new(mesh.name, mesh)
        tree_owner.objects.link(points)
        rotation = mesh.attributes.new("ShootRotation", "FLOAT_VECTOR", "POINT")
        rotations = []
        scales = []
        for shoot in parent:
            x, y, z = shoot_basis(shoot, module)
            rotations.extend(Matrix((x.normalized(), y.normalized(), z.normalized())).transposed().to_euler())
            scales.extend((x.length, y.length, z.length))
        rotation.data.foreach_set("vector", rotations)
        scale = mesh.attributes.new("ShootScale", "FLOAT_VECTOR", "POINT")
        scale.data.foreach_set("vector", scales)
        nodes = bpy.data.node_groups.new(f"Silver fir ramules {variant + 1:02}", "GeometryNodeTree")
        nodes.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
        nodes.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
        source = nodes.nodes.new("NodeGroupInput")
        output = nodes.nodes.new("NodeGroupOutput")
        source.location, output.location = (-480, 280), (460, 240)
        instanced = nodes.nodes.new("GeometryNodeInstanceOnPoints")
        instanced.location = (220, 240)
        info = nodes.nodes.new("GeometryNodeObjectInfo")
        info.inputs["Object"].default_value = obj
        info.inputs["As Instance"].default_value = True
        info.location = (-230, 75)
        nodes.links.new(info.outputs["Geometry"], instanced.inputs["Instance"])
        for position, (attribute, target) in enumerate((("ShootRotation", "Rotation"), ("ShootScale", "Scale"))):
            reader = nodes.nodes.new("GeometryNodeInputNamedAttribute")
            reader.data_type = "FLOAT_VECTOR"
            reader.inputs["Name"].default_value = attribute
            reader.location = (-240, -90 - position * 170)
            nodes.links.new(reader.outputs["Attribute"], instanced.inputs[target])
        nodes.links.new(source.outputs["Geometry"], instanced.inputs["Points"])
        nodes.links.new(instanced.outputs["Instances"], output.inputs["Geometry"])
        points.modifiers.new("Detailed ramules", "NODES").node_group = nodes
