"""Cherry spur flowers, drupes, gum and localized bark microhabitats."""

import math
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from oak_geometry import UP, frame
from wild_cherry_canopy import ellipsoid, filament
from wild_cherry_growth import CherryMesh


FIXED = (('FixedRoot', 1.0),)


def petal(data, center, direction, up, length, width, skin, phase, material, detailed):
    tangent = up.cross(direction).normalized()
    sections = ((0.02, 0.09), (0.11, 0.32), (0.22, 0.48), (0.35, 0.70), (0.48, 0.85), (0.63, 0.97),
                (0.72, 1), (0.81, 0.96), (0.89, 0.84), (0.95, 0.66), (0.985, 0.43), (1.0, 0.20)) if detailed else (
        (0.02, 0.10), (0.55, 0.88), (0.93, 0.60))
    factors = (-1, -0.72, -0.36, 0, 0.36, 0.72, 1) if detailed else (-1, 1)
    start = len(data.vertices)
    for t, spread in sections:
        for side in factors:
            cup = -0.10 * math.sin(t * math.pi) + 0.18 * t**2 + 0.052 * abs(side)**1.7
            notch = 0.042 * max(0.0, (t - 0.87) / 0.13)**1.6 * (1.0 - abs(side))**2
            offset = direction * (length * (t - notch)) + tangent * (width * spread * side)
            data.vertex(center + offset + up * (length * cup), skin, phase, 0.83, t * 0.37)
    for i in range(len(sections) - 1):
        for j in range(len(factors) - 1):
            p = start + i * len(factors) + j
            data.face((p, p + len(factors), p + len(factors) + 1, p + 1),
                      ((0, 0), (0, 1), (1, 1), (1, 0)), material)


def blossom(data, center, up, size, spin, skin, phase, detail=False, closed=False):
    a, b = frame(up)
    calyx = center - up * size * 0.16
    ellipsoid(data, calyx, (size * 0.24, size * 0.24, size * 0.22), skin, phase, 1,
              segments=9 if detail else 5, rings=6 if detail else 3, axes=(a, b, up))
    if closed:
        ellipsoid(data, center + up * size * 0.20, (size * 0.27, size * 0.255, size * 0.46), skin, phase, 0,
                  segments=12 if detail else 6, rings=7 if detail else 4, axes=(a, b, up), lobes=0.048)
        return
    for i in range(5):
        angle = spin + i * math.tau / 5 + 0.036 * math.sin(i * 3.4 + spin)
        direction = a * math.cos(angle) + b * math.sin(angle)
        petal(data, center + direction * size * 0.10, direction, up, size * (0.88 + 0.08 * math.sin(i * 4.39 + spin)),
              size * 0.417, skin, phase, 0, detail)
        if detail:
            sepals = a * math.cos(angle - 0.52) + b * math.sin(angle - 0.52)
            petal(data, calyx, (sepals - up * 0.32).normalized(), up, size * 0.41, size * 0.105, skin, phase, 1, False)
    if detail:
        for index in range(22):
            angle = spin - index * 2.39996
            direction = a * math.cos(angle) + b * math.sin(angle)
            root = center + direction * size * 0.089
            end = root + direction * size * (0.19 + 0.049 * math.sin(index * 0.9)) + up * size * (0.46 + 0.12 * math.cos(index * 1.69))
            filament(data, (root, root.lerp(end, 0.62) + up * size * 0.048, end),
                     (size * 0.014, size * 0.010, size * 0.007), skin, phase, 0, sides=5)
            ellipsoid(data, end, (size * 0.048, size * 0.036, size * 0.041), skin, phase, 2, segments=6, rings=4, axes=(a, b, up))
        apex = center + up * size * 0.68 - a * size * 0.037
        filament(data, (center, center.lerp(apex, 0.55), apex), (size * 0.050, size * 0.028, size * 0.025), skin, phase, 1)
        ellipsoid(data, apex, (size * 0.056, size * 0.056, size * 0.023), skin, phase, 1, 8, 5, (a, b, up))
    else:
        ellipsoid(data, center + up * size * 0.11, (size * 0.182, size * 0.166, size * 0.095),
                  skin, phase, 2, segments=5, rings=3, axes=(a, b, up))


