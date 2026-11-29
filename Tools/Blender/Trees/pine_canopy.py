"""Scots pine annual growth, waxy needle pairs and distant spray projections."""

import math
import random

import bpy
import numpy as np
from mathutils import Vector

from beech_growth import attach_families
from oak_geometry import Axis, GOLDEN_ANGLE, MeshData, UP, frame, tube


SPRAY_UV_HEIGHT = 0.61


def needle_curve(base, director, bend, length, t):
    return base + director * (length * t) + bend * (length * t * t * 0.22)


def needles(mesh, base, director, bend, length, width, tone, sides, samples, twist):
    right, _ = frame(director)
    rows = []
    for row, t in enumerate(samples):
        point = needle_curve(base, director, bend, length, t)
        tangent = (director + bend * t * 0.44).normalized()
        across = (right - tangent * right.dot(tangent)).normalized()
        normal = tangent.cross(across)
        angle = twist * t
        across, normal = across * math.cos(angle) + normal * math.sin(angle), normal * math.cos(angle) - across * math.sin(angle)
        taper = (0.70 if row == 0 else 1.0 - 0.39 * t)
        ring = []
        for j in range(sides):
            theta = math.tau * j / (sides if sides > 2 else 2)
            ring.append(len(mesh.vertices))
            mesh.vertices.append(point + (across * math.cos(theta) + normal * (0.65 * math.sin(theta))) * width * taper)
        rows.append(ring)
    tip = len(mesh.vertices)
    mesh.vertices.append(needle_curve(base, director, bend, length, 1))
    # Four sectors of the repeating wax/stomata atlas, with tonal differences by cohort.
    u = (tone + 0.13) / 4.0
    spread = 0.72 / 4.0
    segments = sides if sides > 2 else 1
    for row, (lower, upper) in enumerate(zip(rows, rows[1:])):
        for j in range(segments):
            k = (j + 1) % sides
            x0, x1 = u + spread * j / segments, u + spread * (j + 1) / segments
            v0, v1 = 0.06 + samples[row] * 0.88, 0.06 + samples[row + 1] * 0.88
            mesh.face((lower[j], lower[k], upper[k], upper[j]), ((x0, v0), (x1, v0), (x1, v1), (x0, v1)))
    for j in range(segments):
        k = (j + 1) % sides
        x0, x1 = u + spread * j / segments, u + spread * (j + 1) / segments
        v = 0.06 + samples[-1] * 0.88
        mesh.face((rows[-1][j], rows[-1][k], tip), ((x0, v), (x1, v), ((x0 + x1) * 0.5, 0.96)))


def spray_parts(variant, profile):
    rng = random.Random(profile["seed"] + 454 + 151 * variant)
    main_length = (0.31, 0.40, 0.44, 0.34, 0.38)[variant]
    end = Vector((rng.uniform(-0.061, 0.065), rng.uniform(-0.034, 0.032), main_length))
    branchlets = [(Vector(), end, 74 + variant * 4, 0.0046, 0.0011, 0)]
    for i in range(4 if variant in (1, 2) else 3):
        angle = i * GOLDEN_ANGLE + 0.86 * variant
        t = (0.27, 0.43, 0.59, 0.69)[i]
        start = end * t
        branchlets.append((start, start + Vector((0.114 * math.cos(angle), 0.102 * math.sin(angle), rng.uniform(0.13, 0.204))),
                           33 + rng.randrange(11), 0.0028, 0.00081, i + 1))
    lines = []
    for start, end, count, _, _, cohort in branchlets:
        direction = (end - start).normalized()
        right, up = frame(direction)
        phase = rng.uniform(0, math.tau)
        for i in range(count):
            t = 0.15 + 0.84 * ((i + rng.uniform(0.07, 0.89)) / count) ** 0.87
            phi = phase + GOLDEN_ANGLE * i + rng.uniform(-0.18, 0.18)
            outward = right * math.cos(phi) + up * math.sin(phi)
            side = direction.cross(outward)
            p = line_point(start, end, t, cohort) + (0.0025 - 0.00086 * t) * outward
            tone = 3 if t > 0.82 and (cohort == 0 or variant == 3) else rng.choices([0, 1, 2], [0.27, 0.46, 0.27])[0]
            width = rng.uniform(0.00066, 0.00109)
            length = rng.uniform(*profile["needle_length"])
            pair = []
            for sign in (-1, 1):
                heading = (outward + direction * rng.uniform(0.38, 0.86) + sign * side * rng.uniform(0.10, 0.18)).normalized()
                pair.append((p + outward * 0.0031 + side * (sign * width * 0.44), heading, direction * 0.52 + side * (sign * 0.34),
                             length * rng.uniform(0.92, 1.03), width, tone, sign * rng.uniform(0.32, 0.99)))
            lines.append((p, outward, direction, pair))
    return branchlets, lines


