"""Ovoid cone scales, winged seeds and small habitats supported by the sequoia mesh."""

import math
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from beech_growth import BeechMesh
from oak_geometry import Axis, GOLDEN_ANGLE, UP, frame
from sequoia_foliage import add_vertex, organ_uv
from sequoia_geometry import environment_uv, ground_height, sweep, wind


CONE_STATES = ("ConeGreen", "ConeMature", "ConeOpen")
ACCESSORY_NAMES = (*CONE_STATES, "WingedSeed", "BrokenBough")


def cone(data, origin, direction, length, state, rng, family=-1, color=(0, 0, 0, 0), stalk=True):
    tangent = direction.normalized()
    right, up = frame(tangent)
    count = rng.randint(37, 43)
    width = length * rng.uniform(0.239, 0.278)
    stem = length * (0.36 if stalk else 0.04)
    stripe = 1 if state == "ConeGreen" else 0

    def add(p):
        return add_vertex(data, p, family, color)

    center_points = [(0.0, 0.001), (stem + length * 0.08, width * 0.38),
                     (stem + length * 0.33, width * 0.72), (stem + length * 0.60, width * 0.77),
                     (stem + length * 0.85, width * 0.50), (stem + length * 0.99, width * 0.12)]
    core = Axis.make("ConeRachis", 5, [(*(origin + tangent * z), r) for z, r in center_points], phase=rng.random())
    start_index = len(data.faces)
    start_uv = len(data.uvs)
    sweep(data, core, family, (0.10, 0.12), 12, length / 10, detail=0)
    data.uvs[start_uv:] = [organ_uv(u, v % 1.0, 1 if stripe == 1 else 3) for u, v in data.uvs[start_uv:]]
    data.materials[start_index:] = [0] * (len(data.faces) - start_index)
    for index in range(count):
        f = (index + 0.75) / (count + 0.3)
        angle = index * GOLDEN_ANGLE + rng.uniform(-0.12, 0.12)
        radial = right * math.cos(angle) + up * math.sin(angle)
        across = radial.cross(tangent).normalized()
        body = width * math.sin(math.pi * (f * 0.94 + 0.020)) ** 0.59 * (1.08 - f * 0.16)
        center = origin + tangent * (stem + f * length) + radial * body
        narrow = (0.58 + 0.42 * math.sin(math.pi * f) ** 0.60)
        scale_x = length * (0.160 if state == "ConeOpen" else 0.198) * narrow
        scale_y = length * (0.114 if state == "ConeOpen" else 0.138) * narrow
        scale_depth = length * (0.061 if state == "ConeOpen" else 0.027)
        lean = -0.32 if state == "ConeOpen" else 0.05
        lift = tangent * lean
        rim = ((-1, 0), (-0.57, -0.57), (0, -0.86), (0.60, -0.57),
               (1, 0), (0.60, 0.59), (0.0, 0.85), (-0.59, 0.55))
        start = len(data.vertices)
        for x, y in rim:
            pin = rng.uniform(0.90, 1.10)
            add(center + across * (x * scale_x * pin) + tangent * (y * scale_y * pin) +
                radial * (scale_depth * (0.06 + y * lean)))
        hub = add(center - radial * scale_depth * 0.76)
        low = add(center - across * (0.071 * scale_x) + radial * (scale_depth * 0.22))
        upper = add(center + tangent * (0.29 * scale_y) + (radial + lift) * (scale_depth * 1.12))
        lower = add(center - tangent * (0.26 * scale_y) + radial * (scale_depth * 0.83))
        for i, (x, y) in enumerate(rim):
            j = (i + 1) % len(rim)
            u = organ_uv(0.5 + x * 0.44, 0.5 + y * 0.50, stripe)
            v = organ_uv(0.5 + rim[j][0] * 0.44, 0.5 + rim[j][1] * 0.50, stripe)
            center_uv = organ_uv(0.5, 0.52, stripe)
            crest = lower if i in (0, 1, 2, 3) else upper
            data.face((start + j, start + i, crest), (v, u, center_uv))
            dark_u = organ_uv(0.5 + x * 0.44, 0.5 + y * 0.50, 3 if stripe == 0 else 1)
            dark_v = organ_uv(0.5 + rim[j][0] * 0.44, 0.5 + rim[j][1] * 0.50, 3 if stripe == 0 else 1)
            data.face((start + i, start + j, hub), (dark_u, dark_v, organ_uv(0.5, 0.5, 3 if stripe == 0 else 1)))
        for a, b, c in ((start, lower, low), (lower, start + 4, low), (start + 4, upper, low), (upper, start, low)):
            data.face((b, a, c), (organ_uv(0.62, 0.48, stripe), organ_uv(0.46, 0.2, stripe), organ_uv(0.49, 0.63, stripe)))


