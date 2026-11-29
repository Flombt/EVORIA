"""Palmate modules, shoot placements and a derived leaf atlas for the last LOD."""

from dataclasses import dataclass
import math

import bpy
import numpy as np
from mathutils import Matrix, Vector

from oak_geometry import Axis, MeshData, UP, frame
from kapok_geometry import GOLDEN_ANGLE, weight, wood_tube
from kapok_materials import png


PATTERNS = (
    ([-89, -43, 0, 42, 91], [.078, .115, .147, .123, .083], .109, .039, .012),
    ([-105, -69, -33, 0, 34, 69, 104], [.065, .093, .122, .158, .139, .10, .073], .127, .037, .015),
    ([-97, -64, -31, 2, 36, 66, 102], [.067, .078, .099, .121, .105, .084, .06], .091, .029, .023),
    ([-88, -51, -19, 10, 48, 96], [.074, .093, .135, .154, .107, .079], .118, .036, .019),
    ([-109, -70, -34, -2, 35, 72, 112], [.083, .094, .134, .166, .143, .106, .069], .137, .045, .011),
)
FRONT = Vector((0, 1, 0))


@dataclass
class LeafModule:
    high: MeshData
    game: MeshData
    low: MeshData
    bounds: tuple


@dataclass
class Placement:
    point: Vector
    basis: tuple
    size: float
    variety: int
    phase: float
    rank: float


def stalk(data, points, radii, sides, palette_uv):
    """Small botanical support with end caps and a caller-supplied swatch or UV sampler."""
    start = len(data.vertices)
    for i, (p, radius) in enumerate(zip(points, radii)):
        along = (points[min(len(points) - 1, i + 1)] - points[max(0, i - 1)]).normalized()
        across, above = frame(along)
        data.vertices.extend(p + radius * (math.cos(j * math.tau / sides) * across + math.sin(j * math.tau / sides) * above)
                             for j in range(sides))
    for i in range(len(points) - 1):
        a, b = start + i * sides, start + (i + 1) * sides
        v0, v1 = i / (len(points) - 1), (i + 1) / (len(points) - 1)
        for j in range(sides):
            k = (j + 1) % sides
            u0, u1 = j / sides, (j + 1) / sides
            data.face((a + j, a + k, b + k, b + j),
                      (palette_uv(u0, v0), palette_uv(u1, v0), palette_uv(u1, v1), palette_uv(u0, v1)))
    for ring, order in ((start, -1), (len(data.vertices) - sides, 1)):
        stitch = tuple(range(ring, ring + sides))[::order]
        data.face(stitch, tuple(palette_uv(.4 + .12 * math.cos(j * math.tau / sides),
                                           .45 + .08 * math.sin(j * math.tau / sides)) for j in range(sides)))


def leaf_module(pattern, index, detail):
    angles, lengths, petiole, width, droop = pattern
    data = MeshData()
    hub = Vector((.004 * (index - 2), petiole, .019 + index * .0016))
    pale_green = lambda u, v: (.37 + .24 * u, .095 + .48 * v)
    stalk(data, [Vector((0, 0, 0)), hub * .53 + UP * .005, hub],
          [.00148, .00121, .00101], 5 if detail == "high" else 4, pale_green)
    stations = {"low": (0., .38, .73, 1.), "game": (0., .29, .60, .83, 1.),
                "high": tuple(i / 16 for i in range(17))}[detail]
    section = (-1., -.49, 0., .49, 1.) if detail == "high" else (-1., 0., 1.)
    for number, (degrees, length) in enumerate(zip(angles, lengths)):
        azimuth = math.radians(degrees)
        forward, lateral = Vector((math.sin(azimuth), math.cos(azimuth), 0)), Vector((math.cos(azimuth), -math.sin(azimuth), 0))
        reach = .0082 + length * .017
        base = hub + forward * reach
        base.z += .0015 * math.sin(azimuth)
        if detail == "high":
            stalk(data, [hub + .0007 * forward, base], [.00080, .00050], 3, pale_green)
        elif detail == "low":
            base = hub
        start = len(data.vertices)
        rows = []
        for s in stations:
            center = base + forward * (s * length) + lateral * (s**1.7 * length * .075 * math.sin(number * 1.9 + index))
            if s == 0 and detail == "game":
                center = hub
            center.z += .018 * math.sin(math.pi * s) * (.54 + .36 * math.cos(azimuth)) - droop * s**1.82
            half = width * .57 * (length / max(lengths)) ** .64
            half *= math.sin(math.pi * s**1.15)**.83 if 0 < s < 1 else 0
            spread = (0,) if s in {0, 1} else section
            ids, uvs = [], []
            for x in spread:
                p = center + lateral * (x * half * (1 + .077 * x * math.sin(s * 9 + index + number)))
                p += UP * (x * .0054 * math.sin(s * 8 + index + number) - x * x * .009 * math.sin(math.pi * s))
                ids.append(len(data.vertices))
                uvs.append((.5 + .475 * x, .015 + .97 * s))
                data.vertices.append(p)
            rows.append((ids, uvs))
        for (a, uv), (b, uv_next) in zip(rows, rows[1:]):
            for j in range(len(section) - 1):
                ids = ([a[0]] if len(a) == 1 else [a[j], a[j + 1]]) + ([b[0]] if len(b) == 1 else [b[j + 1], b[j]])
                face_uvs = ([uv[0]] if len(a) == 1 else [uv[j], uv[j + 1]]) + ([uv_next[0]] if len(b) == 1 else [uv_next[j + 1], uv_next[j]])
                data.face(tuple(ids), tuple(face_uvs))
        assert len(data.vertices) > start
    return data


