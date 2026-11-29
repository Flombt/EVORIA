"""Bezier-like beech blades, alternate connected shoots and unified LOD sampling."""

import math
import random

from mathutils import Vector

from beech_growth import BeechMesh, branch_number
from beech_materials import LEAVES, blade_uv, blade_width, shoot_layout
from oak_geometry import UP, frame


def blade(data, p, forward, across, length, variant, phase, family, refined, material=0):
    normal = forward.cross(across).normalized()
    start = len(data.vertices)
    stations = (0.06, 0.13, 0.23, 0.35, 0.46, 0.57, 0.61, 0.64, 0.67, 0.73, 0.84, 0.94) if refined else (0.11, 0.28, 0.48, 0.64, 0.81)
    coordinates = []

    def vertex(t, offset, width):
        curve = 0.018 * math.sin(t * math.pi) * ((variant % 3) - 1)
        fold = 0.20 if variant == 2 else 0.105 if variant == 7 else 0.041
        raised = 0.72 * fold * math.sin(t * math.pi * 1.09) + fold * offset * width * 2.2
        raised += (t * t - t) * 0.17 + offset * width * 0.08 * math.sin(t * 42 + phase * math.tau)
        v = p + length * (forward * t + across * (curve + offset * width) + normal * raised)
        data.point(v, family, 5, phase, 0.23 + t * 0.77)
        coordinates.append(blade_uv(0.5 + curve + offset * width, t, variant))

    vertex(0, 0, 0)
    for t in stations:
        for side in (-1, 0, 1):
            width = float(blade_width(t, -1 if side < 0 else 1, variant))
            vertex(t, side, width)
    vertex(1, 0, 0)

    def face(indices):
        data.face(tuple(start + i for i in indices), tuple(coordinates[i] for i in indices), material)

    face((0, 1, 2))
    face((0, 2, 3))
    for row in range(len(stations) - 1):
        for col in range(2):
            i = 1 + row * 3 + col
            face((i, i + 3, i + 4, i + 1))
    n = len(coordinates)
    face((n - 4, n - 1, n - 3))
    face((n - 3, n - 1, n - 2))


def petiole(data, a, b, width, family, phase, material=0):
    axis = b - a
    across, up = frame(axis.normalized())
    start = len(data.vertices)
    for point, scale in ((a, 1.0), (b, 0.47)):
        for direction in (across, up, -across, -up):
            data.point(point + direction * (width * scale), family, 5, phase, 0.14)
    for side in range(4):
        next_side = (side + 1) % 4
        data.face((start + side, start + next_side, start + 4 + next_side, start + 4 + side),
                  ((0.04, 0.05), (0.06, 0.05), (0.06, 0.27), (0.04, 0.27)), material)


def twig(root, forward, side, length, cell, family, phase, leaves, supports, refined=False):
    normal = forward.cross(side)
    for j in range(7):
        a, b = j / 7, (j + 1) / 7
        curve = lambda t: root + forward * (t * length) + normal * (math.sin(t * 2.65) * length * 0.11)
        petiole(supports, curve(a), curve(b), (0.0028 - 0.0019 * a) * (1 if refined else 0.82), family, phase)
    for j, center, row, direction, (dx, dy), size, variant in shoot_layout(cell):
        t = (row - 0.08) / 0.80
        base = curve(t)
        drift = 0.11 * math.sin(j * 4.13 + phase * 41)
        vector = (forward * dy + side * (dx * 0.88) + normal * drift).normalized()
        across = vector.cross(normal).normalized()
        across = (across + normal * (0.34 * math.sin(j * 1.65 + cell))).normalized()
        start = base + vector * length * 0.047
        petiole(supports, base, start, 0.00075, family, phase)
        blade(leaves, start, vector, across, size * length * 0.90, variant, phase, family, refined)


def card(data, root, forward, side, length, cell, family, phase, curved):
    across = side * length * 0.81
    normal = forward.cross(side)
    start = len(data.vertices)
    t_values = (0, 0.52, 1) if curved else (0, 1)
    for t in t_values:
        for u in (0, 1):
            lift = math.sin(t * math.pi) * 0.12 + (u - 0.5) * math.sin(t * 2.4) * math.cos(phase * 7) * 0.19
            point = root + forward * (length * (t - 0.086)) + across * (u - 0.5) + normal * length * lift
            data.point(point, family, 5, phase, 0.30 + 0.70 * t)
    for row in range(len(t_values) - 1):
        first = start + row * 2
        v0, v1 = t_values[row:row + 2]
        data.face((first, first + 2, first + 3, first + 1),
                  tuple(blade_uv(u, t, 8 + cell) for u, t in ((0, v0), (0, v1), (1, v1), (1, v0))))