def line_point(a, b, fraction, cohort):
    direction = (b - a).normalized()
    side, _ = frame(direction)
    return a.lerp(b, fraction) + side * (0.006 * math.sin(math.pi * fraction + 0.06 * cohort) * math.sin(math.pi * fraction))


def spray_mesh(variant, profile, level):
    foliage, stems = MeshData(), MeshData()
    branchlets, pairs = spray_parts(variant, profile)
    for start, end, _, radius, tip, cohort in branchlets:
        if level == 1 and cohort != 0:
            continue
        axis = Axis.make("AnnualGrowth", 4, [(*line_point(start, end, t, cohort), radius * (1 - t) + tip * t)
                                             for t in (0, 0.25, 0.54, 0.77, 1)])
        tube(stems, axis, (6, 4, 3)[level + 1], step=(1, 4, 7)[level + 1])
    for index, (base, outward, axis, pair) in enumerate(pairs):
        if (level == 0 and index % 6 != 0) or (level == 1 and index % 12 != 0):
            continue
        for p, direction, bend, length, width, tone, twist in pair:
            sides, samples, multiplier = {
                -1: (5, (0, 0.13, 0.32, 0.55, 0.78, 0.93), 1.0),
                0: (3, (0, 0.50), 1.48),
                1: (2, (0, 0.55), 2.21),
            }[level]
            needles(foliage, p, direction, bend, length, width * multiplier, tone, sides, samples, twist)
        if level == -1:
            sleeve = Axis.make("FascicleSheath", 4, [(*(base - axis * 0.0011), 0.00108), (*(base + outward * 0.0033), 0.00096)])
            tube(stems, sleeve, 6)
    stems.colors.clear()
    return foliage, stems


def append_spray(dst, src, pos, quat, scale, families, family, phase):
    offset = len(dst.vertices)
    dst.vertices.extend(pos + quat @ (vertex * scale) for vertex in src.vertices)
    height = (min(1.0, pos.z / 24.0)) ** 1.55
    dst.colors.extend([(height, 0.95, phase, 0.83)] * len(src.vertices))
    dst.faces.extend(tuple(index + offset for index in face) for face in src.faces)
    dst.uvs.extend(src.uvs)
    dst.materials.extend(src.materials)
    families.extend([family] * len(src.vertices))


def cards(dst, position, rotation, scale, variant, phase, two_planes=False):
    cell = 1 / 5
    u0, u1 = (variant + 0.025) * cell, (variant + 0.975) * cell
    angles = (0.17, math.pi * 0.63) if two_planes else (0.15, math.pi * 0.54, math.pi * 0.95)
    for roll in angles:
        right = Vector((math.cos(roll), math.sin(roll), 0))
        normal = UP.cross(right)
        points = [(-0.091, -0.004), (0.084, -0.002), (0.199, 0.19), (0.171, 0.42), (0.085, 0.578),
                  (-0.089, 0.578), (-0.172, 0.42), (-0.197, 0.19)]
        start = len(dst.vertices)
        for horizontal, vertical in [(0.0, 0.25), *points]:
            dst.vertices.append(position + rotation @ ((right * horizontal + UP * vertical + normal * abs(horizontal) * 0.32) * scale))
            dst.colors.append(((min(1.0, position.z / 24.0)) ** 1.55, 0.95, phase, 0.83))

        def uv(x, y):
            return u0 + (u1 - u0) * (0.5 + x / 0.44), (y + 0.013) / SPRAY_UV_HEIGHT

        for j, a in enumerate(points):
            k = (j + 1) % len(points)
            dst.face((start, start + 1 + j, start + 1 + k), (uv(0, 0.25), uv(*a), uv(*points[k])))