def drupe(data, junction, direction, size, skin, phase, stage='ripe', detail=False):
    wing, normal = frame(direction)
    center = junction + direction * (0.035 if stage == 'ripe' else 0.028)
    tangent = (direction + wing * 0.32).normalized()
    a, b = frame(tangent)
    cap = center - tangent * size * 0.83
    points = tuple(junction.lerp(cap, t) - normal * 0.0046 * math.sin(math.pi * t) for t in (0.0, 0.22, 0.50, 0.77, 1.0))
    filament(data, points, (0.00069, 0.00063, 0.00055, 0.00050, 0.00048), skin, phase, 1, sides=6 if detail else 4)
    ellipsoid(data, center, (size, size * 0.91, size * 0.97), skin, phase, 0,
              segments=28 if detail else 8, rings=18 if detail else 6, axes=(a, b, tangent), lobes=0.029, dimple=0.16)


def short_spur(data, anchor, direction, skin, phase, label):
    tip = anchor + direction * 0.038
    middle = anchor.lerp(tip, 0.58) + UP * 0.0032
    filament(data, (anchor, middle, tip), (0.0039, 0.0027, 0.0019), skin, phase, label, sides=6)
    return tip


def season_meshes(profile, levels, owner, materials):
    rng = random.Random(profile['seed'] + 203)
    flowers, ripe, green, buds = (CherryMesh() for _ in range(4))
    for shoot in [*levels[3], *levels[4]]:
        axis = shoot.axis
        if rng.random() > (0.91 if axis.order == 4 else 0.63):
            continue
        for group in range(rng.randint(1, 2)):
            fraction = rng.uniform(0.18 + 0.34 * group, 0.61 + 0.29 * group)
            anchor, heading, radius = axis.at(fraction)
            a, b = frame(heading)
            spin = rng.uniform(0.0, math.tau)
            direction = (a * math.cos(spin) + b * math.sin(spin) + heading * 0.27 + UP * 0.23).normalized()
            skin = shoot.skin(fraction * axis.lengths[-1])
            anchor += direction * max(0.0007, radius * 0.55)
            spur = short_spur(flowers, anchor, direction, skin, axis.phase, 3)
            for i in range(rng.randint(2, 5)):
                offset = (a * math.cos(spin + i * 1.36) + b * math.sin(spin + i * 1.36) + direction * 0.73).normalized()
                bloom = spur + offset * rng.uniform(0.027, 0.053)
                size = rng.uniform(0.0094, 0.0148)
                filament(flowers, (spur, spur.lerp(bloom, 0.61) + UP * 0.002, bloom),
                         (0.0007, 0.00049, 0.00042), skin, axis.phase, 1, sides=4)
                blossom(flowers, bloom, (offset * 0.77 + UP * rng.uniform(-0.15, 0.56)).normalized(),
                        size, spin + i, skin, axis.phase, closed=i > 1 and rng.random() < 0.26)
            if rng.random() < 0.16:
                for stage, batch in (('ripe', ripe), ('green', green)):
                    tip = short_spur(batch, anchor, direction, skin, axis.phase, 1)
                    for side in (-1, 1):
                        down = (-UP + direction * 0.68 + a * side * 0.36).normalized()
                        drupe(batch, tip, down, 0.0051 if stage == 'ripe' else 0.0038, skin, axis.phase, stage)
            if rng.random() < 0.27:
                tip = short_spur(buds, anchor, direction, skin, axis.phase, 0)
                ellipsoid(buds, tip + direction * 0.0032, (0.0025, 0.0025, 0.0058), skin, axis.phase, 0,
                          segments=8, rings=6, axes=(*frame(direction), direction), lobes=0.062)
    specs = [('Blossom', flowers, ('Petal', 'Calyx', 'Anther', 'Twig')),
             ('FruitRipe', ripe, ('FruitRipe', 'Stem')), ('FruitGreen', green, ('FruitGreen', 'Stem')),
             ('Bud', buds, ('Bud',))]
    return [(mesh.object('Cherry_Season_' + name, [materials[key] for key in keys], owner), mesh.weights)
            for name, mesh, keys in specs]


