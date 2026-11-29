"""Editable flowers, capsule stages and district-specific basal microhabitats."""

import math
import random

import bpy
from mathutils import Quaternion, Vector
from mathutils.bvhtree import BVHTree

from oak_geometry import MeshData, UP
from kapok_canopy import stalk
from kapok_geometry import weight
from kapok_materials import organ_uv


def uv_for(index):
    return lambda u, v: organ_uv(index, u, v)


def ovoid(data, center, sizes, color, sides=14, rows=8):
    origin = len(data.vertices)
    data.vertices.append(center + UP * sizes[2])
    for i in range(1, rows):
        angle = math.pi * i / rows
        for j in range(sides):
            turn = j * math.tau / sides
            data.vertices.append(center + Vector((sizes[0] * math.sin(angle) * math.cos(turn),
                                                  sizes[1] * math.sin(angle) * math.sin(turn),
                                                  sizes[2] * math.cos(angle))))
    tail = len(data.vertices)
    data.vertices.append(center - UP * sizes[2])
    for row in range(rows):
        for j in range(sides):
            k = (j + 1) % sides
            u, u_next = j / sides, (j + 1) / sides
            v0, v1 = 1 - row / rows, 1 - (row + 1) / rows
            upper = origin + 1 + (row - 1) * sides
            lower = upper + sides
            if row == 0:
                vertices, uv = (origin, lower + j, lower + k), ((.5, 1), (u, v1), (u_next, v1))
            elif row == rows - 1:
                vertices, uv = (upper + j, tail, upper + k), ((u, v0), (.5, 0), (u_next, v0))
            else:
                vertices, uv = (upper + j, lower + j, lower + k, upper + k), ((u, v0), (u, v1), (u_next, v1), (u_next, v0))
            data.face(vertices, tuple(organ_uv(color, *p) for p in uv))


def shell(data, rings, outer, inside, closed=False, thickness=.00048):
    width = len(rings[0])
    origin = len(data.vertices)
    for ring in rings:
        data.vertices.extend(ring)
    inner = len(data.vertices)
    for row, ring in enumerate(rings):
        for column, p in enumerate(ring):
            before = (column - 1) % width if closed else max(0, column - 1)
            after = (column + 1) % width if closed else min(width - 1, column + 1)
            across = ring[after] - ring[before]
            along = rings[min(row + 1, len(rings) - 1)][column] - rings[max(0, row - 1)][column]
            normal = across.cross(along).normalized()
            data.vertices.append(p - normal * thickness)
    sides = width if closed else width - 1
    for start, index, reverse in ((origin, outer, False), (inner, inside, True)):
        for row in range(len(rings) - 1):
            a, b = start + row * width, start + (row + 1) * width
            v0, v1 = row / (len(rings) - 1), (row + 1) / (len(rings) - 1)
            for j in range(sides):
                k = (j + 1) % width
                order = (a + j, a + k, b + k, b + j)
                uv = [(j / sides, v0), ((j + 1) / sides, v0), ((j + 1) / sides, v1), (j / sides, v1)]
                if reverse:
                    order, uv = order[::-1], uv[::-1]
                data.face(order, tuple(organ_uv(index, *p) for p in uv))
    offsets = [(j, (j + 1) % width) for j in range(sides)]
    border = [((len(rings) - 1) * width + b, (len(rings) - 1) * width + a) for a, b in offsets]
    if not closed:
        border += [((i + 1) * width, i * width) for i in range(len(rings) - 1)]
        border += [((i + 1) * width - 1, (i + 2) * width - 1) for i in range(len(rings) - 1)]
    for a, b in [*offsets, *border]:
        data.face((origin + a, inner + a, inner + b, origin + b),
                  tuple(organ_uv(outer, u, v) for u, v in ((.42, .16), (.56, .16), (.56, .22), (.42, .22))))


