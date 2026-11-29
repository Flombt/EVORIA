"""Architecture and cork relief of the Evoria Quercus suber hero."""

import math
import random

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform

from oak_geometry import Axis, UP, apply, copy_mesh, frame
from cork_oak_wind import WindMesh, set_families


BARK_TILE = 1.40
CORE_LIMIT = 0.057


def scaffold(profile):
    trunk = Axis.make("Trunk", 0, profile["trunk"])
    limbs = [
        Axis.make(name, 1, guides, phase=(0.19 + i * 0.61803399) % 1)
        for i, (name, guides) in enumerate(profile["limbs"].items())
    ]
    roots = [
        Axis.make(f"Root_{name}", 1, guides, phase=(0.13 + i * 0.263) % 1, root=True)
        for i, (name, guides) in enumerate(profile["roots"].items())
    ]
    return [trunk, *limbs], roots


def within_crown(point):
    x, y, z = point
    angle = math.atan2(y, x)
    radius = math.hypot(x, y)
    edge = 6.65 + 0.37 * math.cos(3 * angle + 0.40) + 0.29 * math.sin(5 * angle)
    if radius > edge * 0.88:
        excess = radius - edge * 0.88
        target = edge * 0.88 + 1.12 * (1 - math.exp(-excess / 1.12))
        x, y = x * target / radius, y * target / radius
    top = 15.1 - 0.048 * (x * x + (y - 0.45) ** 2)
    if z > top - 0.80:
        z = top - 0.80 + 0.91 * (1 - math.exp(-(z - top + 0.80) / 0.91))
    return Vector((x, y, z))


def grow(profile, main):
    rng = random.Random(profile["seed"])
    parents = {axis.name: "Trunk" for axis in main[1:]}
    parents["WestCrown"] = "West"
    levels = {2: [], 3: [], 4: [], 5: []}
    for order, upstream in enumerate([main, levels[2], levels[3], levels[4]], 2):
        for parent in upstream:
            if parent.name == "FruitSprig":
                continue
            if order == 2:
                count = rng.randint(10, 13) if parent.order else 9
                start = 0.31 if parent.order else 0.57
                length = (1.2, 3.24)
            elif order == 3:
                count = rng.randint(6, 9)
                start, length = 0.27, (0.57, 1.59)
            elif order == 4:
                count = rng.randint(5, 7)
                start, length = 0.29, (0.24, 0.65)
            else:
                count = rng.randint(3, 5)
                start, length = 0.31, (0.16, 0.36)
            offset = rng.uniform(0, math.tau)
            for index in range(count):
                f = start + (0.998 - start) * ((index + rng.uniform(0.28, 0.88)) / count) ** 0.93
                p, parent_dir, radius = parent.at(f)
                a, b = frame(parent_dir)
                angle = offset + index * 2.399963 + rng.uniform(-0.56, 0.49)
                side = a * math.cos(angle) + b * math.sin(angle)
                twist = a * -math.sin(angle) + b * math.cos(angle)
                horizontal = Vector((p.x + 0.05, p.y - 0.32, 0))
                out = horizontal.normalized() if horizontal.length > 0.0001 else Vector((1, 0, 0))
                diverge = (parent_dir * rng.uniform(0.38, 0.81) + side * rng.uniform(0.63, 0.96)).normalized()
                reach = rng.uniform(*length) * (1.06 - 0.20 * f)
                if order < 4:
                    diverge = (diverge + UP * rng.uniform(0.24, 0.57) + out * rng.uniform(-0.04, 0.27)).normalized()
                    if order == 2 and parent.name in {"Trunk", "EastCrown", "WestCrown"} and index % 3 == 1:
                        diverge = (diverge * 0.48 - out * 0.42 + side * 0.46 + UP * 0.23).normalized()
                end = within_crown(p + diverge * reach + UP * reach * rng.uniform(-0.16, 0.26))
                if order == 2:
                    end.z = max(end.z, p.z - 0.26)
                if (end - p).length < reach * 0.24:
                    end += (twist * 0.59 + out * 0.18) * reach
                bend = (twist * rng.uniform(-0.24, 0.27) - UP * rng.uniform(0.035, 0.23)) * reach
                r = max({2: 0.0048, 3: 0.0027, 4: 0.00155, 5: 0.00095}[order], radius * rng.uniform(0.29, 0.57))
                anchor = p + side * (0.31 * radius)
                guides = [
                    (*anchor, r),
                    (*(p.lerp(end, 0.31) + bend + side * (0.30 * r)), r * rng.uniform(0.59, 0.80)),
                    (*(p.lerp(end, 0.65) + bend * 0.62), r * rng.uniform(0.30, 0.46)),
                    (*end, max(0.00045, r * 0.105)),
                ]
                name = f"{parent.name}_{index:02d}"
                phase = (parent.phase + rng.uniform(-0.09, 0.09)) % 1
                levels[order].append(Axis.make(name, order, guides, p if order == 2 else parent.base, phase))
                parents[name] = parent.name
    parents.update({name: "Trunk" for name in ("Root_Front", "Root_West", "Root_East", "Root_Rear", "Root_Northeast")})
    parents.update({"Root_FrontFork": "Root_Front", "Root_EastFork": "Root_East"})
    return levels, parents