def seed_mesh(data, p, tangent, length):
    direction = tangent.normalized()
    side = UP.cross(direction).normalized()
    widths = (0.00032, 0.0011, 0.00172, 0.00115, 0.00035)
    start = len(data.vertices)
    for row, width in enumerate(widths):
        f = row / (len(widths) - 1)
        z = math.sin(f * math.pi) * 0.00024
        for j in range(5):
            u = j / 4
            width_multiplier = 0.85 if u > 0.5 else 1.33
            point = p + direction * (f * length) + side * ((u - 0.5) * width * width_multiplier * 2)
            data.vertices.append(point + UP * (z * (1 if j in (1, 2, 3) else -0.3)))
    for i in range(len(widths) - 1):
        for j in range(4):
            a = start + 5 * i + j
            data.face((a, a + 1, a + 6, a + 5),
                      [organ_uv(u, v, 2 if j in (0,3) else 3) for u, v in ((j/4,i/4),((j+1)/4,i/4),((j+1)/4,(i+1)/4),(j/4,(i+1)/4))])


def snapped_bough(p, name, heading):
    heading = Vector((heading[0], heading[1], 0)).normalized()
    right = UP.cross(heading)
    data = BeechMesh()
    stem = Axis.make(name, 1, [(*(p + heading * 3.1 + UP * 0.09), 0.05),
                              (*(p + heading * 2.05 + UP * 0.14 + right * -0.10), 0.14),
                              (*(p + heading * 1.13 + UP * 0.25 + right * 0.13), 0.19),
                              (*(p + UP * 0.21), 0.24)], phase=0.61, dead=True)
    sweep(data, stem, -1, (1.1,2.4), 56, 0.052, cap_material=1)
    for i, f in enumerate((0.27, 0.49, 0.64, 0.77)):
        b, _, r = stem.at(f)
        outward = right * ((-1) ** i) * (0.23 + i * 0.13) + heading * (0.25 + 0.15 * i)
        tip = b + outward + UP * (0.19 + i * 0.07)
        arm = Axis.make(f"{name}_{i}", 3, [(*b, r * 0.54),
                        (*(b.lerp(tip, 0.60) - UP * 0.04), r * 0.29), (*tip, r * 0.12)],
                        phase=f, dead=True)
        sweep(data, arm, -1, (1.1,2.4), 18, 0.075, cap_material=1)
    return data


def portable_assets(owner, materials, seed):
    rng = random.Random(seed + 79)
    result = {}
    for name, size in zip(CONE_STATES, (0.054, 0.062, 0.071)):
        data = BeechMesh()
        cone(data, Vector((0, 0, 0)), UP, size, name, rng, stalk=name == "ConeGreen")
        result[name] = data.object("Sequoia_" + name, [materials["Cone"]], owner)
    seed = BeechMesh()
    seed_mesh(seed, Vector((0, 0, 0)), Vector((0, 1,0)), 0.0056)
    result["WingedSeed"] = seed.object("Sequoia_WingedSeed", [materials["Cone"]], owner)
    result["BrokenBough"] = snapped_bough(Vector((0,0,0)), "LyingBough", (1, 0.12)).object(
        "Sequoia_BrokenBough", [materials["Bark"], materials["Wood"]], owner)
    return result


def arbor_cones(layers, families, owner, material, seed):
    data = BeechMesh()
    rng = random.Random(seed + 351)
    members = [axis for axis in layers[4] if not axis.dead and 33.7 < axis.points[0].z < 58.9]
    eligible = rng.sample(members, k=min(40, len(members)))
    for index, axis in enumerate(eligible):
        family = families[axis.name.split(".", 1)[0]]
        for nearby in range(rng.randint(1, 4)):
            location, fore, _ = axis.at(0.60 + nearby * 0.09)
            below = (-UP + fore * rng.uniform(0.25, 0.44)).normalized()
            state = "ConeGreen" if index % 7 == 0 else "ConeMature"
            cone(data, location, below, rng.uniform(0.043, 0.076), state, rng, family,
                 wind(location, axis, 0.30))
    obj = data.object("Sequoia_CanopyCones_Master", [material], owner)
    environment_uv(obj.data)
    return obj


