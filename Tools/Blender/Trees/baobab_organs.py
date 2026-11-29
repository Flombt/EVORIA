"""Hanging flowers, velvety capsules and a longitudinal fruit section."""

import math
import random

from mathutils import Vector

from baobab_canopy import strip_tube
from baobab_materials import organ_uv
from oak_geometry import MeshData


DOWN = Vector((0, 0, -1))
STILL = (0, 0, 0, 0)
SURFACES = ("organs", "petals")


def pipe(data, points, radii, cell, sides=7, material=0, color=STILL, caps=True):
    strip_tube(data, points, radii, sides, color, lambda u, v: organ_uv(u, v, cell), material, caps)


def ellipsoid(data, center, axes, radii, cell, material=0, length_steps=10, sides=14, surface=0.0):
    start = len(data.vertices)
    for i in range(1, length_steps):
        phi = math.pi * i / length_steps
        for j in range(sides):
            theta = math.tau * j / sides
            ring = math.sin(phi)
            noise = 1.0 + surface * ring * (0.57 * math.sin(3 * theta + phi * 4.7)
                                          + 0.26 * math.cos(5 * theta - phi * 7.1)
                                          + 0.17 * math.sin(7 * theta + 1.7 * phi))
            data.vertices.append(center + axes[0] * radii[0] * math.cos(theta) * ring * noise
                                 + axes[1] * radii[1] * math.sin(theta) * ring * noise
                                 + axes[2] * radii[2] * math.cos(phi) * noise)
            data.colors.append(STILL)
    for i in range(length_steps - 2):
        a = start + i * sides
        s0, s1 = (i + 1) / length_steps, (i + 2) / length_steps
        for j in range(sides):
            k = (j + 1) % sides
            u, v = j / sides, (j + 1) / sides
            data.face((a + j, a + sides + j, a + sides + k, a + k),
                      (organ_uv(u, s0, cell), organ_uv(u, s1, cell),
                       organ_uv(v, s1, cell), organ_uv(v, s0, cell)), material)
    for i, sign in ((0, 1), (length_steps - 2, -1)):
        point = len(data.vertices)
        data.vertices.append(center + sign * axes[2] * radii[2])
        data.colors.append(STILL)
        a = start + i * sides
        for j in range(sides):
            k = (j + 1) % sides
            order = (point, a + j, a + k) if sign > 0 else (point, a + k, a + j)
            uvs = (organ_uv((j + 0.5) / sides, 0 if sign > 0 else 1, cell),
                   organ_uv(j / sides, (1 if sign > 0 else length_steps - 1) / length_steps, cell),
                   organ_uv((j + 1) / sides, (1 if sign > 0 else length_steps - 1) / length_steps, cell))
            data.face(order, uvs if sign > 0 else (uvs[0], uvs[2], uvs[1]), material)


XYZ = tuple(Vector(p) for p in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))


def stalk(data, origin, length, direction, color):
    side = Vector((math.cos(direction), math.sin(direction), 0))
    points = [origin + DOWN * (length * t) + side * (length * (0.10 * math.sin(3.0 * t) + 0.10 * t))
              for t in (0, 0.14, 0.32, 0.56, 0.76, 0.90, 1.0)]
    pipe(data, points, [0.0037, 0.0032, 0.0027, 0.0023, 0.0024, 0.0032, 0.004], 3, color=color)
    return points[-1]