def blossom(past_bud=False, detailed=True):
    data = MeshData()
    stalk(data, [Vector(), Vector((.004, .002, .021)), Vector((.009, .003, .035))],
          [.00151, .00128, .00118], 8 if detailed else 5, uv_for(2))
    p = Vector((.009, .003, .037))
    if past_bud:
        ovoid(data, p + UP * .012, (.0074, .0071, .0128), 0, 12, 8)
        ovoid(data, p + UP * .0037, (.0062, .0060, .0069), 2, 12, 6)
        return data
    rows = 9 if detailed else 5
    calyx_rings = []
    for i in range(rows):
        s = i / (rows - 1)
        radius = .0032 + .0041 * s**.67
        calyx_rings.append([p + Vector((radius * math.cos(j * math.tau / 15), radius * math.sin(j * math.tau / 15),
                                       .0128 * s - .0025 * s**9 * math.cos(j * math.tau / 3))) for j in range(15)])
    shell(data, calyx_rings, 2, 7, closed=True, thickness=.00072)
    stalk(data, [p, p + UP * .017], [.0028, .00182], 10, uv_for(7))
    for j in range(5):
        angle = (j + .13) * math.tau / 5
        heading, across = Vector((math.cos(angle), math.sin(angle), 0)), Vector((-math.sin(angle), math.cos(angle), 0))
        rings = []
        for i in range(rows + 3):
            s = i / (rows + 2)
            spread = .0007 + .0063 * math.sin(math.pi * (.81 * s))**.9
            spread *= 1 - .76 * s**12
            reach = .0031 + .031 * s**1.23
            lift = .0078 + .0169 * math.sin(math.pi * .73 * s) + .0023 * math.sin(j) * s
            rings.append([p + heading * (reach - .0025 * s * q*q) + across * (spread * q)
                          + UP * (lift + .0048 * q*q * s + .0015 * q * math.sin(8 * s + j))
                          for q in (-1., -.57, 0., .53, 1.)])
        shell(data, rings, 0, 0, thickness=.00028)
        filament = p + heading * (.0112 + j * .00034) + UP * (.0298 + math.sin(j) * .0027)
        stalk(data, [p + UP * .008, p + heading * .0038 + UP * .019, filament],
              [.0010, .00071, .00053], 5 if detailed else 3, uv_for(0))
        ovoid(data, filament, (.0028, .00165, .00144), 1, 9 if detailed else 5, 5)
    stalk(data, [p + UP * .009, p + UP * .026, p + Vector((.0010, .00046, .041))],
          [.0012, .00091, .00063], 6 if detailed else 4, uv_for(0))
    ovoid(data, p + Vector((.0010, .00046, .041)), (.0015, .0014, .00129), 1, 8, 5)
    return data


def closed_capsule(dry=False):
    data = MeshData()
    stalk(data, [Vector(), Vector((.009, -.002, -.022)), Vector((.015, 0, -.039))],
          [.00315, .00255, .00244], 10, uv_for(7 if dry else 2))
    center = Vector((.015, 0, -.108))
    ovoid(data, center + UP * .067, (.0093, .0089, .009), 7 if dry else 2, 10, 7)
    origin = len(data.vertices)
    data.vertices.append(center + UP * .073)
    rows, sides = 14, 35
    for i in range(1, rows):
        t = i / rows
        f = math.pi * t
        for j in range(sides):
            a = math.tau * j / sides
            r = (.0325 if dry else .0350) * math.sin(f) ** .69 * (1 + .043 * math.cos(5 * a) + .018 * math.sin(3 * a + 8 * t))
            data.vertices.append(center + Vector((r * math.cos(a) + .007 * math.sin(f) * t, r * math.sin(a), .074 * math.cos(f))))
    tail = len(data.vertices)
    data.vertices.append(center - UP * .074)
    for row in range(rows):
        for j in range(sides):
            k = (j + 1) % sides
            u, u_next, v0, v1 = j / sides, (j + 1) / sides, row / rows, (row + 1) / rows
            upper = origin + 1 + (row - 1) * sides
            lower = upper + sides
            if row == 0:
                ids, uv = (origin, lower + j, lower + k), ((.5, v0), (u, v1), (u_next, v1))
            elif row == rows - 1:
                ids, uv = (upper + j, tail, upper + k), ((u, v0), (.5, v1), (u_next, v0))
            else:
                ids, uv = (upper + j, lower + j, lower + k, upper + k), ((u, v0), (u, v1), (u_next, v1), (u_next, v0))
            data.face(ids, tuple(organ_uv(4 if dry else 3, *p) for p in uv))
    return data