def placed_canopy(shoots, profile, materials, collections, rig, pivots, family_indices):
    from beech_growth import bind

    for level, owner in enumerate(collections):
        templates = [spray_mesh(i, profile, level) for i in range(5)] if level < 2 else None
        batches = {}
        for index, (p, direction, scale, variant, scaffold, _) in enumerate(shoots):
            if level == 2 and index % 11 == 0:
                continue
            band = min(3, max(0, int((p.z - 12.0) // 3.02)))
            key = index % 5 if level == 0 else 0
            batches.setdefault((band, key), []).append((index, p, direction, scale, variant, scaffold))

        for (band, key), batch in batches.items():
            leaves, stems, projected = MeshData(), MeshData(), MeshData()
            leaf_ids, stem_ids, card_ids = [], [], []
            for index, p, direction, scale, variant, scaffold in batch:
                rotation = direction.to_track_quat("Z", "Y")
                family = family_indices[scaffold]
                phase = (family * 0.618) % 1
                if level < 2:
                    needle, twig = templates[variant]
                    append_spray(leaves, needle, p, rotation, scale, leaf_ids, family, phase)
                    append_spray(stems, twig, p, rotation, scale, stem_ids, family, phase)
                # The highest and interior spray silhouettes can use projections at game distances.
                if level == 2 or level == 1 and index % 2 == 0 or level == 0 and band >= 2 and index % 3 == 0:
                    before = len(projected.vertices)
                    cards(projected, p, rotation, scale, variant, phase, two_planes=level != 2)
                    card_ids.extend([family] * (len(projected.vertices) - before))
            geometry = (("Foliage", leaves, leaf_ids, "PineNeedles"), ("Twigs", stems, stem_ids, "PineUpperBark"),
                        ("Foliage_Projection", projected, card_ids, "PineSpray"))
            for name, mesh, ids, mat in geometry:
                if mesh.vertices:
                    obj = mesh.object(f"Pine_{name}_{band}_{key}_LOD{level}", [materials[mat]], owner)
                    attach_families(obj.data, ids)
                    bind(obj, rig, pivots)


def instanced_source(shoots, profile, materials, library, high):
    for variant in range(5):
        leaves, stems = spray_mesh(variant, profile, -1)
        # A single reusable module preserves all fascicles and sheaths as editable surfaces.
        shift = len(leaves.vertices)
        leaves.vertices.extend(stems.vertices)
        leaves.faces.extend(tuple(j + shift for j in face) for face in stems.faces)
        leaves.materials.extend([1] * len(stems.faces))
        leaves.uvs.extend(stems.uvs)
        module = leaves.object(f"Annual_Shoot_{variant+1:02d}", [materials["PineNeedles"], materials["PineUpperBark"]], library)
        module.asset_mark()
        module.asset_data.description = "Pinus sylvestris annual growth with paired needles and basal sheaths"
        placements = [(p, d, s) for p, d, s, v, *_ in shoots if v == variant]
        points = bpy.data.meshes.new(f"ShootPlacement_{variant+1:02d}")
        points.from_pydata([p for p, _, _ in placements], [], [])
        rotation = points.attributes.new("ShootEuler", "FLOAT_VECTOR", "POINT")
        rotation.data.foreach_set("vector", [c for _, d, _ in placements for c in d.to_track_quat("Z", "Y").to_euler()])
        sizes = points.attributes.new("ShootScale", "FLOAT", "POINT")
        sizes.data.foreach_set("value", [s for _, _, s in placements])
        instance = bpy.data.objects.new(points.name, points)
        high.objects.link(instance)
        graph = bpy.data.node_groups.new(f"Scots Pine Shoot Distribution {variant+1}", "GeometryNodeTree")
        for direction in ("INPUT", "OUTPUT"):
            graph.interface.new_socket(name="Geometry", in_out=direction, socket_type="NodeSocketGeometry")
        n = graph.nodes
        io, out = n.new("NodeGroupInput"), n.new("NodeGroupOutput")
        info, scatter = n.new("GeometryNodeObjectInfo"), n.new("GeometryNodeInstanceOnPoints")
        angle, size = n.new("GeometryNodeInputNamedAttribute"), n.new("GeometryNodeInputNamedAttribute")
        angle.data_type, size.data_type = "FLOAT_VECTOR", "FLOAT"
        angle.inputs["Name"].default_value = "ShootEuler"
        size.inputs["Name"].default_value = "ShootScale"
        euler = n.new("FunctionNodeEulerToRotation")
        info.inputs["Object"].default_value = module
        info.inputs["As Instance"].default_value = True
        for node, xy in ((io, (-500, 180)), (info, (-510, -25)), (angle, (-510, -230)), (size, (-275, -245)),
                         (euler, (-273, -105)), (scatter, (0, 110)), (out, (250, 110))):
            node.location = xy
        for outlet, inlet in ((io.outputs["Geometry"], scatter.inputs["Points"]), (info.outputs["Geometry"], scatter.inputs["Instance"]),
                              (angle.outputs["Attribute"], euler.inputs["Euler"]), (euler.outputs["Rotation"], scatter.inputs["Rotation"]),
                              (size.outputs["Attribute"], scatter.inputs["Scale"]), (scatter.outputs["Instances"], out.inputs["Geometry"])):
            graph.links.new(outlet, inlet)
        instance.modifiers.new("Editable annual shoots", "NODES").node_group = graph
