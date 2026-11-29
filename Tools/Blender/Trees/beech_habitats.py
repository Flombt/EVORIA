"""Detachable beech microhabitats and seasonal botanical structures."""

import math
import random

import bpy
from mathutils import Vector

from beech_canopy import blade, twig
from beech_growth import BeechMesh, sweep
from oak_geometry import Axis, MeshData, UP, frame, ground_height, hollow_cutter
from oak_habitats import bracket, moss_sprig, thallus, wood_surface
from produce_oak import locator


def natural_details(closed, material, habitat, seed):
    rng = random.Random(seed + 895)
    surface = wood_surface(closed)
    patches = ((-1.19, -0.54, 0.36, 0.23), (-1.96, -1.12, 0.53, 0.31), (-2.39, -1.08, 0.35, 0.19),
               (1.18, -1.37, 0.38, 0.23), (1.91, -1.93, 0.44, 0.31), (2.42, -2.30, 0.42, 0.26),
               (0.22, 1.22, 0.40, 0.53), (-0.89, 0.91, 0.32, 0.29), (-0.62, -1.23, 0.30, 0.43))
    moss = MeshData()
    for x, y, across, along in patches:
        for i in range(rng.randint(210, 470)):
            angle = rng.random() * math.tau
            distance = rng.random() ** 0.64 * (0.85 + 0.17 * math.cos(angle * 4.7))
            px, py = x + across * math.cos(angle) * distance, y + along * math.sin(angle) * distance
            if math.sin(px * 43 + py * 18) * math.cos(py * 17 - px * 31) < -0.49:
                continue
            hit, normal, _, _ = surface.ray_cast(Vector((px, py, 1.9)), -UP, 2.5)
            if hit is None or hit.z < ground_height(px, py) + 0.013 or normal.z < 0.12:
                continue
            p = hit + normal * 0.003
            radius = rng.uniform(0.006, 0.024)
            thallus(moss, p, normal, radius, radius * rng.uniform(0.19, 0.31), rng, 0)
            if i % 7 != 0:
                moss_sprig(moss, p, normal, rng.uniform(0.008, 0.026), rng)
    moss.object("Beech_Habitat_Moss", [material["Moss"]], habitat).asset_mark()
    for label, clusters in {
        "Lichen": ((-0.93, 0.67, 0.12), (-1.89, 2.11, 0.23), (-2.54, 1.12, 0.24), (-0.36, 1.92, 0.15),
                   (0.62, 0.49, 0.15), (0.64, 2.36, 0.21), (1.37, 1.36, 0.29), (2.18, 1.53, 0.30), (2.81, 3.18, 0.23)),
        "Algae": ((-1.6, 0.42, 0.22), (-0.87, 0.88, 0.136), (-2.11, 0.55, 0.15), (1.84, 0.91, 0.13), (2.9, 0.83, 0.17)),
    }.items():
        data = MeshData()
        for azimuth, z, width in clusters:
            for i in range(rng.randint(30, 75)):
                a, r = rng.random() * math.tau, rng.random() ** 0.6 * width
                theta = azimuth + math.cos(a) * r
                outward = Vector((math.cos(theta), math.sin(theta), 0))
                ray = 4 * outward + UP * (z + math.sin(a) * r * (1.55 if label == "Algae" else 1))
                hit, normal, _, _ = surface.ray_cast(ray, -outward, 5)
                if hit is None or normal.dot(outward) < 0.39:
                    continue
                crust = label == "Algae"
                radius = rng.uniform(0.0035, 0.012) if crust else rng.uniform(0.006, 0.025)
                thallus(data, hit + normal * 0.0025, normal, radius, radius * (0.038 if crust else 0.23), rng, 1)
        data.object("Beech_Habitat_" + label, [material[label]], habitat).asset_mark()

    wood = BeechMesh()
    p = Vector((-1.22, 1.24, 0.105))
    snag = Axis.make("Dead lateral fragment", 2, [(*p, 0.10), (-1.56, 1.57, 0.115, 0.079),
                    (-1.82, 1.75, 0.08, 0.065), (-2.05, 1.89, 0.055, 0.04)])
    sweep(wood, snag, 15, -1)
    fragment = wood.object("Beech_Habitat_Deadwood", [material["Wood"]], habitat)
    fragment.asset_mark()
    fungi = MeshData()
    for offset in (0.31, 0.38, 0.51):
        pos, _, size = snag.at(offset)
        across = Vector((0.62, 0.79, 0)).normalized()
        bracket(fungi, pos + across * size * 0.94 + UP * 0.051, across, rng.uniform(0.028, 0.052),
                rng.uniform(0.031, 0.059), rng)
    fungi.object("Beech_Habitat_Fungus", [material["Fungus"]], habitat).asset_mark()

    litter = BeechMesh()
    for i in range(174):
        turn, distance = rng.random() * math.tau, rng.uniform(1.02, 4.75)
        x, y = math.cos(turn) * distance, math.sin(turn) * distance
        z = ground_height(x, y) + rng.uniform(0.004, 0.024)
        root, _n, _i, _d = surface.ray_cast(Vector((x, y, 0.8)), -UP, 1.6)
        if root and root.z > z:
            continue
        forward = Vector((math.cos(i * 2.39996), math.sin(i * 2.39996), rng.uniform(-0.07, 0.11))).normalized()
        blade(litter, Vector((x, y, z)), forward, UP.cross(forward), rng.uniform(0.045, 0.086), rng.choice((6, 7, 7)), i / 174, -1, False)
    litter.object("Beech_Habitat_Litter", [material["Blade"]], habitat)
    return surface


