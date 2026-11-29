"""Lobed leaves and terminal shoots attached to the woody growth graph."""

import math
import random

import numpy as np
from mathutils import Vector

from oak_geometry import GOLDEN_ANGLE, UP, MeshData, frame, wind_at
from oak_materials import LEAF_LENGTHS, LEAF_VARIANTS, PROFILE_T, atlas_uv, blade_uv, blade_width, midrib


class Blade:
    def __init__(self, variant):
        self.variant = variant
        self.vertices = []
        self.uvs = []
        self.faces = []
        rows = PROFILE_T[[0, 2, 3, 4, 6, 7, 8, 10, 12, 14, 15]]
        widths = {}
        for side in (-1, 1):
            values = blade_width(rows, side, variant)
            padding = np.zeros_like(values)
            for index, (a, b) in enumerate(zip(rows, rows[1:])):
                fraction = np.linspace(0, 1, 13)
                expected = values[index] + fraction * (values[index + 1] - values[index])
                excess = max(blade_width(a + fraction * (b - a), side, variant) - expected)
                padding[index:index + 2] = np.maximum(padding[index:index + 2], excess + 0.008)
            widths[side] = values + padding
        for row, t in enumerate(rows):
            center = float(midrib(t, variant))
            for side in (-1, 0, 1):
                s = center + side * widths[side][row] if side else center
                curve = 0.137 * t * t - 0.14 * (t - 0.20) ** 2
                edge = side * (0.068 if variant in (2, 4, 7) else 0.029) * math.sin(t * 5.2 + variant * 0.61)
                cup = (0.033 * math.sin(math.pi * t) if not side else -0.017)
                self.vertices.append((s, t, curve + edge + cup))
                self.uvs.append(blade_uv(s, t, variant))
        for row in range(len(rows) - 1):
            for column in range(2):
                a = row * 3 + column
                self.faces.append((a, a + 1, a + 4, a + 3))

    def append(self, mesh, origin, across, forward, normal, length, phase, width_scale=1.0, material=0, petiole=True):
        offset = len(mesh.vertices)
        petiole_length = length * 0.047 if petiole else 0.0
        blade_base = origin + forward * petiole_length
        for x, t, z in self.vertices:
            p = blade_base + length * (across * (x * width_scale) + forward * t + normal * z)
            mesh.vertices.append(p)
            mesh.colors.append(wind_at(p, 0.87, phase, t) if petiole else (0, 0, 0, 0))
        for face in self.faces:
            mesh.face(tuple(offset + i for i in face), [self.uvs[i] for i in face], material)
        if not petiole:
            return
        end = len(mesh.vertices)
        for v in (origin - across * length * 0.008, origin + across * length * 0.008):
            mesh.vertices.append(v)
            mesh.colors.append(wind_at(v, 0.87, phase, 0.0))
        uvs = [blade_uv(x, t, self.variant) for x, t in ((-0.003, 0.059), (0.003, 0.059), (0.003, 0.073), (-0.003, 0.073))]
        mesh.face((end, end + 1, offset + 2, offset), uvs, material)


def leaf_instances(data, stem, blade_library, rng):
    count = rng.randint(7, 11)
    phase = rng.uniform(0, math.tau)
    for j in range(count):
        f = 0.14 + 0.85 * ((j + rng.uniform(0.15, 0.90)) / count) ** 0.81
        p, direction, _ = stem.at(f)
        a, b = frame(direction)
        theta = phase + j * GOLDEN_ANGLE + rng.uniform(-0.22, 0.22)
        side = a * math.cos(theta) + b * math.sin(theta)
        forward = (direction * (0.40 + f * 0.35) + side * 0.82 - UP * rng.uniform(0.00, 0.39)).normalized()
        normal = (UP + side * 0.68 - direction * 0.16)
        across = forward.cross(normal).normalized()
        normal = across.cross(forward).normalized()
        variant = rng.choices((0, 1, 2, 3, 4, 5, 6), (42, 10 + 12 * f, 9, 4, 2, 12, 16))[0]
        length = LEAF_LENGTHS[variant] * rng.uniform(0.83, 1.31)
        blade_library[variant].append(data, p, across, forward, normal, length, stem.phase, rng.uniform(0.85, 1.11))
    return count


