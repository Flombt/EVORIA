"""Olive drupe, inflorescence, dry litter and small bark habitats."""

import math
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from oak_geometry import UP, frame
from oak_habitats import moss_sprig, thallus
from olive_canopy import blade, shoot_nodes, stem
from olive_growth import OliveMesh


def drupe(data, origin, direction, length, girth, family, phase, material, pit=False, anther=False):
    direction = direction.normalized()
    side, cross = frame(direction)
    sides, rings = (5, 4) if anther else (12, 8) if pit else (20, 14)
    offset = len(data.vertices)
    for ring in range(1, rings):
        t = ring / rings
        shape = math.sin(t * math.pi) ** (0.92 if pit else 0.67)
        for index in range(sides):
            angle = math.tau * index / sides
            rib = 1 + (0.095 if pit else 0.026) * math.sin(angle * 5 + 1.3 * t)
            radial = shape * girth * rib * (1.12 - 0.24 * t)
            position = origin + direction * (length * t) + radial * (side * math.cos(angle) + cross * math.sin(angle))
            position += side * (0.07 * length * math.sin(math.pi * t))
            data.point(position, family, 5, phase)
    caps = (len(data.vertices), len(data.vertices) + 1)
    data.point(origin + 0.0003 * direction, family, 5, phase)
    data.point(origin + length * direction, family, 5, phase)
    for index in range(sides):
        next_index = (index + 1) % sides
        for ring in range(rings):
            r = offset + (ring - 1) * sides
            if ring == 0:
                indices = (caps[0], offset + next_index, offset + index)
                coordinates = ((0.5, 0.0), ((index + 1) / sides, 1 / rings), (index / sides, 1 / rings))
            elif ring == rings - 1:
                indices = (r + index, r + next_index, caps[1])
                coordinates = ((index / sides, ring / rings), ((index + 1) / sides, ring / rings), (0.5, 1.0))
            else:
                indices = (r + index, r + next_index, r + sides + next_index, r + sides + index)
                coordinates = ((index / sides, ring / rings), ((index + 1) / sides, ring / rings),
                               ((index + 1) / sides, (ring + 1) / rings), (index / sides, (ring + 1) / rings))
            data.face(indices, coordinates, material)


def panicle(data, origin, direction, family, phase, rng):
    direction = direction.normalized()
    side, cross = frame(direction)
    end = origin + direction * rng.uniform(0.027, 0.048)
    stem(data, origin, end, 0.00078, family, phase, 0)
    for index in range(rng.randint(13, 19)):
        t = (index + 0.55) / 19
        angle = index * 2.399 + rng.uniform(-0.27, 0.30)
        ray = side * math.cos(angle) + cross * math.sin(angle)
        base = origin.lerp(end, t)
        axis = (ray + direction * rng.uniform(0.1, 0.9)).normalized()
        flower = base + axis * rng.uniform(0.006, 0.013) * (1.0 - t * 0.58)
        stem(data, base, flower, 0.00050, family, phase, 0, sides=4)
        u, v = frame(axis)
        for petal in range(4):
            azimuth = petal * math.tau / 4 + angle
            radial = u * math.cos(azimuth) + v * math.sin(azimuth)
            across = axis.cross(radial)
            a = len(data.vertices)
            pts = (flower, flower + radial * 0.0019 + across * 0.00113 + axis * 0.00046,
                   flower + radial * 0.0030 + axis * 0.00097,
                   flower + radial * 0.0019 - across * 0.00113 + axis * 0.00046)
            for point in pts:
                data.point(point, family, 5, phase, 0.25)
            data.face((a + 3, a + 2, a + 1, a), ((0.1, 0.5), (0.5, 0.93), (0.9, 0.5), (0.5, 0.1)), 1)
        for sign in (-1, 1):
            drupe(data, flower + u * (sign * 0.0008), axis, 0.0020, 0.00036, family, phase, 2, anther=True)