def petal(data, crown, angle, rng, detail, sepal=False):
    right = Vector((math.cos(angle), math.sin(angle), 0))
    side = Vector((-right.y, right.x, 0))
    rows, cols = ((28, 15) if detail else (10, 7))
    offset = len(data.vertices)
    stretch = rng.uniform(0.92, 1.12)
    for i in range(rows):
        t = i / (rows - 1)
        positions = (0.0,) if not sepal and i == rows - 1 else tuple(2 * j / (cols - 1) - 1 for j in range(cols))
        for x in positions:
            if sepal:
                width = 0.016 * (0.11 + 0.89 * max(0, math.sin(math.pi * t**1.22))**0.61) * (1 - 0.66 * t**9)
                radial = (0.008 + 0.049 * t * (1.16 - 0.23 * t**3)) * stretch
                down = 0.010 + 0.041 * t - 0.045 * t**3 + 0.004 * x*x
            else:
                edge = math.sin(math.pi * (t**1.67))**0.56
                width = (0.038 * edge + 0.0035 * (1 - t)**9) * (1 + x * math.sin(angle + 7.2 * t) * 0.10)
                ruffle = abs(x)**2 * edge * math.sin(t * 25 + x * 3 + angle * 5) * 0.0036
                radial = (0.009 + 0.094 * t * (1.09 - 0.10 * t**3) - 0.013 * x*x * edge * t**2) * stretch
                down = 0.016 + 0.073 * t - 0.079 * t**4 + 0.019 * x*x * edge + ruffle
            data.vertices.append(crown + right * radial + side * (width * x) + DOWN * down)
            data.colors.append(STILL)
    for i in range(rows - (1 if sepal else 2)):
        for j in range(cols - 1):
            a = offset + i * cols + j
            uv = [(j / (cols - 1), i / (rows - 1)), ((j + 1) / (cols - 1), i / (rows - 1)),
                  ((j + 1) / (cols - 1), (i + 1) / (rows - 1)), (j / (cols - 1), (i + 1) / (rows - 1))]
            data.face((a, a + 1, a + cols + 1, a + cols),
                      tuple(organ_uv(u, v, 3 if sepal else 0) for u, v in uv), 0 if sepal else 1)
    if not sepal:
        start = offset + (rows - 2) * cols
        tip = start + cols
        below = (rows - 2) / (rows - 1)
        for j in range(cols - 1):
            data.face((start + j, start + j + 1, tip),
                      (organ_uv(j / (cols - 1), below, 0), organ_uv((j + 1) / (cols - 1), below, 0),
                       organ_uv(0.5, 1.0, 0)), 1)


def flower(data, origin, length, seed, form="Open", detail=False, color=STILL):
    rng = random.Random(seed)
    direction = rng.uniform(0, math.tau)
    crown = stalk(data, origin, length, direction, color)
    ellipsoid(data, crown + DOWN * 0.008, XYZ, (0.018, 0.016, 0.020), 3)
    if form == "Bud":
        ellipsoid(data, crown + DOWN * 0.044, XYZ, (0.039, 0.037, 0.044), 0, 1, 14, 24)
        for j in range(5):
            side = Vector((math.cos(direction + j * math.tau / 5), math.sin(direction + j * math.tau / 5), 0))
            pipe(data, [crown - 0.004 * DOWN + side * 0.012, crown + DOWN * 0.025 + side * 0.032,
                        crown + DOWN * 0.054 + side * 0.036, crown + DOWN * 0.082 + side * 0.014],
                 [0.004, 0.0036, 0.0027, 0.0011], 3, 5)
        return crown
    for j in range(5):
        theta = direction + j * math.tau / 5 + rng.uniform(-0.055, 0.055)
        petal(data, crown, theta, rng, detail)
        petal(data, crown, theta + 0.31, rng, detail, sepal=True)
    heart = crown + DOWN * 0.087
    pipe(data, [crown + DOWN * 0.024, crown + DOWN * 0.053, heart, heart + DOWN * 0.023],
         [0.010, 0.009, 0.0095, 0.0064], 0, 13, material=1)
    n = 194 if detail else 48
    for i in range(n):
        angle = i * 2.399963 + rng.uniform(-0.20, 0.20)
        right = Vector((math.cos(angle), math.sin(angle), 0))
        side = Vector((-right.y, right.x, 0))
        t = rng.uniform(-0.11, 1.0)
        spread = math.sqrt(max(0.16, 1 - t*t)) * rng.uniform(0.032, 0.044)
        start = heart + right * rng.uniform(0.0050, 0.0094) + DOWN * rng.uniform(-0.012, 0.013)
        end = heart + right * spread + DOWN * (0.009 + t * 0.036)
        steps = (0, 0.22, 0.43, 0.63, 0.83, 1.0) if detail else (0, 0.34, 0.69, 1.0)
        curve = rng.uniform(0.007, 0.016)
        lateral = rng.uniform(-0.006, 0.006)
        points = [start.lerp(end, f) + math.sin(math.pi * f) * (side * lateral - DOWN * curve) for f in steps]
        pipe(data, points, [0.00056 - 0.00023 * f for f in steps], 0, 5 if detail else 3, material=1, caps=False)
        ellipsoid(data, end, (right, side, XYZ[2]), (0.00126, 0.00079, 0.00068), 6,
                  length_steps=5 if detail else 3, sides=7 if detail else 4)
    style = heart + DOWN * 0.068 + XYZ[0] * rng.uniform(-0.02, 0.014)
    pipe(data, [crown + DOWN * 0.05, heart, heart.lerp(style, 0.70) + XYZ[1] * 0.011, style],
         [0.0018, 0.0013, 0.0011, 0.00105], 0, 7)
    for j in range(5):
        side = Vector((math.cos(j * math.tau / 5), math.sin(j * math.tau / 5), 0))
        pipe(data, [style, style + DOWN * 0.002 + side * 0.0029, style + DOWN * 0.0025 + side * 0.0041],
             [0.0010, 0.00087, 0.00051], 0, 5)
    return crown


