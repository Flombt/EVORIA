"""Sweet chestnut flowers, four-valved cupules, nuts and colonized bark."""

import math
import random

import bpy
from mathutils import Quaternion, Vector

from chestnut_canopy import Leaf, leaf_geometry
from chestnut_growth import ChestnutMesh, terrain_height
from oak_geometry import MeshData, UP, frame
from oak_habitats import moss_sprig, thallus, wood_surface


UV_TRI = ((0.0, 0.0), (1.0, 0.0), (0.5, 1.0))
UV_QUAD = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0))


def fibre(data, a, b, c, width, material, tips=None, sides=3):
    right, over = frame((c - a).normalized())
    base = len(data.vertices)
    for center, radius in ((a, width), (b, width * 0.57)):
        for k in range(sides):
            theta = math.tau * k / sides
            data.vertices.append(center + radius * (math.cos(theta) * right + math.sin(theta) * over))
    tip = len(data.vertices)
    data.vertices.append(c)
    for k in range(sides):
        j = (k + 1) % sides
        data.face((base+k, base+j, base+sides+j, base+sides+k), UV_QUAD, material)
        data.face((base+sides+k, base+sides+j, tip), UV_TRI, tips if tips is not None else material)


def nut(data, origin, rotation, palette, width=0.014, height=0.032, phase=0.0):
    start = len(data.vertices)
    count = 24
    sections = ((0.00, 0.31), (0.027, 0.68), (0.19, 0.95), (0.44, 1.00), (0.65, 0.84),
                (0.81, 0.58), (0.91, 0.35), (0.97, 0.14), (1.04, 0.065))
    for v, radius in sections:
        for i in range(count):
            angle = math.tau * i / count
            bulge = 1 + 0.10 * math.cos(3 * angle + phase) + 0.035 * math.sin(10 * angle - v * 2)
            offset = Vector((width * radius * bulge * math.cos(angle), width * radius * 0.77 * math.sin(angle), height * v))
            data.vertices.append(origin + rotation @ offset)
    for row in range(len(sections)-1):
        for i in range(count):
            j, a = (i+1) % count, start + row * count
            data.face((a+i, a+j, a+count+j, a+count+i), UV_QUAD, palette[1 if row == 0 else 0])
    for end in (False, True):
        n = len(data.vertices)
        data.vertices.append(origin + rotation @ Vector((0, 0, height * (1.06 if end else 0))))
        base = start + ((len(sections)-1) * count if end else 0)
        for i in range(count):
            j = (i+1) % count
            edge = (base+i, base+j) if end else (base+j, base+i)
            data.face((n, *edge), UV_TRI, palette[0 if end else 1])