def bark_surface(obj):
    tree = BVHTree.FromObject(obj, bpy.context.evaluated_depsgraph_get())

    def sample(angle, height):
        horizontal = Vector((math.cos(angle), math.sin(angle), 0))
        origin = Vector((-0.055, 0.025, height)) + horizontal * 1.2
        point, normal, _, _ = tree.ray_cast(origin, -horizontal, 1.38)
        return point, normal
    return sample


def patch(data, points, normals, rng, material, size):
    for center, up in zip(points, normals):
        a, b = frame(up)
        base = len(data.vertices)
        data.vertex(center + up * size * rng.uniform(0.14, 0.25), FIXED, 0, 0)
        count = rng.randint(5, 8)
        for i in range(count):
            angle = i * math.tau / count
            radius = size * rng.uniform(0.52, 1.25)
            data.vertex(center + (a * math.cos(angle) + b * math.sin(angle)) * radius + up * size * 0.042, FIXED, 0, 0)
        for i in range(count):
            data.face((base, base + 1 + i, base + 1 + (i + 1) % count), ((0.5, 0.5), (0, 0), (1, 0)), material)


def habitats(profile, solid, owner, materials):
    bpy.context.view_layer.update()
    rng = random.Random(profile['seed'] + 538)
    surface = bark_surface(solid)
    lichen, moss, curls, gum = (CherryMesh() for _ in range(4))
    for angle, elevation, spread in ((-2.46, 0.94, 0.079), (-1.44, 0.47, 0.11), (1.48, 0.55, 0.15), (2.5, 1.64, 0.11),
                                    (0.74, 0.75, 0.07), (-0.47, 1.43, 0.085), (1.08, 1.32, 0.06)):
        for _ in range(rng.randint(28, 74)):
            center, normal = surface(angle + rng.gauss(0, spread * 1.80), elevation + rng.gauss(0, spread))
            if center is not None:
                patch(lichen, [center + normal * 0.0007], [normal], rng, 0, rng.uniform(0.003, 0.011))
    for angle, h, count in ((-2.67, 0.103, 96), (0.74, 0.073, 86), (1.54, 0.12, 73)):
        for _ in range(count):
            point, normal = surface(angle + rng.gauss(0, 0.23), max(0.005, h + rng.gauss(0, 0.040)))
            if point is None:
                continue
            patch(moss, [point + normal * 0.001], [normal], rng, 0, rng.uniform(0.003, 0.010))
            for n in range(4):
                lateral = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 1))) * 0.006
                tip = point + lateral + normal * rng.uniform(0.003, 0.011) + UP * 0.004
                filament(moss, (point, point.lerp(tip, 0.52), tip), (0.00072, 0.00048, 0.00009), FIXED, 0, 0, sides=3)
    for a, h, width in ((-1.45, 1.58, 0.111), (-1.91, 1.36, 0.059), (-0.93, 0.87, 0.070), (1.74, 2.31, 0.082),
                        (2.84, 1.73, 0.099), (-2.82, 2.72, 0.054), (-1.68, 2.18, 0.037), (0.69, 1.34, 0.094)):
        rows = []
        for i in range(23):
            t = i / 22
            envelope = 0.18 + 0.82 * math.sin(t * math.pi)**0.75
            direction = a + width * (t - 0.5) / 0.34
            base_height = h + 0.0025 * math.sin(t * 7 + a) + 0.00072 * math.sin(t * 44 + h)
            row = []
            for j in range(3):
                y = base_height - j * 0.0024 * envelope
                pos, normal = surface(direction, y)
                if pos is None:
                    break
                curl = j * j * 0.00053 * envelope * (0.72 + 0.28 * rng.random())
                row.append(len(curls.vertices))
                curls.vertex(pos + normal * (-0.00026 + curl), FIXED, 0, 0)
            if len(row) == 3:
                rows.append(row)
        for left, right in zip(rows, rows[1:]):
            for j in range(2):
                curls.face((left[j], left[j + 1], right[j + 1], right[j]), ((0, 1), (0, 0), (1, 0), (1, 1)))
    spot, normal = surface(-1.18, 1.72)
    if spot is not None:
        a, b = frame(normal)
        ellipsoid(gum, spot - normal * 0.0055, (0.022, 0.012, 0.007), FIXED, 0, 1,
                  segments=18, rings=10, axes=(a, b, normal), lobes=0.18)
        for side, height, size in ((0.002, 0.006, 0.0072), (-0.006, -0.008, 0.0061), (0.008, -0.018, 0.0039)):
            center = spot + a * side + UP * height + normal * 0.0018
            ellipsoid(gum, center, (size * 0.65, size * 1.51, size * 0.69), FIXED, 0, 0,
                      segments=16, rings=10, axes=(a, b, normal), lobes=0.088)
    return [lichen.object('Cherry_Habitat_Lichen', [materials['Lichen']], owner),
            moss.object('Cherry_Habitat_Moss', [materials['Moss']], owner),
            curls.object('Cherry_Habitat_Exfoliation', [materials['Wound']], owner),
            gum.object('Cherry_Optional_Gum', [materials['Gum'], materials['Wound']], owner)]