def open_capsule(seed, detailed=True):
    data = MeshData()
    rng = random.Random(seed)
    stalk(data, [Vector(), Vector((.002, 0, -.018)), Vector((.002, .001, -.037))], [.0034, .0027, .0026], 8, uv_for(7))
    hub = Vector((.002, .001, -.035))
    ovoid(data, hub - UP * .005, (.013, .0105, .014), 7, 12, 8)
    for idx in range(5):
        a = idx * math.tau / 5
        toward, across = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
        rows = []
        for i in range(19):
            s = i / 18
            spread = .0025 + .0191 * math.sin(math.pi * s)**.87
            opening = .075 + .017 * math.sin(idx * 2.1)
            rows.append([hub + toward * (.006 + opening * s**.92 + .019 * math.sin(math.pi * s) - .013 * t*t * math.sin(math.pi * s))
                         + across * spread * t + UP * (-.124 * s + .018 * s**4 + .004 * t * t) for t in (-1., -.57, 0., .57, 1.)])
        shell(data, rows, 4, 7, thickness=.00115)
    for i in range(26 if detailed else 11):
        theta = rng.random() * math.tau
        out = Vector((math.cos(theta), math.sin(theta), rng.uniform(-.35, .35)))
        vertical = rng.uniform(.008, .101)
        center = hub - UP * vertical + out * rng.uniform(.005, .026)
        seedpoint = center + out * .007
        ovoid(data, seedpoint, (.00305, .0026, .0030), 6, 11 if detailed else 6, 8 if detailed else 4)
        for fiber in range(108 if detailed else 18):
            jitter = Vector(tuple(rng.uniform(-1, 1) for _ in range(3))).normalized()
            drift = (out * .72 + jitter * .77 + UP * rng.uniform(-.53, .10)).normalized()
            length = rng.uniform(.008, .034)
            start = center + jitter * rng.uniform(.0004, .0027)
            side = drift.cross(jitter) * rng.uniform(.10, .38)
            points = [start + length * (drift * s + side * (math.sin(s * 3.61) - .09 * s)
                                       - UP * (.18 * s**2.8)) for s in (0., .22, .49, .76, 1.)]
            strand = rng.uniform(.000038, .000135)
            stalk(data, points, [1.29 * strand, strand, .88 * strand, .67 * strand, .29 * strand], 3, uv_for(5))
    return data


def append(data, module, location, rotation, size, phase=0, order=0):
    start = len(data.vertices)
    points = [location + rotation @ (p * size) for p in module.vertices]
    data.vertices.extend(points)
    data.colors.extend(weight(p, order, phase) for p in points)
    data.faces.extend(tuple(i + start for i in face) for face in module.faces)
    data.materials.extend(module.materials)
    data.uvs.extend(module.uvs)


def organ_modules(collection, review, material, templates, foliage_material, seed):
    named = {"Flower": blossom(), "FlowerBud": blossom(past_bud=True), "GreenCapsule": closed_capsule(),
             "DryCapsule": closed_capsule(dry=True), "OpenCapsule": open_capsule(seed)}
    for name, data in named.items():
        obj = data.object("Kapok_Organ_" + name, [material], collection)
        obj.asset_mark()
        obj.asset_data.description = "Ceiba pentandra organ. Origin at the point of attachment. Scale in metres."
    litter = MeshData()
    append(litter, named["OpenCapsule"], Vector((0, 0, .074)),
           Quaternion(Vector((1, 0, 0)), math.radians(78)), 1)
    litter.object("Kapok_Organ_FallenCapsule", [material], collection)
    nodes = []
    for index in range(3):
        leaf = templates[index].high.object(f"Leaf Study {index + 1}", [foliage_material], review)
        leaf.location = (58.81 + .163 * index, -.043 + .073 * (index % 2), 1.283 + .021 * index)
        nodes.append(Vector(leaf.location))
        leaf.rotation_euler = (.2 * index, -.13 + index * .12, (-.75, .08, .71)[index])
    twig = MeshData()
    stalk(twig, [Vector((58.67, -.093, 1.263)), *nodes, Vector((59.22, .042, 1.319))],
          [.0081, .0061, .0052, .0038, .00175], 14, uv_for(7))
    twig.object("Kapok Study Twig", [material], review)
    bloom = named["Flower"].object("Kapok Flower Study", [material], review)
    bloom.location = (61.297, .014, 1.25)
    bloom.rotation_euler = (.35, -.16, .22)
    bud = named["FlowerBud"].object("Kapok Adjacent Bud Study", [material], review)
    bud.location = (61.333, .031, 1.257)
    bud.rotation_euler = (-.18, .45, -.35)
    segment = MeshData()
    stalk(segment, [Vector((61.24, .015, 1.231)), bloom.location.copy(), bud.location.copy(), Vector((61.376, .052, 1.253))],
          [.0057, .0042, .003, .0016], 14, uv_for(7))
    segment.object("Kapok Flowering Bough Study", [material], review)
    pod = named["GreenCapsule"].object("Kapok Hanging Fruit Study", [material], review)
    pod.location = (61.72, 0, 1.376)
    pod.rotation_euler = (.12, -.09, .38)
    dry = named["DryCapsule"].object("Kapok Dry Fruit Study", [material], review)
    dry.location = (61.81, .035, 1.356)
    dry.rotation_euler = (-.30, .13, .67)
    opened = named["OpenCapsule"].object("Kapok Floss Study", [material], review)
    opened.location = (62.00, -.027, 1.357)
    opened.rotation_euler = (.62, .2, -.42)
    return named