def make_canopy(levels, indices, groups, materials, seed):
    rng = random.Random(seed + 4106)
    # All reduced canopies use the same attachment points on retained axes.
    assemblies = []
    for order in (3, 4, 5):
        for axis in levels[order]:
            if order == 3 and axis.radii[0] > 0.025:
                continue
            family = branch_number(axis, indices)
            number = rng.randint(2, 5) if order == 3 else rng.randint(4, 7) if order == 4 else rng.randint(3, 5)
            for i in range(number):
                t = (i + rng.uniform(0.25, 0.88)) / number
                origin, tangent, _ = axis.at(t)
                right = frame(tangent)[0] * (-1 if i % 2 else 1)
                direction = (tangent * rng.uniform(0.49, 0.92) + right * rng.uniform(0.39, 0.82) + UP * rng.uniform(-0.57, 0.49)).normalized()
                across = frame(direction)[0]
                across = (across + direction.cross(across) * rng.uniform(-1.6, 1.6)).normalized()
                exposure = min(1, max(0, (math.hypot(origin.x, origin.y) - 4.4) / 6)) * 0.67 + max(0, (origin.z - 19) / 30)
                cell = rng.choices((0, 1, 2, 3), (6, 3, 0.8 + 7 * exposure, 1.2), k=1)[0]
                length = rng.uniform(0.42, 0.70) * (1.1 if order == 3 else 0.93)
                density = rng.random()
                phase = (axis.phase + rng.random() * 0.12) % 1
                assemblies.append((axis, origin, direction, across, length, cell, family, phase, density))

    result = {i: [] for i in range(len(groups))}
    for lod, group in enumerate(groups):
        builders = {}
        blades, petioles = BeechMesh(), BeechMesh()
        chunk = 0
        for axis, origin, direction, across, length, cell, family, phase, density in assemblies:
            if lod == 0 and (origin.z < 9.8 and density < 0.042 or origin.z < 12 and density < 0.008):
                twig(origin, direction, across, length, cell, family, phase, blades, petioles, refined=density < 0.012)
                if len(blades.vertices) >= 54000:
                    result[lod].append(blades.object(f"Beech_LOD0_Blade_{chunk:02d}", [materials["Blade"]], group))
                    result[lod].append(petioles.object(f"Beech_LOD0_Petiole_{chunk:02d}", [materials["Bark"]], group))
                    blades, petioles = BeechMesh(), BeechMesh()
                    chunk += 1
                continue
            sparse = 0.77 if family == indices["LowCurtain"] and origin.z < 8.7 else 1.0
            if density > (0.83, 0.48, 0.25, 0.079)[lod] * sparse:
                continue
            # The wide terminal planes are bent across two directions and sample a real twelve-leaf shoot.
            scale = (1.37, 1.78, 2.26, 3.64)[lod]
            part = (family // (4 if lod < 2 else 6), 0)
            builder = builders.setdefault(part, BeechMesh())
            while len(builder.vertices) >= 72000:
                part = (part[0], part[1] + 1)
                builder = builders.setdefault(part, BeechMesh())
            card(builder, origin, direction, across, length * scale, cell, family, phase, lod < 2)
        if blades.vertices:
            result[lod].append(blades.object(f"Beech_LOD0_Blade_{chunk:02d}", [materials["Blade"]], group))
            result[lod].append(petioles.object(f"Beech_LOD0_Petiole_{chunk:02d}", [materials["Bark"]], group))
        for (family_group, part), builder in builders.items():
            result[lod].append(builder.object(f"Beech_LOD{lod}_Shoot_{family_group:02d}_{part}", [materials["Shoot"]], group))
    print(f"Fagus has {len(assemblies):,} supported foliage shoots before reduction", flush=True)
    return result


def leaf_library(collection, materials):
    for i, name in enumerate(LEAVES):
        axis = Vector((0, 1, 0.025)).normalized()
        place = Vector(((i % 4 - 1.5) * 0.153, (i // 4 - 0.5) * 0.166, 0.025))
        data, stalk = BeechMesh(), BeechMesh()
        length = (0.060, 0.087, 0.078, 0.083, 0.072, 0.086, 0.080, 0.070)[i]
        blade(data, place, axis, Vector((-1, 0, 0)), length, i, i / 8, 0, True)
        petiole(stalk, place - axis * 0.014, place, 0.00115, 0, 0)
        obj = data.object("BeechLeaf_" + name, [materials["Blade"]], collection)
        obj.asset_mark()
        obj.asset_data.description = f"Fagus sylvatica, {name}, {length * 100:.1f} cm lamina"
        stalk.object("Petioles_" + name, [materials["Bud"]], collection).parent = obj


def shoot_library(collection, materials):
    for cell in range(8):
        leaves, stems = BeechMesh(), BeechMesh()
        origin = Vector(((cell % 4 - 1.5) * 0.51, (cell // 4 - 0.5) * 0.72, 0.04))
        twig(origin, Vector((0, 1, 0)), Vector((-1, 0, 0)), 0.54, cell, 0, cell / 8, leaves, stems, True)
        obj = leaves.object("BeechShoot_" + LEAVES[cell], [materials["Blade"]], collection)
        obj.asset_mark()
        stems.object("BeechShootWood_" + LEAVES[cell], [materials["Bark"]], collection).parent = obj