def wind(point, axis, flutter=0.0):
    return (min(1.0, max(0, point.z / 15.0) ** 1.45),
            0.0 if axis.root else (0.07, 0.20, 0.36, 0.59, 0.78, 0.93)[axis.order],
            axis.phase, flutter)


def cap(data, offset, sides, material, center, axis, tip):
    first = len(data.vertices)
    data.vertices.append(center)
    data.colors.append(wind(center, axis))
    for i in range(sides):
        a, b = offset + i, offset + (i + 1) % sides
        points = [(0.5 + 0.45 * math.cos(j * math.tau / sides),
                   0.5 + 0.45 * math.sin(j * math.tau / sides)) for j in (i, i + 1)]
        if tip:
            data.face((first, a, b), ((0.5, 0.5), *points), material)
        else:
            data.face((first, b, a), ((0.5, 0.5), *reversed(points)), material)


def sample_relief(height, u, v):
    size = height.shape[0]
    x, y = ((u % 1) * size - 0.5), ((v % 1) * size - 0.5)
    i, j = np.floor(x).astype(np.int32), int(math.floor(y))
    s, t = x - i, y - j
    i0, i1, j0, j1 = i % size, (i + 1) % size, j % size, (j + 1) % size
    return ((1 - s) * height[j0, i0] + s * height[j0, i1]) * (1 - t) + (
        (1 - s) * height[j1, i0] + s * height[j1, i1]) * t


def sweep(data, axis, sides, material=0, step=1, height=None):
    """Transport the ring frame and displace the same coordinates used by the PBR maps."""
    initial, final = 0, len(axis.points) - 1
    rows = []
    for lo, hi in zip(range(initial, final, step), range(step, final + step, step)):
        hi = min(hi, final)
        a, b = axis.points[lo], axis.points[hi]
        r0, r1 = axis.radii[lo], axis.radii[hi]
        count = max(1, math.ceil((b - a).length / 0.019)) if height is not None else 1
        for i in range(count):
            t = i / count
            rows.append((a.lerp(b, t), r0 + (r1 - r0) * t, axis.lengths[lo] + (axis.lengths[hi] - axis.lengths[lo]) * t))
    rows.append((axis.points[-1], axis.radii[-1], axis.lengths[-1]))
    start = len(data.vertices)
    turns = max(1, round(math.tau * axis.radii[int(len(axis.radii) * 0.28)] / BARK_TILE))
    u_shift = axis.phase * 0.83 + 0.17
    theta = np.arange(sides) * math.tau / sides
    columns = np.arange(sides) * turns / sides + u_shift
    before = None
    for i, (p, radius, distance) in enumerate(rows):
        tang = (rows[min(i + 1, len(rows) - 1)][0] - rows[max(i - 1, 0)][0]).normalized()
        right = frame(tang)[0] if before is None else (before - tang * before.dot(tang)).normalized()
        across = tang.cross(right)
        before = right
        v = distance / BARK_TILE + 0.73 * axis.phase
        angle = theta + 0.082 * math.sin(distance * 0.83 + axis.phase * 4)
        ribs = 0.046 * np.sin(3 * angle + distance * 0.96 + 3 * axis.phase) + 0.022 * np.cos(5 * angle - 1.1 * distance)
        if axis.order == 0:
            ribs += 0.075 * np.cos(5 * angle + 1.44 * distance) * math.exp(-max(0, p.z) * 1.05)
        relief = (sample_relief(height, columns, v) - 0.76) * min(0.062, radius * 0.30) if height is not None else 0
        scale = radius * (1 + ribs) + relief
        sill = 0.72 + 0.09 * math.sin(1.72 * distance) if axis.root else 1.0
        for x, y in zip(np.cos(angle) * scale, np.sin(angle) * scale * sill):
            vertex = p + right * float(x) + across * float(y)
            data.vertices.append(vertex)
            data.colors.append(wind(vertex, axis))
        if i == 0:
            continue
        first = start + (i - 1) * sides
        lower = rows[i - 1][2] / BARK_TILE + 0.73 * axis.phase
        for j in range(sides):
            nxt = (j + 1) % sides
            u0, u1 = columns[j], (j + 1) * turns / sides + u_shift
            if material == 1:
                a, b = 0.77 + 0.20 * j / sides, 0.77 + 0.20 * (j + 1) / sides
                low = 0.53 + 0.42 * rows[i - 1][2] / rows[-1][2]
                high = 0.53 + 0.42 * distance / rows[-1][2]
                uv = ((a, low), (b, low), (b, high), (a, high))
            else:
                uv = ((u0, lower), (u1, lower), (u1, v), (u0, v))
            data.face((first + j, first + nxt, first + sides + nxt, first + sides + j), uv, material)
    cap(data, start, sides, material, rows[0][0], axis, False)
    cap(data, start + sides * (len(rows) - 1), sides, material, rows[-1][0], axis, True)