def reproductive_modules(shoots, owner, materials, seed):
    rng = random.Random(seed + 977)
    fruit, blossoms = OliveMesh(), OliveMesh()
    study_fruit, study_bloom = (), ()
    choices = [shoot for shoot in shoots if shoot.axis.points[-1].z < 5.8]
    for index, shoot in enumerate(rng.sample(choices, 75)):
        pairs, _ = shoot_nodes(shoot, seed)
        point, tangent, lateral, _, _ = rng.choice(pairs[1:4])
        family, phase = shoot.family, shoot.axis.phase
        if index % 3 == 0:
            panicle(blossoms, point, (lateral + tangent * 0.2 + UP * 0.32).normalized(), family, phase, rng)
            if not study_bloom or point.z < study_bloom[0].z:
                study_bloom = (point, lateral)
        cluster_count = rng.choices((1, 2, 3), (13, 8, 1))[0]
        branch_right = tangent.cross(UP).normalized()
        for fruit_index in range(cluster_count):
            offset = fruit_index - (cluster_count - 1) * 0.5
            start = point + tangent * (offset * 0.0075)
            lift = lateral * rng.uniform(-0.28, 0.32) + branch_right * (offset * 1.73) - UP * rng.uniform(0.53, 0.83)
            base = start + lift.normalized() * rng.uniform(0.019, 0.028)
            stem(fruit, start, base, 0.00083, family, phase, 0)
            length = rng.uniform(0.015, 0.026)
            skin = rng.choices((1, 2, 3), (65, 26, 9))[0]
            direction = -UP + branch_right * offset * 0.19 + lateral * rng.uniform(-0.13, 0.23)
            drupe(fruit, base, direction, length, length * rng.uniform(0.31, 0.40), family, phase, skin)
            if not study_fruit or base.z < study_fruit[0].z:
                study_fruit = (base, lateral)
    common = [materials["OliveYoungWood"]]
    fruit_obj = fruit.object("Olive_Fruiting", common + [materials[x] for x in ("OliveGreenFruit", "OliveVeraison", "OliveRipeFruit")], owner)
    flower_obj = blossoms.object("Olive_Flowering", common + [materials["OlivePetal"], materials["OlivePollen"]], owner)
    flower_obj.hide_render = flower_obj.hide_viewport = True
    return (fruit_obj, flower_obj), study_fruit, study_bloom


def litter_assets(owner, materials, seed):
    rng = random.Random(seed + 31)
    fruit = OliveMesh()
    drupe(fruit, Vector((-0.010, 0, 0.0088)), Vector((1, 0.2, 0.03)), 0.024, 0.0088, -1, 0, 0)
    fruit.object("Accessory_FallenOlive", [materials["OliveVeraison"]], owner)
    pit = OliveMesh()
    drupe(pit, Vector((-0.009, 0, 0.0038)), Vector((1, -0.16, -0.04)), 0.019, 0.0035, -1, 0, 0, pit=True)
    pit.object("Accessory_OlivePit", [materials["OlivePit"]], owner)
    litter = OliveMesh()
    for index in range(9):
        origin = Vector((rng.uniform(-0.14, 0.14), rng.uniform(-0.12, 0.12), rng.uniform(0.006, 0.011)))
        angle = rng.uniform(0, math.tau)
        tang = Vector((math.cos(angle), math.sin(angle), rng.uniform(-0.08, 0.07))).normalized()
        blade(litter, origin, tang, UP.cross(tang), rng.uniform(0.046, 0.073), index % 5, -1, 0, litter=True)
    litter.object("Accessory_OliveLitter", [materials["OliveLeaf"]], owner)


def local_habitats(solid, owner, materials, seed):
    rng = random.Random(seed + 181)
    solid.data.calc_loop_triangles()
    bvh = BVHTree.FromPolygons([v.co for v in solid.data.vertices], [tuple(t.vertices) for t in solid.data.loop_triangles],
                               all_triangles=True)
    lichens, moss = OliveMesh(), OliveMesh()
    for patch in range(107):
        angle = rng.uniform(0, math.tau)
        height = rng.uniform(0.13, 1.62) if patch < 86 else rng.uniform(1.55, 2.56)
        direction = Vector((math.cos(angle), math.sin(angle), 0))
        edge = direction * 3.1 + UP * height
        center, normal, _, _ = bvh.ray_cast(edge, -direction, 3.2)
        if center is None:
            continue
        side, up = frame(normal)
        width = rng.uniform(0.021, 0.091)
        ochre = patch % 9 == 0
        for _ in range(rng.randint(12, 30)):
            jitter = width * rng.random() ** 0.75
            roll = rng.uniform(0, math.tau)
            probe = center + normal * 0.12 + jitter * (side * math.cos(roll) + up * math.sin(roll))
            hit, hit_normal, _, _ = bvh.ray_cast(probe, -normal, 0.22)
            if hit is None or hit_normal.dot(normal) < 0.53:
                continue
            before = len(lichens.faces)
            thallus(lichens, hit, hit_normal, rng.uniform(0.0015, 0.010), rng.uniform(0.0006, 0.0017), rng, 1)
            lichens.materials[before:] = [int(ochre)] * (len(lichens.faces) - before)
        if 0.18 < center.z < 0.42 and center.y > 0.10 and center.x < 0.05 and patch % 3 == 1:
            for _ in range(65):
                probe = center + normal * 0.1 + width * (side * rng.uniform(-0.45, 0.45) + up * rng.uniform(-0.30, 0.30))
                hit, hit_normal, _, _ = bvh.ray_cast(probe, -normal, 0.18)
                if hit is not None:
                    moss_sprig(moss, hit, hit_normal, rng.uniform(0.007, 0.020), rng)
    for data in (lichens, moss):
        data.families.extend([-1] * len(data.vertices))
        data.colors.extend([(0, 0, 0, 0)] * len(data.vertices))
    result = [lichens.object("Olive_Lichen", [materials["OliveLichenGrey"], materials["OliveLichenOchre"]], owner)]
    if moss.faces:
        result.append(moss.object("Olive_MoistPocketMoss", [materials["OliveMoss"]], owner))
    return result, bvh