def spray_cards(data, stem, variant, size, faces, rotation):
    start, _, _ = stem.at(0.015)
    end, _, _ = stem.at(0.96)
    heading = (end - start).normalized()
    a, b = frame(heading)
    for i in range(faces):
        angle = rotation + i * 1.19
        right = (a * math.cos(angle) + b * math.sin(angle)) * size * 0.87
        along = heading * size
        index = len(data.vertices)
        bottom = start - along * 0.085
        data.vertices.extend((bottom - right * 0.5, bottom + right * 0.5, bottom + along + right * 0.5, bottom + along - right * 0.5))
        data.colors.extend(wind_at(v, 0.85, stem.phase, 0.36 if j < 2 else 0.83) for j, v in enumerate(data.vertices[-4:]))
        data.face(tuple(range(index, index + 4)), [atlas_uv(u, v, 8 + ((variant + i * 3) % 8)) for u, v in ((0.012, 0.012), (0.988, 0.012), (0.988, 0.988), (0.012, 0.988))])


def leaf_models(library, blade_library, material):
    for blade, name, size in zip(blade_library, LEAF_VARIANTS, LEAF_LENGTHS):
        data = MeshData()
        blade.append(data, Vector((0, 0, 0)), Vector((1, 0, 0)), Vector((0, 1, 0)), UP, size, 0)
        data.object("Leaf_" + name, [material], library).asset_mark()


def make_canopy(levels, lods, library, materials, profile):
    rng = random.Random(profile["seed"] + 8)
    blades = [Blade(index) for index in range(len(LEAF_VARIANTS))]
    leaf_models(library, blades, materials["LeafBlade"])
    for i, stem in enumerate(levels[5][:8]):
        template = MeshData()
        leaf_instances(template, stem, blades, random.Random(i))
        template.object(f"TerminalShoot_{i + 1:02d}", [materials["LeafBlade"]], library).asset_mark()

    foliage_regions = {name: [MeshData()] for name in ("NorthEast", "NorthWest", "SouthEast", "SouthWest")}
    cards = [MeshData() for _ in lods]
    stem_count = count = 0
    review = None
    lowest_error = math.inf
    used = []
    for stem in levels[5]:
        start, end = stem.points[0], stem.points[-1]
        distance = math.hypot(end.x, end.y)
        outward = min(1, distance / 10.3)
        opening = 0.78 + 0.17 * math.sin(end.x * 0.59 + end.z * 0.36) * math.cos(end.y * 0.87 - 0.21 * end.z)
        if rng.random() > profile["leaf_density"] * min(1, opening + outward * 0.19):
            continue
        used.append(stem)
        variety = rng.randrange(8)
        rotation = rng.uniform(0, math.pi)
        size = ((end - start).length * 1.03 + 0.20) * rng.uniform(0.90, 1.14)
        blade_fraction = 0.24 if end.z < 11.7 else 0.040
        if 4.9 < end.z < 9.0 and end.y < -3.6:
            blade_fraction = 0.61
        if rng.random() < blade_fraction:
            stem_count += 1
            region = ("North" if end.y >= 1.5 else "South") + ("East" if end.x >= 0 else "West")
            batches = foliage_regions[region]
            if len(batches[-1].vertices) >= 190_000:
                batches.append(MeshData())
            count += leaf_instances(batches[-1], stem, blades, rng)
            score = abs(end.z - 6.8) * 1.2 + abs(end.y + 6.2) + abs(end.x + 2.4)
            if score < lowest_error:
                lowest_error = score
                review = (start, end)
            if end.z > 11 and rng.random() < 0.19:
                spray_cards(cards[0], stem, variety, size * 0.90, 1, rotation + 0.62)
        else:
            spray_cards(cards[0], stem, variety, size, 2, rotation)
        spray_cards(cards[1], stem, variety, size * 1.01, 1 if rng.random() < 0.54 else 2, rotation)
        selection = rng.random()
        if selection < 0.61:
            spray_cards(cards[2], stem, variety, size * 1.23, 1, rotation)
        if selection < 0.27:
            spray_cards(cards[3], stem, variety, size * 1.49, 1, rotation)

    print(f"Canopy: {len(used)} stems, {stem_count} true blade shoots, {count} blades", flush=True)
    for region, batches in foliage_regions.items():
        for index, shape_mesh in enumerate(batches, 1):
            if shape_mesh.faces:
                shape_mesh.object(f"Oak_Blade_{region}_{index:02d}_LOD0", [materials["LeafBlade"]], lods[0])
    for index, data in enumerate(cards):
        data.object(f"Oak_Spray_LOD{index}", [materials["LeafSpray"]], lods[index])
    return used, review, count