def reproject(source, target):
    source.calc_loop_triangles()
    points = [v.co.copy() for v in source.vertices]
    triangles = [tuple(t.vertices) for t in source.loop_triangles]
    layer = source.uv_layers["SurfaceUV"].data
    coords = [tuple(Vector((*layer[i].uv, 0)) for i in t.loops) for t in source.loop_triangles]
    tree = BVHTree.FromPolygons(points, triangles, all_triangles=True)
    uv = np.empty((len(target.vertices), 2), dtype=np.float32)
    colors = np.empty((len(uv), 4), dtype=np.float32)
    groups = np.empty(len(uv), dtype=np.int32)
    source_groups = np.empty(len(points), dtype=np.int32)
    source.attributes["WindFamily"].data.foreach_get("value", source_groups)
    source_wind = source.color_attributes["Wind"].data
    for vertex in target.vertices:
        nearest, _, index, _ = tree.find_nearest(vertex.co)
        a, b, c = triangles[index]
        uv[vertex.index] = barycentric_transform(nearest, points[a], points[b], points[c], *coords[index]).xy
        chosen = min((a, b, c), key=lambda i: (points[i] - nearest).length_squared)
        colors[vertex.index] = source_wind[chosen].color
        groups[vertex.index] = source_groups[chosen]
    # Correct loop UVs across the periodic seams of the axial source.
    corners = np.empty(len(target.loops), dtype=np.int32)
    target.loops.foreach_get("vertex_index", corners)
    starts = np.empty(len(target.polygons), dtype=np.int32)
    lengths = np.empty(len(starts), dtype=np.int32)
    target.polygons.foreach_get("loop_start", starts)
    target.polygons.foreach_get("loop_total", lengths)
    anchor = np.repeat(uv[corners[starts]], lengths, axis=0)
    delta = uv[corners] - anchor
    layout = target.uv_layers.get("SurfaceUV") or target.uv_layers.new(name="SurfaceUV")
    layout.uv.foreach_set("vector", (anchor + delta - np.rint(delta)).ravel())
    layer_wind = target.color_attributes.get("Wind") or target.color_attributes.new(name="Wind", type="FLOAT_COLOR", domain="POINT")
    layer_wind.data.foreach_set("color", colors.ravel())
    set_families(target, groups)