def capsule_point(t, theta, scale, inner):
    shape = max(0.007, math.sin(math.pi * t**0.94))**0.62
    radius = (0.075 - inner) * shape * scale
    warp = 1 + math.sin(theta * 3 + 1.1) * 0.044 + math.cos(5 * theta - 2.8 * t) * 0.022
    return Vector((0.014 * t*t * scale + radius * math.cos(theta) * warp,
                   0.91 * radius * math.sin(theta) * warp, -(0.269 - 2 * inner) * t * scale - inner * scale))


def fruit(data, origin, length, seed, form="Mature", detail=False):
    rng = random.Random(seed)
    mature = form != "Immature"
    opened = form == "Section"
    crown = stalk(data, origin, length, rng.uniform(0, math.tau), STILL) if length else origin
    scale = rng.uniform(0.83, 1.15) * (1 if mature else 0.68)
    rows, cols = (40, 50) if detail else (16, 18)
    span = math.pi if opened else math.tau
    stride = cols + 1 if opened else cols
    surfaces = []
    for inner in (0.0, 0.007) if opened else (0.0,):
        start = len(data.vertices)
        surfaces.append(start)
        for i in range(rows):
            for j in range(stride):
                p = capsule_point(i / (rows - 1), span * j / cols, scale, inner)
                data.vertices.append(crown + p)
                data.colors.append(STILL)
        for i in range(rows - 1):
            for j in range(cols):
                row = start + i * stride
                second = (j + 1) % stride
                ids = (row + j, row + stride + j, row + stride + second, row + second)
                sv = [(j / cols, i / (rows - 1)), (j / cols, (i + 1) / (rows - 1)),
                      ((j + 1) / cols, (i + 1) / (rows - 1)), ((j + 1) / cols, i / (rows - 1))]
                uv = tuple(organ_uv(u, v, 7 if inner else 2 if mature else 1) for u, v in sv)
                data.face(ids[::-1] if inner else ids, uv[::-1] if inner else uv)
        if not opened:
            for index, flip in ((0, False), (rows - 1, True)):
                a = start + index * stride
                side = range(cols - 1, -1, -1) if flip else range(cols)
                data.face(tuple(a + j for j in side),
                          tuple(organ_uv(0.5 + 0.4 * math.cos(math.tau * j / cols),
                                         0.5 + 0.4 * math.sin(math.tau * j / cols), 2 if mature else 1)
                                for j in side))
    if opened:
        a, b = surfaces
        for i in range(rows - 1):
            j = i * (cols + 1)
            for edge in (0, cols):
                c = j + edge
                ids = (a + c, b + c, b + c + cols + 1, a + c + cols + 1)
                data.face(ids if edge == 0 else ids[::-1], tuple(organ_uv(u, v, 7)
                                                                for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))))
        for index in (0, rows - 1):
            row = index * stride
            for j in range(cols):
                ids = (a + row + j, a + row + j + 1, b + row + j + 1, b + row + j)
                data.face(ids if index == 0 else ids[::-1],
                          tuple(organ_uv(u, v, 7) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))))
        for i in range(54 if detail else 20):
            t = rng.uniform(0.11, 0.91)
            angle = rng.uniform(0.39, math.pi - 0.39)
            p = crown + capsule_point(t, angle, scale, 0.014)
            p.y *= rng.uniform(0.62, 0.91)
            size = rng.uniform(0.008, 0.022)
            a = rng.uniform(0, math.tau)
            plane = (Vector((math.cos(a), 0, -math.sin(a))), XYZ[1], Vector((math.sin(a), 0, math.cos(a))))
            ellipsoid(data, p, plane, (size * 1.23, size * 0.81, size * rng.uniform(0.80, 1.13)), 4,
                      length_steps=10, sides=12, surface=0.29)
            if rng.random() < 0.43:
                displacement = Vector((rng.uniform(-0.77, 0.77) * size, -size * rng.uniform(0.52, 0.75),
                                       rng.uniform(-0.52, 0.52) * size))
                ellipsoid(data, p + displacement, plane, (0.0069, 0.0033, 0.0049),
                          5, length_steps=9, sides=13, surface=0.10)
            if detail and i % 3 == 0:
                end = p + Vector((rng.uniform(-0.013, 0.015), -0.008, rng.uniform(0.008, 0.024)))
                pipe(data, [p, p.lerp(end, 0.51) + Vector((0.002, -0.010, -0.003)), end],
                     [0.00068, 0.00052, 0.00031], 7, 5)
    return crown