def reproductive_clusters(bough, shoots, materials, owner, rng):
    cut = {"Bloom": blossom(detailed=False), "Bud": blossom(past_bud=True, detailed=False),
           "Green": closed_capsule(), "Dry": closed_capsule(True),
           "Open": open_capsule(int(rng.random() * 999_999), detailed=False)}
    flowers, green, ripe = MeshData(), MeshData(), MeshData()
    probes = rng.sample(shoots, min(19, len(shoots)))
    for i, shoot in enumerate(probes):
        p, heading, _ = shoot.at(rng.uniform(.23, .74))
        for j in range(rng.randint(2, 4)):
            curl = Quaternion(heading, j * 1.98)
            stem = Vector((rng.uniform(-.39, .39), rng.uniform(-.27, .37), -.9))
            append(flowers, cut["Bud" if (i + j) % 4 == 0 else "Bloom"], p, curl @ UP.rotation_difference(stem), rng.uniform(.81, 1.11),
                   bough.phase, 4)
        stem = Vector((rng.uniform(-.22, .22), rng.uniform(-.14, .14), .96))
        swing = UP.rotation_difference(stem)
        append(green, cut["Green"], p, swing, rng.uniform(.83, 1.16), bough.phase, 4)
        append(ripe, cut["Open" if i % 7 == 1 else "Dry"], p, swing, rng.uniform(.88, 1.12), bough.phase, 4)
    return [data.object(f"Kapok_Season_{state}_{bough.name}", [materials["Organ"]], owner)
            for state, data in (("Bloom", flowers), ("GreenFruit", green), ("RipeFruit", ripe))]


def basal_habitats(solid, collection, material, seed):
    rng = random.Random(seed)
    tree = BVHTree.FromObject(solid, bpy.context.evaluated_depsgraph_get())
    data = MeshData()
    for center, size, count in [((-.45, -2.57), .33, 30), ((.54, -1.30), .42, 34),
                                ((1.66, .43), .61, 44), ((-1.15, 1.41), .45, 38),
                                ((-1.81, -.89), .31, 22), ((.66, 2.4), .31, 20)]:
        for _ in range(count):
            x, y = (coord + rng.uniform(-size, size) for coord in center)
            point, normal, _, _ = tree.ray_cast(Vector((x, y, 7.)), -UP, 7.)
            if point is None or not .045 < point.z < 1.25 or normal.z < .22:
                continue
            for i in range(rng.randint(7, 17)):
                theta = rng.random() * math.tau
                across = Vector((math.cos(theta), math.sin(theta), 0))
                base = point + across * rng.uniform(.001, .038)
                if (hit := tree.ray_cast(base + normal * .092, -normal, .16)[0]) is None:
                    continue
                height = rng.uniform(.007, .026)
                origin = len(data.vertices)
                side = UP.cross(across) * rng.uniform(.0008, .0027)
                data.vertices.extend([hit + side, hit - side, hit + normal * height * .44 + across * height * .21,
                                      hit + normal * height + across * height * .48])
                data.colors.extend([(0, 0, 0, 0)] * 4)
                u = rng.uniform(.10, .35)
                data.face((origin, origin + 1, origin + 2), ((u, .17), (u + .044, .18), (u + .027, .48)))
                data.face((origin + 1, origin + 3, origin + 2), ((u + .044, .18), (u + .031, .72), (u + .027, .48)))
    for index in range(92):
        angle = rng.uniform(-math.pi, math.pi)
        radial = Vector((math.cos(angle), math.sin(angle), 0))
        ray = radial * 3 + UP * rng.uniform(.58, 5.7)
        point, normal, _, _ = tree.ray_cast(ray, -radial, 3.)
        if point is None:
            continue
        side = normal.cross(UP).normalized()
        tangent = side.cross(normal)
        radius = rng.uniform(.012, .047)
        sides = rng.randint(11, 17)
        border, border_uv = [], []
        for j in range(sides):
            theta = j * math.tau / sides
            spread = rng.uniform(.46, 1.23)
            x, y = math.cos(theta), math.sin(theta)
            hint = point + radius * spread * (side * x + tangent * y * 1.31)
            result = tree.ray_cast(hint + normal * .072, -normal, .14)[0]
            if result is None:
                break
            border.append(result + normal * .0012)
            border_uv.append((.74 + x * spread * .143, .50 + y * spread * .24))
        if len(border) != sides:
            continue
        start = len(data.vertices)
        data.vertices.append(point + normal * .0016)
        data.vertices.extend(border)
        data.colors.extend([(0, 0, 0, 0)] * (sides + 1))
        for j in range(sides):
            k = (j + 1) % sides
            data.face((start, start + 1 + j, start + 1 + k), ((.74, .50), border_uv[j], border_uv[k]))
    obj = data.object("Kapok_Habitat_BasalPatches", [material], collection)
    return obj