def split_axes(main, roots):
    joins, fine = [], []
    for axis in [*main, *roots]:
        if axis.name == "FruitSprig":
            fine.append(axis)
            continue
        cutoff = next((i for i, radius in enumerate(axis.radii) if radius < CORE_LIMIT), len(axis.points) - 1)
        ends_at_cutoff = 1 < cutoff < len(axis.points) - 2 and not axis.root
        if ends_at_cutoff:
            split = (*axis.points[cutoff], axis.radii[cutoff])
            split_tail = max(1, cutoff - 4)
            boundary = (*axis.points[split_tail], axis.radii[split_tail] * 0.84)
            front = [p for p in axis.guides if Vector(p[:3]).z < split[2]]
            back = [p for p in axis.guides if Vector(p[:3]).z > split[2]]
            if front and back:
                joins.append(Axis.make(axis.name, axis.order, [*front, split], axis.base, axis.phase))
                fine.append(Axis.make(axis.name, axis.order, [boundary, *back], axis.base, axis.phase))
                continue
        joins.append(axis)
    return joins, fine


def wood_core(main, roots, height, materials, owner, families):
    raw_data = WindMesh(families)
    joins, fine = split_axes(main, roots)
    for axis in joins:
        sides = 160 if axis.order == 0 else 72 if axis.root else 86
        sweep(raw_data, axis, sides, height=height)
        raw_data.tag(axis)
    raw = raw_data.object("Cork axial surfaces", materials[:1], owner)
    solid = copy_mesh(raw, "Cork fused trunk and roots", owner, 1.0)
    remesh = solid.modifiers.new("Fuse roots and scaffold junctions", "REMESH")
    remesh.mode = "VOXEL"
    remesh.voxel_size = 0.013
    remesh.use_smooth_shade = True
    apply(solid, remesh)
    smooth = solid.modifiers.new("Remove voxel terraces", "SMOOTH")
    smooth.factor, smooth.iterations = 0.53, 2
    apply(solid, smooth)
    reproject(raw.data, solid.data)
    raw.hide_render = True
    raw.hide_set(True)
    return solid, fine


def detailed_shoot(axis, index):
    return axis.name.startswith(("Fruitlet", "FruitSprig")) or (axis.points[0].z < 7 and index % 2 == 0) or index % 6 == 0


def wood_lods(core, fine, levels, materials, lods, families):
    for lod, owner in enumerate(lods):
        core_copy = copy_mesh(core, f"CorkOak_Bark_LOD{lod}", owner, (0.29, 0.084, 0.026)[lod])
        tip_data = WindMesh(families)
        for axis in fine:
            sweep(tip_data, axis, (11, 8, 6)[lod], material=0, step=1 + lod)
            tip_data.tag(axis)
        for order in range(2, 6 - lod):
            for index, axis in enumerate(levels[order]):
                if lod == 2 and order == 3 and axis.radii[0] < 0.013:
                    continue
                if lod == 1 and order == 4 and (index % 3 != 0 or axis.radii[0] < 0.0017):
                    continue
                if order == 5 and not detailed_shoot(axis, index):
                    continue
                sides = {2: (9, 7, 6), 3: (5, 4, 4), 4: (4, 3, 3), 5: (3, 3, 3)}[order][lod]
                stride = {2: 2 + lod, 3: 2 + lod, 4: 3 + lod, 5: 4}[order]
                sweep(tip_data, axis, sides, material=int(order > 2), step=stride)
                tip_data.tag(axis)
        tips = tip_data.object(f"CorkOak_Branches_LOD{lod}", materials[:2], owner)
        for obj in (core_copy, tips):
            obj["lod"] = lod


def guides(axes, parents, owner):
    for axis in axes:
        curve = bpy.data.curves.new(axis.name, "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = 0.01 if axis.order < 2 else 0
        spline = curve.splines.new("BEZIER")
        spline.bezier_points.add(len(axis.guides) - 1)
        for handle, data in zip(spline.bezier_points, axis.guides):
            handle.co = data[:3]
            handle.radius = data[3] / 0.01
            handle.handle_left_type = handle.handle_right_type = "AUTO"
        obj = bpy.data.objects.new(axis.name, curve)
        owner.objects.link(obj)
        obj["parent_axis"] = parents.get(axis.name, "")
        obj["order"] = axis.order
        obj["relative_age"] = (1.0, 0.78, 0.45, 0.27, 0.12, 0.04)[axis.order]
        obj["flexibility"] = wind(axis.points[0], axis)[1]
        obj["phase"] = axis.phase
        obj["first_tangent"] = list((axis.points[1] - axis.points[0]).normalized())