def wood_endcaps(boughs, owner, materials, seed):
    """Separate fracture splinters add irregular exposed wood at the visible ends of old snags."""
    rng = random.Random(seed + 54)
    for index, axis in enumerate(boughs, 1):
        if not axis.dead:
            continue
        p, d, r = axis.at(1)
        cap = Axis.make(axis.name + "_Fracture", 3, [(*(p - d * 0.28), r * 1.1),
                        (*(p + d * 0.015), r), (*(p + d * 0.08), r * 0.92)], phase=axis.phase, dead=True)
        data = BeechMesh()
        sweep(data, cap, index, (1.1,2.4), 37, 0.038, detail=0.35, cap_material=1)
        lateral, other = frame(d)
        for _ in range(11):
            angle = rng.random() * math.tau
            offset = (lateral * math.cos(angle) + other * math.sin(angle)) * (r * rng.uniform(0.45, 0.96))
            start = p + offset - d * rng.uniform(0.09, 0.16)
            peak = start + d * rng.uniform(0.09, 0.24) + offset * rng.uniform(0.04, 0.14)
            blade = Axis.make("LooseWoodFibre", 4, [(*start, rng.uniform(0.008, 0.016)),
                              (*(start.lerp(peak, 0.51)), 0.005), (*peak, 0.0008)], phase=axis.phase)
            before = len(data.faces)
            sweep(data, blade, index, (1.1,2.4), 4, 0.065, detail=0)
            data.materials[before:] = [1] * (len(data.faces) - before)
        obj = data.object("Sequoia_LOD0_Fracture_" + axis.name, [materials["Bark"], materials["Wood"]], owner)
        environment_uv(obj.data)
        yield obj


def floor_habitats(wood, owner, materials, seed):
    rng = random.Random(seed + 812)
    bvh = BVHTree.FromObject(wood, bpy.context.evaluated_depsgraph_get())
    flora = [BeechMesh(), BeechMesh()]
    centers = ((-3.44, -2.20, 0.46), (-3.05, 1.22, 0.59), (1.11, 3.16, 0.38), (-2.63,-1.42,0.8))
    for zone, (cx, cy, reach) in enumerate(centers):
        for instance in range(245):
            x, y = rng.gauss(cx, reach * 0.40), rng.gauss(cy, reach * 0.32)
            position, normal, _, _ = bvh.ray_cast(Vector((x, y, 1.65)), -UP, 1.67)
            if position is None or position.z < 0.055 or normal.z < 0.23 or position.z > 1.58:
                continue
            is_lichen = instance % 7 == 0 or zone == 3
            data = flora[int(is_lichen)]
            side, up = frame(normal)
            if is_lichen:
                radius = rng.uniform(0.003, 0.023)
                first = len(data.vertices)
                center = position + normal * radius * 0.32
                data.vertices.append(center)
                for j in range(9):
                    theta = j / 9 * math.tau
                    edge = radius * rng.uniform(0.52,1.24)
                    data.vertices.append(position + (side * math.cos(theta) + up * math.sin(theta)) * edge + normal * radius * 0.065)
                for j in range(9):
                    data.face((first, first+1+j, first+1+(j+1)%9), ((0.5,0.5),(1,0),(0,1)))
            else:
                for tip in range(rng.randint(3, 8)):
                    heading = side * rng.uniform(-1,1) + up * rng.uniform(-1,1)
                    base = position + heading * rng.uniform(0.003,0.013)
                    height = rng.uniform(0.006,0.026)
                    mid = base + normal * height * 0.58 + heading * height * 0.19
                    peak = mid + normal * height * 0.36 + heading * height * 0.67
                    across = normal.cross(heading).normalized() * (height * 0.14)
                    a = len(data.vertices)
                    data.vertices.extend((base - across, base + across, mid - across * 0.46, mid + across * 0.46, peak))
                    data.face((a,a+1,a+3,a+2), ((0,0),(1,0),(1,0.58),(0,0.58)))
                    data.face((a+2,a+3,a+4), ((0,0.58),(1,0.58),(0.5,1)))
    for label, data in zip(("Moss","Lichen"), flora):
        if data.faces:
            data.object("Sequoia_Habitat_" + label, [materials[label]], owner)
    debris = snapped_bough(Vector((1.1,-6.3,0.062)), "ExposedDebris", (0.79, -0.23)).object(
        "Sequoia_Habitat_Deadwood", [materials["Bark"],materials["Wood"]], owner)
    debris["placement"] = "Optional deadfall; adjust separately when terrain tilts"
    litter = BeechMesh()
    for _ in range(18):
        x, y = rng.uniform(-4.8, 5.0), rng.uniform(-6.2, 4.3)
        if math.hypot(x, y) < 3.70:
            continue
        p = Vector((x, y, ground_height(x,y,"Flat") + 0.023))
        growth = Vector((rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(-0.12,0.0)))
        cone(litter, p, growth, rng.uniform(0.042,0.071), "ConeOpen", rng, stalk=False)
    if litter.vertices:
        litter.object("Sequoia_Habitat_FallenCones", [materials["Cone"]], owner)