def modules(owner, materials, seed):
    outputs = {}
    surfaces = [materials[key] for key in SURFACES]
    for form in ("Open", "Bud"):
        data = MeshData()
        flower(data, Vector((0, 0, 0)), 0.32 if form == "Open" else 0.24, seed + 3, form, detail=True)
        obj = data.object("Accessory_Flower_" + form, surfaces, owner)
        obj.asset_mark()
        obj.asset_data.description = "Adansonia digitata · flowering module, origin at the peduncle attachment"
        outputs["Flower_" + form] = obj
    for i, form in enumerate(("Immature", "Mature", "Section")):
        data = MeshData()
        fruit(data, Vector((0, 0, 0)), 0 if form == "Section" else 0.39, seed + i, form, detail=True)
        obj = data.object("Accessory_Capsule_" + form, surfaces, owner)
        obj.asset_mark()
        obj.asset_data.description = "Adansonia digitata · capsule, origin at the branch attachment or upper cut point"
        outputs["Capsule_" + form] = obj
    # Standalone dropped specimens rest on their side, with a stable ground-level origin.
    for key in ("Mature", "Section"):
        src = outputs["Capsule_" + key]
        dst = src.copy()
        dst.data = src.data.copy()
        dst.name = "Accessory_Fallen_" + key
        for vertex in dst.data.vertices:
            p = vertex.co.copy()
            vertex.co = (p.z, -p.x, -p.y)
        lowest = min(v.co.z for v in dst.data.vertices)
        midpoint = (max(v.co.x for v in dst.data.vertices) + min(v.co.x for v in dst.data.vertices)) / 2
        for vertex in dst.data.vertices:
            vertex.co.z -= lowest
            vertex.co.x -= midpoint
        owner.objects.link(dst)
        outputs["Fallen_" + key] = dst
    return outputs