def cupule(data, rng, opened, mature, low=False):
    radius = 0.0295 if mature else 0.0240
    hinge_height = 0.016 if opened else 0.0
    for sector in range(4):
        azimuth = sector * math.pi / 2 + rng.uniform(-0.045, 0.045) * opened
        outward = Vector((math.cos(azimuth), math.sin(azimuth), 0))
        tilt = Quaternion(UP.cross(outward), math.radians(rng.uniform(46, 58) if opened else 0))
        def point(theta, offset, inner=False):
            angle = azimuth + offset + 0.05 * math.sin(theta * 4 + sector)
            radii = radius * (1 + 0.041 * math.sin(angle * 7.2 + theta * 4.6))
            core = UP * radius
            normal = Vector((math.sin(theta) * math.cos(angle), math.sin(theta) * math.sin(angle), -math.cos(theta)))
            position = tilt @ (core + (radii - (0.0019 if inner else 0)) * normal)
            position.z += hinge_height
            return position, tilt @ normal

        start = len(data.vertices)
        rows, cols = (8, 6) if low else (14, 10)
        for inner in (False, True):
            for i in range(rows):
                for j in range(cols):
                    theta = 0.042 + (math.pi - 0.084) * i / (rows-1)
                    offset = (j/(cols-1) - 0.5) * (1.514 if opened else 1.557)
                    data.vertices.append(point(theta, offset, inner)[0])
        island = rows * cols
        for i in range(rows - 1):
            for j in range(cols - 1):
                k = start + i * cols + j
                f = (k, k+1, k+cols+1, k+cols)
                data.face(f, UV_QUAD, 0)
                data.face(tuple(k+island for k in reversed(f)), UV_QUAD, 2)
        rim = [*range(cols), *(i * cols + cols - 1 for i in range(1, rows)),
               *((rows - 1) * cols + j for j in reversed(range(cols-1))),
               *(i * cols for i in reversed(range(1, rows-1)))]
        for i, j in zip(rim, [*rim[1:], rim[0]]):
            a, b = start+i, start+j
            data.face((b, a, a+island, b+island), UV_QUAD, 2)
        for _ in range(22 if low else 65):
            theta = math.acos(rng.uniform(-0.995, 0.985))
            offset = rng.uniform(-0.74, 0.74)
            base, normal = point(theta, offset)
            a, b = frame(normal)
            for _ in range(rng.randint(2, 4) if low else rng.randint(4, 7)):
                bend = a * rng.uniform(-0.75, 0.75) + b * rng.uniform(-0.68, 0.68)
                length = rng.uniform(0.007, 0.019) * (0.74 + 0.26 * math.sin(theta))
                start = base + bend * rng.uniform(0.0011, 0.0034) - normal * 0.0012
                fibre(data, start, start + (normal + bend * 0.40) * length * 0.53,
                      start + (normal + bend) * length, rng.uniform(0.00025, 0.00066), 0, 1)
    if opened:
        nut(data, UP * (hinge_height - 0.0025), Quaternion(), (2, 2), width=0.012, height=0.007)
        for i, (x, y) in enumerate(((-0.009, -0.004), (0.006, -0.007), (0.002, 0.012))):
            rotation = Quaternion(Vector((-y, x, 0)).normalized(), rng.uniform(0.09, 0.41))
            nut(data, Vector((x, y, hinge_height + 0.002)), rotation, (3, 4), width=rng.uniform(0.010, 0.013), phase=i)


def catkin(data, rng, mixed=False, low=False):
    length = 0.134 if mixed else 0.171
    curve = lambda t: Vector((0.021 * math.sin(t * 2.34), 0.055 * t**1.6, length * t - 0.034 * t**3))
    for i in range(9):
        a, b = curve(i/9), curve((i+1)/9)
        fibre(data, a, a.lerp(b, 0.63), b + (b-a)*0.17, 0.0019 * (1 - i*0.084), 0, sides=5)
    for i in range(18 if low else 32):
        t = (i + 1) / (19 if low else 33)
        center = curve(t)
        if mixed and t < 0.24:
            for ring in range(3):
                angle = ring * math.tau/3 + i * 0.81
                side = Vector((math.cos(angle), math.sin(angle), 0))
                p = center + side * 0.002
                tip = p + side * 0.006 + UP * 0.003
                fibre(data, p, p.lerp(tip, 0.68), tip, 0.0021, 0, 2, sides=5)
                for sign in (-1, 1):
                    end = tip + UP * 0.0039 + sign * side * 0.0013
                    fibre(data, p.lerp(tip, 0.9), tip, end, 0.00031, 2, 1)
            continue
        for k in range(4 if low else 8):
            angle = k * math.tau / (4 if low else 8) + i * 2.32 + rng.uniform(-0.22, 0.22)
            direction = Vector((math.cos(angle), math.sin(angle), rng.uniform(-0.36, 0.45)))
            size = rng.uniform(0.004, 0.009) * (0.40 + 0.60 * math.sin(math.pi * t)**0.46)
            start = center + direction * 0.0012
            middle = center + direction * size * 0.52
            fibre(data, start, middle, center + direction * size, size * 0.27, 0, 1, sides=4)
            if not low:
                for _ in range(3):
                    wand = direction + Vector(tuple(rng.uniform(-0.49, 0.49) for _ in range(3)))
                    fibre(data, middle, middle + wand * size * 0.42, middle + wand * size * 0.69, 0.00033, 1)