def anchor_points(owner, surface, scaffold, roots):
    locator("Anchor_Ground", (0, 0, 0), owner)
    locator("Axis_Front", (0, -1, 0), owner, 0.12)
    locator("Axis_Right", (1, 0, 0), owner, 0.12)
    root, normal, _, _ = surface.ray_cast(Vector((1.39, -1.61, 1.2)), -UP, 2)
    locator("Anchor_Root_RillShoulder", root if root is not None else roots[0].at(0.39)[0], owner, 0.09)
    locator("Anchor_Root_Trail", roots[2].at(0.43)[0], owner, 0.11)
    for name, height in (("Anchor_Bark_Macro", 1.58), ("Anchor_Invertebrates", 0.95), ("Anchor_Cavity_Future", 1.04)):
        place, normal, _, _ = surface.ray_cast(Vector((-0.11, -2.4, height)), Vector((0, 1, 0)), 3)
        item = locator(name, place, owner, 0.09)
        item.rotation_euler = normal.to_track_quat("Z", "Y").to_euler()
    for name, axis, t in (("Anchor_Nest_NorthFork", 3, 0.34), ("Anchor_Web_LowCurtain", 1, 0.68),
                          ("Anchor_Shoot_Review", 1, 0.90), ("Anchor_Deadwood", 0, 0.22)):
        p, normal, _ = scaffold[axis].at(t)
        item = locator(name, p, owner, 0.12)
        item.rotation_euler = normal.to_track_quat("Z", "Y").to_euler()


def ring_surface(data, origin, direction, dimensions, samples, profile):
    right, front = frame(direction)
    start = len(data.vertices)
    for length, radius in profile:
        for col in range(samples):
            t = col / samples * math.tau
            radial = (right * (dimensions[0] * math.cos(t)) + front * (dimensions[1] * math.sin(t))) * radius
            data.vertices.append(origin + direction * (dimensions[2] * length) + radial)
    for row in range(len(profile) - 1):
        for col in range(samples):
            j = (col + 1) % samples
            a = start + row * samples
            data.face((a + col, a + j, a + samples + j, a + samples + col),
                      ((col / samples, profile[row][0]), ((col + 1) / samples, profile[row][0]),
                       ((col + 1) / samples, profile[row + 1][0]), (col / samples, profile[row + 1][0])))


def spindle(data, point, direction, length):
    ring_surface(data, point, direction, (0.18 * length, 0.15 * length, length), 14,
                 [(0, 0.14), (0.13, 0.84), (0.43, 1), (0.69, 0.79), (0.96, 0.16), (1, 0.028)])
    side, forward = frame(direction)
    for i in range(13):
        angle = i * 2.39996
        base = i * 0.052
        radial = side * math.cos(angle) + forward * math.sin(angle)
        scale_dir = (direction + 0.18 * radial).normalized()
        ring_surface(data, point + direction * (base * length) + radial * (0.085 * length), scale_dir,
                     (0.11 * length, 0.073 * length, length * (0.26 - 0.07 * base)), 7,
                     [(0, 0.25), (0.29, 0.91), (0.67, 0.83), (1, 0.035)])


def flowers(data, origin, rng, female):
    stalks = (0.61, 0.8) if female else tuple(rng.uniform(0.65, 1.30) for _ in range(19))
    for i, scale in enumerate(stalks):
        t = i * 2.39996
        if female:
            direction = Vector((0.35 * math.cos(t), 0.35 * math.sin(t), 1)).normalized()
            base = origin + direction * 0.005
        else:
            direction = Vector((0.68 * math.cos(t), 0.68 * math.sin(t), -0.59 - i * 0.023)).normalized()
            base = origin - UP * 0.022
        ring_surface(data, base, direction, (0.00086, 0.00086, scale * 0.0107), 5,
                     [(0, 0.81), (0.77, 0.65), (1, 0.62)])
        ring_surface(data, base + direction * scale * 0.011, direction, (0.0035, 0.0031, 0.0064), 7,
                     [(0, 0.19), (0.28, 0.91), (0.56, 1), (0.88, 0.46), (1, 0.047)])
    if not female:
        ring_surface(data, origin, -UP, (0.0015, 0.0015, 0.026), 8, [(0, 0.9), (0.5, 1), (1, 0.66)])