def modules(collection, material):
    result = []
    for index, pattern in enumerate(PATTERNS):
        high = leaf_module(pattern, index, "high")
        game = leaf_module(pattern, index, "game")
        low = leaf_module(pattern, index, "low")
        xyz = np.asarray(high.vertices)
        left, bottom = xyz[:, :2].min(axis=0) - .003
        right, top = xyz[:, :2].max(axis=0) + .003
        obj = high.object(f"Kapok Palmate {index + 1} - {len(pattern[0])} Leaflets", [material], collection)
        obj.asset_mark()
        obj.asset_data.description = "Ceiba pentandra palmate leaf. Origin at twig attachment, metre units."
        result.append(LeafModule(high, game, low, (left, bottom, right, top)))
    return result


def leaf_card_atlas(templates, leaf_color, folder):
    """Project the authored module geometry, including petiolules, into a padded RGBA atlas."""
    tile, columns, rows = 320, 3, 2
    margin = 17
    image = np.zeros((tile * rows, tile * columns, 4), dtype=np.float32)
    details = []
    for index, module in enumerate(templates):
        x0, y0, x1, y1 = module.bounds
        origin = np.array((x0, y0))
        scale = (tile - 2 * margin) / np.array((x1 - x0, y1 - y0))
        offset_x, offset_y = tile * (index % columns), tile * (index // columns)
        target = image[offset_y:offset_y + tile, offset_x:offset_x + tile]
        height = np.full((tile, tile), -1., dtype=np.float32)
        coordinates = (np.asarray(module.high.vertices)[:, :2] - origin) * scale + margin
        cursor = 0
        for face in module.high.faces:
            uv = np.asarray(module.high.uvs[cursor:cursor + len(face)])
            cursor += len(face)
            for k in range(1, len(face) - 1):
                a, b, c = coordinates[[face[0], face[k], face[k + 1]]]
                zz = np.asarray([module.high.vertices[face[j]].z for j in [0, k, k + 1]])
                minimum = np.floor(np.minimum(np.minimum(a, b), c)).astype(int).clip(0, tile - 1)
                maximum = np.ceil(np.maximum(np.maximum(a, b), c)).astype(int).clip(0, tile - 1)
                left, bottom = minimum
                right, top = maximum + 1
                gx, gy = np.meshgrid(np.arange(left, right) + .5, np.arange(bottom, top) + .5)
                dx, dy = b - a, c - a
                det = dx[0] * dy[1] - dx[1] * dy[0]
                if abs(det) < .0001:
                    continue
                s = ((gx - a[0]) * dy[1] - (gy - a[1]) * dy[0]) / det
                t = (dx[0] * (gy - a[1]) - dx[1] * (gx - a[0])) / det
                z = zz[0] + s * (zz[1] - zz[0]) + t * (zz[2] - zz[0])
                area = np.s_[bottom:top, left:right]
                covers = (s >= 0) & (t >= 0) & (s + t <= 1) & (height[area] < z)
                if not covers.any():
                    continue
                coords = uv[0] + s[covers, None] * (uv[k] - uv[0]) + t[covers, None] * (uv[k + 1] - uv[0])
                uv_index = (coords * leaf_color.shape[0]).astype(int).clip(0, leaf_color.shape[0] - 1)
                target[area][covers, :3] = leaf_color[uv_index[:, 1], uv_index[:, 0]]
                target[area][covers, 3] = 1.
                height[area][covers] = z[covers]
        occupied = target[:, :, 3] > 0
        details.append(float(occupied.mean()))
        # Dilate the RGB only. GPU mipmaps do not expose black color around the cutout.
        for _ in range(8):
            for axis, direction in ((0, 1), (1, -1), (0, -1), (1, 1)):
                spread = np.roll(occupied, direction, axis) & ~occupied
                target[spread, :3] = np.roll(target[:, :, :3], direction, axis)[spread]
                occupied |= spread
        target[~occupied, :3] = (.22, .344, .103)
    png(folder / "T_Kapok_LeafCard_BaseColor.png", image)
    half_u, half_v = .5 / (tile * columns), .5 / (tile * rows)
    uv = []
    for index in range(len(templates)):
        x0 = (index % columns + margin / tile) / columns - half_u
        x1 = (index % columns + 1 - margin / tile) / columns + half_u
        y0 = (index // columns + margin / tile) / rows - half_v
        y1 = (index // columns + 1 - margin / tile) / rows + half_v
        uv.append(((x0, y0), (x1, y0), (x1, y1), (x0, y1)))
    return uv, details


def leaf_placements(shoots, profile, rng):
    result = []
    for shoot in shoots:
        count = rng.randint(*profile["crown"]["leaves"])
        start = rng.uniform(.105, .255)
        spin = rng.uniform(-math.pi, math.pi)
        size = rng.uniform(.83, 1.26)
        for k in range(count):
            distance = start + (.98 - start) * (k + rng.uniform(.18, .88)) / count
            pos, tangent, radius = shoot.at(distance)
            cross = UP.cross(tangent)
            if cross.length_squared < .015:
                cross = frame(tangent)[0]
            cross.normalize()
            along = (cross * math.sin(spin + k * GOLDEN_ANGLE) * .92 + tangent * rng.uniform(.42, .92)).normalized()
            along.z = rng.uniform(-.29, .47)
            along.normalize()
            right = along.cross(UP).normalized()
            roll = rng.uniform(-.64, .64)
            right = right * math.cos(roll) + along.cross(right) * math.sin(roll)
            normal = right.cross(along).normalized()
            right.normalize()
            # Attachment lies on a real, alternating shoot node.
            pos += along * (radius * .55)
            variety = rng.choices(range(len(PATTERNS)), weights=(15, 34, 18, 12, 21))[0]
            result.append(Placement(pos, (right, along, normal), size * rng.uniform(.78, 1.25), variety,
                                    shoot.phase, rng.random()))
    return result


def transform(point, placement, factor):
    return placement.point + factor * placement.size * sum((d * v for d, v in zip(placement.basis, point)), Vector())


def append_leaf(data, local, placement, factor):
    start = len(data.vertices)
    points = [transform(v, placement, factor) for v in local.vertices]
    data.vertices.extend(points)
    data.colors.extend(weight(v, 5, placement.phase, min(1, q.length / .185)) for q, v in zip(local.vertices, points))
    data.faces.extend(tuple(i + start for i in face) for face in local.faces)
    data.uvs.extend(local.uvs)
    data.materials.extend(local.materials)


def append_card(data, module, uv, placement, cover):
    left, bottom, right, top = module.bounds
    start = len(data.vertices)
    points = [transform(p, placement, cover) for p in ((left, bottom, 0), (right, bottom, 0), (right, top, .008), (left, top, -.003))]
    data.vertices.extend(points)
    data.colors.extend(weight(p, 5, placement.phase, flutter) for p, flutter in zip(points, (.04, .04, .80, .80)))
    data.face(tuple(range(start, start + 4)), uv)


def canopy_meshes(bough, wood, shoots, placements, templates, card_uvs, collections, materials):
    objects = []
    for i, owner in enumerate(collections):
        branches = MeshData()
        leaves = [MeshData(), MeshData()] if i == 0 else [MeshData()] if i == 1 else []
        cards = MeshData()
        for axis in wood:
            if i > 1 and axis.order > 2:
                continue
            sides = (10, 6, 5)[i] if axis.order == 2 else (7, 5)[i]
            wood_tube(branches, axis, sides, (1, 2, 2)[i])
        for index, axis in enumerate(shoots):
            if i == 0 or (i == 1 and index % 3 != 1):
                wood_tube(branches, axis, 5 if i == 0 else 4, 1 if i == 0 else 2)
        for index, place in enumerate(placements):
            module = templates[place.variety]
            if i == 0 and place.rank < .395:
                append_leaf(leaves[index % 2], module.game, place, 1.)
            elif i == 1 and place.rank < .14:
                append_leaf(leaves[0], module.low, place, 1.08)
            elif place.rank < (1., .86, .71)[i]:
                append_card(cards, module, card_uvs[place.variety], place, (1., 1.074, 1.172)[i])
        key = f"Kapok_LOD{i}_"
        wood_mesh = branches.object(key + "Twig_" + bough.name, [materials["Bark"]], owner)
        leaf_meshes = [data.object(f"{key}Leaf_{bough.name}_{index}", [materials["Leaf"]], owner)
                       for index, data in enumerate(leaves)]
        leaf_meshes.append(cards.object(f"{key}Leaf_Cards_{bough.name}", [materials["Card"]], owner))
        objects.append((wood_mesh, leaf_meshes))
    return objects


def instance_preview(placements, templates, collection, module_collection):
    """Editable distribution from the exact LOD0 attachment transforms."""
    graph = bpy.data.node_groups.new("Kapok | Palmate leaves on shoot nodes", "GeometryNodeTree")
    for name, direction in (("Geometry", "INPUT"), ("Geometry", "OUTPUT")):
        graph.interface.new_socket(name=name, in_out=direction, socket_type="NodeSocketGeometry")
    nodes, links = graph.nodes, graph.links
    start, end = nodes.new("NodeGroupInput"), nodes.new("NodeGroupOutput")
    leaves = nodes.new("GeometryNodeCollectionInfo")
    leaves.inputs["Collection"].default_value = module_collection
    leaves.inputs["Separate Children"].default_value = True
    leaves.inputs["Reset Children"].default_value = True
    points = nodes.new("GeometryNodeInstanceOnPoints")
    points.inputs["Pick Instance"].default_value = True
    links.new(start.outputs["Geometry"], points.inputs["Points"])
    links.new(leaves.outputs[0], points.inputs["Instance"])
    links.new(points.outputs[0], end.inputs["Geometry"])
    for attribute, typ, output in (("morphology", "INT", "Instance Index"), ("leaf_angles", "FLOAT_VECTOR", "Rotation"),
                                   ("leaf_scale", "FLOAT_VECTOR", "Scale")):
        node = nodes.new("GeometryNodeInputNamedAttribute")
        node.data_type = typ
        node.inputs["Name"].default_value = attribute
        links.new(node.outputs["Attribute"], points.inputs[output])
    start.location, leaves.location, points.location, end.location = (-520, 200), (-520, 20), (0, 200), (340, 200)
    for node, y in zip([n for n in nodes if n.bl_idname == "GeometryNodeInputNamedAttribute"], (0, -162, -324)):
        node.location = (-270, y)
    mesh = bpy.data.meshes.new("Kapok Editable Leaf Attachments")
    mesh.from_pydata([p.point for p in placements], [], [])
    attrs = mesh.attributes
    attrs.new("morphology", "INT", "POINT").data.foreach_set("value", [p.variety for p in placements])
    angles = [axis for p in placements for axis in Matrix(p.basis).transposed().to_euler()]
    attrs.new("leaf_angles", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", angles)
    attrs.new("leaf_scale", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", [p.size for p in placements for _ in range(3)])
    preview = bpy.data.objects.new(mesh.name, mesh)
    collection.objects.link(preview)
    preview.modifiers.new("Editable palmate distribution", "NODES").node_group = graph
    return preview