def modules(owner, materials, profile, lite=False):
    result = {}
    rng = random.Random(profile["seed"] + (572 if lite else 427))
    for name in ("Catkin", "MixedCatkin", "BurrGreen", "BurrRipe", "BurrOpen", "Nut", "LeafLitter"):
        data = MeshData()
        if "Catkin" in name:
            catkin(data, rng, mixed=name == "MixedCatkin", low=lite)
            slots = ("CatkinCream", "CatkinTip", "Stigma")
        elif name.startswith("Burr"):
            mature = name != "BurrGreen"
            cupule(data, rng, opened=name == "BurrOpen", mature=mature, low=lite)
            slots = ("BurrOchre" if mature else "BurrGreen", "BurrSpine", "BurrInner", "NutShell", "NutHilum")
        elif name == "Nut":
            nut(data, Vector((0, 0, 0)), Quaternion(), (0, 1))
            slots = ("NutShell", "NutHilum")
        else:
            data = ChestnutMesh()
            size = profile["canopy"]["leaf_lengths"][1]
            leaf_geometry(data, Leaf(Vector((0, 0, 0)), Quaternion(), size, 1, -1, 0, 0), profile["canopy"]["leaf_width_ratios"], 0)
            slots = ("LeafLitter",)
        obj = data.object(("Lite_" if lite else "") + "Chestnut" + name, [materials[x] for x in slots], owner)
        if not lite:
            obj.asset_mark()
            obj["origin"] = "petiole base" if name == "LeafLitter" else "attachment base"
            obj["phenology"] = "flowering" if "Catkin" in name else "late summer" if name == "BurrGreen" else "fruit drop"
        result[name] = obj
    return result


def colonies(solid, materials, owner, station, seed):
    rng = random.Random(seed + 1288)
    surface = wood_surface(solid)
    patches = ((-1.10,-1.25,0.46,0.31),(-1.64,-1.83,0.43,0.24),(-1.62,-1.59,0.26,0.23),
               (0.75,-0.43,0.32,0.31),(1.25,-0.34,0.36,0.29),(1.65,-0.51,0.51,0.22),
               (-0.50,0.65,0.38,0.52),(-0.13,0.86,0.45,0.39),(0.56,1.26,0.30,0.42))
    moss = MeshData()
    for x, y, sx, sy in patches:
        for _ in range(257):
            angle, r = rng.random() * math.tau, rng.random()**0.65
            px = x + sx * math.cos(angle) * r
            py = y + sy * math.sin(angle) * r
            if math.sin(px * 28 + 0.5 * math.cos(py * 61)) * math.cos(py * 21 - px * 3) < -0.36:
                continue
            hit, normal, _, _ = surface.ray_cast(Vector((px,py,2.1)), -UP, 3.2)
            if hit is None or hit.z < terrain_height(px, py, station) + 0.017 or normal.z < 0.22 or hit.z > 0.67:
                continue
            radius = rng.uniform(0.006, 0.020)
            center = hit + normal * 0.003
            thallus(moss, center, normal, radius, radius * 0.47, rng, 0)
            if rng.random() < 0.73:
                start = len(moss.materials)
                moss_sprig(moss, center, normal, rng.uniform(0.009, 0.028), rng)
                for i in range(start, len(moss.materials)):
                    moss.materials[i] = int(rng.random() < 0.56)
    lichens = MeshData()
    for azimuth, height, measure in ((-2.18,0.60,0.17),(-2.32,0.82,0.105),(-1.23,1.39,0.15),
                                     (0.44,0.84,0.17),(0.49,1.62,0.19),(1.58,2.18,0.12),(2.27,1.39,0.20)):
        for _ in range(49):
            theta, length = rng.random()*math.tau, rng.random()**0.58 * measure
            rho = azimuth + length * math.cos(theta)
            outward = Vector((math.cos(rho), math.sin(rho), 0))
            ray = outward * 3 + UP * (height + length * math.sin(theta))
            hit, norm, _, _ = surface.ray_cast(ray, -outward, 3.2)
            if hit is not None and norm.dot(outward) > 0.38:
                thallus(lichens, hit + norm * 0.0016, norm, rng.uniform(0.004, 0.016), rng.uniform(0.001, 0.003), rng, 1)
    return (moss.object("Chestnut_Bryophytes", [materials["MossShadow"], materials["MossTip"]], owner),
            lichens.object("Chestnut_Lichen", [materials["Lichen"]], owner))