def cupule(data, origin, opened, rng):
    for valve in range(4):
        angle = (0.25 + valve / 4) * math.tau
        outward = Vector((math.cos(angle), math.sin(angle), 0))
        side, axis = UP.cross(outward), (0.78 * outward + 0.36 * UP).normalized() if opened else (0.24 * outward + UP).normalized()
        start = len(data.vertices)
        for row in range(8):
            along = row / 7
            for col in range(7):
                across = col / 3 - 1
                profile = math.sin(0.22 + math.pi * along * 0.91)
                p = origin + axis * (along * 0.025) + side * (0.012 * across * profile)
                p += outward * (0.004 * math.sin(along * math.pi) * (1 - 0.51 * across * across))
                data.vertices.append(p)
        for row in range(7):
            for col in range(6):
                a = start + row * 7 + col
                data.face((a, a + 7, a + 8, a + 1), ((0, 0), (0, 1), (1, 1), (1, 0)))
        for row in range(2, 7):
            for col in range(1, 6):
                if (row + col) % 6 == 0:
                    continue
                base = data.vertices[start + row * 7 + col]
                dim = rng.uniform(0.0023, 0.0055)
                direction = (outward + UP * rng.uniform(0.35, 0.82) + side * rng.uniform(-0.29, 0.29)).normalized()
                ring_surface(data, base, direction, (0.00064, 0.00064, dim), 5, [(0, 1), (0.48, 0.52), (1, 0.048)])


def nut(data, origin, direction):
    ring_surface(data, origin, direction, (0.0061, 0.0056, 0.019), 3,
                 [(0, 0.44), (0.19, 0.91), (0.51, 1), (0.80, 0.50), (1, 0.03)])


def seasonal_library(study, branch, litter, attached, materials, seed):
    rng = random.Random(seed + 175)
    for name, spec, metalabel in (
        ("Bud", lambda data, p: spindle(data, p, Vector((0.17, 0.19, 1)).normalized(), 0.024), "Bud"),
        ("MaleFlower", lambda data, p: flowers(data, p, rng, False), "Flower"),
        ("FemaleFlower", lambda data, p: flowers(data, p, rng, True), "Flower"),
        ("ClosedCupule", lambda data, p: cupule(data, p, False, rng), "Cupule"),
        ("OpenCupule", lambda data, p: cupule(data, p, True, rng), "Cupule"),
        ("Nut", lambda data, p: nut(data, p, Vector((0.15, 0.13, 1)).normalized()), "Bud"),
    ):
        stage = {"Bud": "Winter", "MaleFlower": "Spring", "FemaleFlower": "Spring",
                 "ClosedCupule": "Autumn", "OpenCupule": "Autumn", "Nut": "Autumn"}[name]
        index = ("Bud", "MaleFlower", "FemaleFlower", "ClosedCupule", "OpenCupule", "Nut").index(name)
        library_data = MeshData()
        spec(library_data, Vector((0.072 * (index % 3 - 1), 0.083 * (index // 3) + 0.146, 0.025)))
        library_data.object("BeechBotany_" + name, [materials[metalabel]], study, name != "Nut").asset_mark()
        placed = MeshData()
        if name in ("OpenCupule", "Nut"):
            for i in range(4):
                x = -1.22 - i * 0.063 + rng.uniform(-0.025, 0.025)
                y = -1.59 + i * 0.11 + rng.uniform(-0.026, 0.026)
                spec(placed, Vector((x, y, ground_height(x, y) + 0.019)))
            obj = placed.object(f"Beech_Season_{stage}_Ground_{name}", [materials[metalabel]], litter, name != "Nut")
        else:
            for i in range(14 if name == "Bud" else 7):
                p, _, _ = attached.at(0.43 + 0.48 * i / 14)
                spec(placed, p)
            obj = placed.object(f"Beech_Season_{stage}_Branch_{name}", [materials[metalabel]], branch)
        obj["season"] = stage
    leaves, twigs = BeechMesh(), BeechMesh()
    for i in range(7):
        origin, normal, _ = attached.at((i + 1) / 8)
        side = frame(normal)[0] * (-1 if i % 2 else 1)
        forward = (normal * 0.71 + side * 0.59 - UP * 0.14).normalized()
        twig(origin, forward, frame(forward)[0], 0.34, 7, 0, i / 7, leaves, twigs)
    leaves.object("Beech_Season_Marcescent_Branch_Leaves", [materials["Blade"]], branch)
    twigs.object("Beech_Season_Marcescent_Branch_Twigs", [materials["Bark"]], branch)


def cavity_module(stem, owner, materials):
    data = BeechMesh()
    axis = Axis.make("Future ancient trunk insert", 0, stem.guides[:5])
    sweep(data, axis, 84, 0)
    module = data.object("Beech_Cavity_TrunkInsert", [materials["Bark"], materials["Wood"]], owner)
    tool = hollow_cutter({"center": (0.04, -0.70, 0.83), "radii": (0.36, 0.59, 0.70)}, owner,
                         [materials["Bark"], materials["Wood"]])
    tool.hide_render = True
    tool.hide_set(True)
    mod = module.modifiers.new("Editable solid subtraction for ancient beech", "BOOLEAN")
    mod.operation, mod.solver, mod.object = "DIFFERENCE", "EXACT", tool
    module["nominal_depth_m"] = 0.48
    module.asset_mark()