def flower_specimen(owner, materials, base=(0, 0, 0)):
    data = CherryMesh()
    start, heading = Vector(base), Vector((0.32, 0.67, 0.58)).normalized()
    tip = short_spur(data, start, heading, FIXED, 0.0, 3)
    for index, end in enumerate(((-0.025, 0.044, 0.032), (0.008, 0.056, 0.038), (0.039, 0.036, 0.022), (0.027, 0.062, 0.033))):
        flower = start + Vector(end)
        filament(data, (tip, tip.lerp(flower, 0.52) + UP * 0.003, flower), (0.00077, 0.00058, 0.00041), FIXED, 0, 1, 8)
        up = Vector((0.25 * (index - 1), -0.15 + index * 0.22, 1)).normalized()
        blossom(data, flower, up, (0.0129, 0.0118, 0.0138, 0.0113)[index], index * 0.48, FIXED, 0, True, index == 3)
    obj = data.object('Cherry_Botany_FloweringSpur', [materials[key] for key in ('Petal', 'Calyx', 'Anther', 'Twig')], owner)
    obj.asset_mark()
    return obj


def fallen_assets(owner, materials):
    fruit, petal_data = CherryMesh(), CherryMesh()
    drupe(fruit, Vector((-0.028, -0.006, 0.012)), Vector((0.97, 0.05, -0.11)).normalized(),
          0.0061, FIXED, 0, detail=True)
    petal(petal_data, Vector((0, -0.0071, 0.0014)), Vector((0, 1, 0)), UP, 0.013, 0.0049, FIXED, 0, 0, True)
    resources = [('FallenFruit', fruit, ('FruitRipe', 'Stem')), ('FallenPetal', petal_data, ('Petal',))]
    result = []
    for name, mesh, keys in resources:
        obj = mesh.object('Cherry_' + name, [materials[key] for key in keys], owner)
        obj.asset_mark()
        obj.asset_data.description = 'Prunus avium ground litter, scale 1 m per unit.'
        result.append(obj)
    return result
