"""Ceiba axes, asymmetric plank buttresses, welded wood and wind weights (metres)."""

import math
from bisect import bisect_right

import bpy
import numpy as np
from mathutils import Vector

from oak_geometry import Axis, MeshData, UP, apply, copy_mesh, frame, transferred_projection


TAU = math.tau
GOLDEN_ANGLE = math.pi * (3 - math.sqrt(5))


def skeleton(profile):
    return [
        Axis.make("Trunk", 0, profile["stem"]),
        *(Axis.make(name, 1, nodes, phase=(index + 1) / (len(profile["boughs"]) + 1))
          for index, (name, nodes) in enumerate(profile["boughs"].items())),
    ]


def weight(point, order, phase, flex=0):
    return (min(1.0, max(0.0, point.z / 42)) ** 1.55, min(0.94, order * 0.17), phase, flex)


def append_axial_cylinder(data, rings, u_tiles, arc_lengths, phase, order, material=0, coordinates=None):
    """Draw consistently wound closed sections, with a whole-tile unwrap at the seam."""
    start, sides = len(data.vertices), len(rings[0])
    for ring in rings:
        data.vertices.extend(ring)
        data.colors.extend(weight(point, order, phase) for point in ring)
    for row, (v0, v1) in enumerate(zip(arc_lengths, arc_lengths[1:])):
        a, b = start + row * sides, start + (row + 1) * sides
        for j in range(sides):
            k = (j + 1) % sides
            u0, u1 = phase + j * u_tiles / sides, phase + (j + 1) * u_tiles / sides
            uv = ((u0, v0), (u1, v0), (u1, v1), (u0, v1))
            if coordinates is not None:
                uv = tuple(coordinates(row + level, column, j >= sides // 2)
                           for level, column in ((0, j), (0, k), (1, k), (1, j)))
            data.face((a + j, a + k, b + k, b + j), uv, material)
    for row in (0, len(rings) - 1):
        cap = len(data.vertices)
        center = sum(rings[row], Vector()) / sides
        data.vertices.append(center)
        data.colors.append(weight(center, order, phase))
        a = start + row * sides
        for j in range(sides):
            k = (j + 1) % sides
            jj, kk = (k, j) if row == 0 else (j, k)
            radial = lambda i: (0.5 + 0.46 * math.cos(i * TAU / sides), 0.5 + 0.46 * math.sin(i * TAU / sides))
            data.face((cap, a + jj, a + kk), ((0.5, 0.5), radial(jj), radial(kk)), material)


def wood_tube(data, axis, sides, step=1, material=0):
    rows = [*range(0, len(axis.points) - 1, step), len(axis.points) - 1]
    # Each cylinder carries its own scale reference, constrained to whole texture tiles.
    circumference = max(1, round(TAU * axis.radii[len(axis.points) // 4] / 1.15))
    rings, distances, prior = [], [], None
    for row in rows:
        point = axis.points[row]
        direction = (axis.points[min(row + 1, len(axis.points) - 1)] - axis.points[max(0, row - 1)]).normalized()
        across = frame(direction)[0] if prior is None else (prior - direction * prior.dot(direction)).normalized()
        up = direction.cross(across)
        distance = axis.lengths[row]
        ring = []
        for j in range(sides):
            turn = j * TAU / sides + 0.08 * math.sin(0.52 * distance + axis.phase * TAU)
            lobes = 0.029 * math.sin(3 * turn + 0.18 * distance) + 0.025 * math.sin(5 * turn - 0.37 * distance)
            ridges = 0.007 * math.sin(14 * turn + math.sin(0.8 * distance))
            ring.append(point + (across * math.cos(turn) + up * math.sin(turn))
                        * axis.radii[row] * (1 + lobes + ridges))
        prior = across
        rings.append(ring)
        distances.append(distance / 1.30 + 3 * axis.phase)
    append_axial_cylinder(data, rings, circumference, distances, axis.phase, axis.order, material)


def interpolation(rows, i, t, col):
    a, b = rows[i][col], rows[i + 1][col]
    previous, following = rows[max(0, i - 1)][col], rows[min(len(rows) - 1, i + 2)][col]
    m0, m1 = (b - previous) * 0.5, (following - a) * 0.5
    value = a + (b - a) * (3 * t * t - 2 * t**3) + m0 * t * (1 - t)**2 - m1 * t * t * (1 - t)
    return max(min(a, b), min(max(a, b), value))


def root_section(spec, distance):
    rows = spec["section"]
    i = max(0, min(len(rows) - 2, bisect_right([row[0] for row in rows], distance) - 1))
    t = min(1., max(0., (distance - rows[i][0]) / (rows[i + 1][0] - rows[i][0])))
    top, width, bottom, side = (interpolation(rows, i, t, col) for col in range(1, 5))
    angle = math.radians(spec["angle"])
    forward = Vector((math.cos(angle), math.sin(angle), 0))
    across = UP.cross(forward)
    return forward * distance + across * side, across, top, width, bottom


def buttress(data, spec, sides, step, index):
    rows = spec["section"]
    stations = []
    for a, b in zip(rows, rows[1:]):
        count = max(2, math.ceil((b[0] - a[0]) / step))
        stations.extend(a[0] + (b[0] - a[0]) * j / count for j in range(count))
    stations.append(rows[-1][0])
    rings, distances, prior, travel = [], [], None, 0.
    for distance in stations:
        point, across, top, width, bottom = root_section(spec, distance)
        ring = []
        for j in range(sides):
            angle = j * TAU / sides
            height = (1 + math.cos(angle)) * .5
            # Thin crest above flared feet, with opposing folds on the two flanks.
            ripple = 1 + .115 * math.sin(distance * 3.35 + 4 * height + index) + .083 * math.sin(9 * height - distance * .7)
            section = -math.sin(angle) * width * (.48 + 1.05 * (1 - height) ** .7) * ripple
            lean = width * height * .42 * math.sin(distance * 1.57 + index * .93)
            z = bottom + (top - bottom) * height
            ring.append(point + across * (section + lean) + UP * z)
        crest = point + UP * top
        if prior is not None:
            travel += (crest - prior).length
        prior = crest
        rings.append(ring)
        distances.append(travel / 1.30 + index / 4)
    # Leave the seam under the terrain, and measure the two flanks independently.
    # A single circumferential UV span would greatly stretch the tall inner sections.
    around = []
    for ring in rings:
        forward = [0.]
        backward = [0.]
        for j in range(1, sides // 2 + 1):
            forward.append(forward[-1] + (ring[j] - ring[j - 1]).length / 1.15)
            backward.append(backward[-1] - (ring[-j] - ring[(-j + 1) % sides]).length / 1.15)
        around.append((forward, backward))
    lengthwise = [[index / 4] * sides]
    for previous, current in zip(rings, rings[1:]):
        lengthwise.append([v + (b - a).length / 1.30 for v, a, b in zip(lengthwise[-1], previous, current)])

    def coordinates(row, column, reverse):
        u = around[row][1 if reverse else 0][(sides - column) % sides if reverse else column]
        return u + .138 * index, lengthwise[row][column]

    append_axial_cylinder(data, rings, 0, distances, 0, 0, coordinates=coordinates)


def fused_wood(profile, primary, material, owner, voxel):
    projected = MeshData()
    for limb in primary:
        wood_tube(projected, limb, 74 if limb.order == 0 else 30)
    for index, spec in enumerate(profile["roots"].values()):
        buttress(projected, spec, 56, 0.071, index)
    projection = projected.object("KapokBarkProjection", [material], owner)
    solid = projection.copy()
    solid.data = projection.data.copy()
    solid.name = "KapokWeldedScaffold"
    owner.objects.link(solid)
    weld = solid.modifiers.new("Weld plank roots and primary forks", "REMESH")
    weld.mode = "VOXEL"
    weld.voxel_size = voxel
    weld.use_smooth_shade = True
    apply(solid, weld)
    smooth = solid.modifiers.new("Round weld transitions", "SMOOTH")
    smooth.factor = 0.88
    smooth.iterations = 4
    apply(solid, smooth)
    transferred_projection(projection, solid, {})
    mesh = projection.data
    bpy.data.objects.remove(projection, do_unlink=True)
    bpy.data.meshes.remove(mesh)
    return solid


def distal_axis(parent, fraction, side, size, radius_fraction, order, name, rng, horizontal_bias):
    center, tangent, radius = parent.at(fraction)
    cross = UP.cross(tangent)
    if cross.length_squared < .01:
        cross = frame(tangent)[0]
    cross.normalize()
    azimuth = side * rng.uniform(.67, 1.13)
    rise = rng.uniform(*horizontal_bias)
    heading = tangent * rng.uniform(.38, .87) + azimuth * cross + UP * rise
    heading.normalize()
    span = size * rng.uniform(.76, 1.20)
    tip = center + heading * span
    radius0 = radius * radius_fraction
    # Broad first-order species architecture followed by the more upturned tips.
    aloft = max(0, tip.z - 41.35)
    tip.z -= aloft * .94
    horizontal = Vector((tip.x - .18, tip.y - .26))
    if horizontal.length > 12.46:
        horizontal = horizontal.normalized() * 12.46
        tip.x, tip.y = horizontal.x + .18, horizontal.y + .26
    arc = UP * span * rng.uniform(-.12, .055) + cross * span * rng.uniform(-.10, .10)
    start = center + cross * azimuth * radius * .23
    return Axis.make(name, order,
                     [(*start, radius0),
                      (*(center.lerp(tip, .38) + arc), radius0 * .65),
                      (*(center.lerp(tip, .74) + arc * .65), radius0 * .38),
                      (*tip, max(.00065, radius0 * .11))],
                     parent.base, parent.phase)


def crown_axes(profile, primary, rng):
    counts = profile["crown"]
    for sector, bough in enumerate(primary):
        start = .85 if sector == 0 else .24 if sector <= 4 else .21
        count = rng.randint(*counts["laterals"])
        wood, shoots = [], []
        radius_multiplier = .89 if sector == 0 else .98 if sector == 8 else 1
        for index in range(count):
            f = start + (.99 - start) * (index + rng.uniform(.24, .85)) / count
            side = (-1) ** index * rng.uniform(.79, 1.19)
            size = (2.52 + 1.62 * (1 - f)) * radius_multiplier
            if index == count - 1:
                size *= .87
            lateral = distal_axis(bough, f, side, size, rng.uniform(.31, .46), 2,
                                  f"{bough.name}_{index:02d}", rng, (-.10, 1.15))
            wood.append(lateral)
            forks = rng.randint(*counts["forks"])
            for n in range(forks):
                fork = distal_axis(lateral, .22 + .76 * (n + rng.uniform(.28, .76)) / forks,
                                   (-1) ** n * rng.uniform(.70, 1.25), rng.uniform(1.21, 1.99) * radius_multiplier,
                                   rng.uniform(.27, .46), 3, f"{lateral.name}_{n:02d}", rng, (-.13, .83))
                wood.append(fork)
                terminals = rng.randint(*counts["shoots"])
                for k in range(terminals):
                    shoot = distal_axis(fork, .22 + .77 * (k + rng.uniform(.32, .74)) / terminals, (-1) ** k,
                                        rng.uniform(.42, .83), rng.uniform(.37, .63), 4,
                                        f"{fork.name}_{k:02d}", rng, (-.40, 1.05))
                    shoot.radii = [max(.0011, min(.023, r)) for r in shoot.radii]
                    shoots.append(shoot)
        yield bough, wood, shoots


def make_guides(owner, primary, roots):
    def curve(name, coordinates, parent, order, phase, age, flex):
        path = bpy.data.curves.new(name, "CURVE")
        path.dimensions = "3D"
        path.bevel_depth = .017 if order < 2 else .005
        line = path.splines.new("POLY")
        line.points.add(len(coordinates) - 1)
        for point, (x, y, z, r) in zip(line.points, coordinates):
            point.co = (x, y, z, 1)
            point.radius = r
        obj = bpy.data.objects.new(path.name, path)
        owner.objects.link(obj)
        obj["parent_axis"] = parent
        obj["order"] = order
        obj["phase"] = phase
        obj["age_class"] = age
        obj["flex"] = flex
        return obj

    for axis in primary:
        curve("Guide_" + axis.name, axis.guides, "Trunk" if axis.order else "", axis.order, axis.phase, "mature", .14 if axis.order else 0.)
    for name, spec in roots.items():
        points = []
        for row in spec["section"]:
            p, _, top, width, _ = root_section(spec, row[0])
            points.append((p.x, p.y, top, width))
        curve("Guide_Root_" + name, points, "Trunk", 0, 0., "mature", 0.)
    return curve


def fit_art_directed_guides(profile, path):
    """Read edited scaffold and crest polylines from an earlier editable source."""
    names = ["Guide_Trunk", *("Guide_" + name for name in profile["boughs"]),
             *("Guide_Root_" + name for name in profile["roots"])]
    with bpy.data.libraries.load(str(path.resolve()), link=False) as (available, loaded):
        if any(name not in available.objects for name in names):
            raise ValueError("The source file lacks required Kapok guide curves")
        loaded.objects = names
    guides = dict(zip(names, loaded.objects))

    def points(name):
        obj = guides[name]
        return [(*tuple((obj.matrix_world @ point.co).xyz), point.radius)
                for point in obj.data.splines[0].points]

    profile["stem"] = points("Guide_Trunk")
    for name in profile["boughs"]:
        profile["boughs"][name] = points("Guide_" + name)
    for name, spec in profile["roots"].items():
        guides_for_root = points("Guide_Root_" + name)
        if len(guides_for_root) != len(spec["section"]):
            raise ValueError(f"Keep the number of crest guides for {name} to retain buried depths")
        angle = math.radians(spec["angle"])
        forward, across = Vector((math.cos(angle), math.sin(angle))), Vector((-math.sin(angle), math.cos(angle)))
        spec["section"] = [[Vector((x, y)).dot(forward), z, w, base[3], Vector((x, y)).dot(across)]
                           for (x, y, z, w), base in zip(guides_for_root, spec["section"])]
        if any(b[0] <= a[0] for a, b in zip(spec["section"], spec["section"][1:])):
            raise ValueError(f"Crest guides must remain in order along {name}")
    for obj in guides.values():
        bpy.data.objects.remove(obj, do_unlink=True)


def sculpt_furrows(obj):
    """Localized folds and narrow lenticel wounds in the HD bole and fans."""
    from mathutils.noise import noise_vector

    mesh = obj.data
    coords = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    normals = np.empty_like(coords)
    mesh.vertices.foreach_get("co", coords)
    mesh.vertices.foreach_get("normal", normals)
    points, directions = coords.reshape(-1, 3), normals.reshape(-1, 3)
    for i in np.flatnonzero((points[:, 2] > -.08) & (points[:, 2] < 9)):
        p = Vector(points[i])
        aspect = Vector((p.x * 10.7, p.y * 10.7, p.z * 2.1))
        n = noise_vector(aspect, noise_basis="PERLIN_ORIGINAL")
        crease = math.sin(14 * p.y + 15 * p.x + 1.3 * p.z + 2.3 * n.x)
        basal = max(0, 1 - p.z / 9)
        amount = (.0087 * n.y - .0094 * min(0, crease)**6 * (n.z + 1)) * basal
        points[i] += directions[i] * amount
    mesh.vertices.foreach_set("co", coords)
    mesh.update()


def rig_for(primary, collection):
    armature = bpy.data.armatures.new("Kapok Hierarchical Wind")
    armature.display_type = "STICK"
    rig = bpy.data.objects.new("KapokWindRig", armature)
    collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    rest = armature.edit_bones.new("Wind_Anchored")
    rest.head, rest.tail = (0, 0, 0), (0, 0, 2)
    for index, axis in enumerate(primary):
        start = .79 if index == 0 else .04
        split = .92 if index == 0 else .59
        head, direction, _ = axis.at(start)
        bone = armature.edit_bones.new("Wind_Bough_" + axis.name)
        bone.head, bone.tail, bone.parent = head, head + direction, rest
        tip, direction, _ = axis.at(split)
        spray = armature.edit_bones.new("Wind_Spray_" + axis.name)
        spray.head, spray.tail, spray.parent = tip, tip + .67 * direction, bone
        flutter = armature.edit_bones.new("Wind_Leaf_" + axis.name)
        flutter.head, flutter.tail, flutter.parent = tip, tip + .33 * direction, spray
    bpy.ops.object.mode_set(mode="OBJECT")
    return rig


def skin(obj, rig, primary, sector=None, foliage=False):
    mesh = obj.data
    coordinates = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", coordinates)
    coordinates = coordinates.reshape(-1, 3)
    wind = np.empty(len(mesh.vertices) * 4, dtype=np.float32)
    mesh.color_attributes["Wind"].data.foreach_get("color", wind)
    wind = wind.reshape(-1, 4)
    anchored = np.full(len(mesh.vertices), 24, dtype=np.int32)
    if sector is None:
        labels = np.rint(wind[:, 2] * len(primary)).astype(np.int32)
        # The trunk is rigid through most of its bole. Roots share phase 0 and z < 5.
        indices_for_sector = [np.flatnonzero((labels == i) & (coordinates[:, 2] > 22)) for i in range(len(primary))]
    else:
        indices_for_sector = [np.arange(len(mesh.vertices)) if i == sector else np.array([], dtype=np.int32)
                              for i in range(len(primary))]

    def group(name, indices, weights):
        vertex_group = obj.vertex_groups.new(name=name)
        for value in np.unique(weights):
            if value:
                vertex_group.add(indices[weights == value].tolist(), value / 24., "REPLACE")

    for index, (axis, indices) in enumerate(zip(primary, indices_for_sector)):
        if not len(indices):
            continue
        h, _, _ = axis.at(.79 if index == 0 else .04)
        tip, _, _ = axis.at(1.)
        direction = np.asarray(tip - h)
        length = float(np.linalg.norm(direction))
        s = (coordinates[indices] - np.asarray(h)) @ direction / length**2
        ease = lambda x: (t := np.clip(x, 0, 1))**2 * (3 - 2*t)
        bend = ease((s - (.02 if index == 0 else .052)) / .36)
        sway = ease((s - .46) / .46)
        ripple = np.rint(4 * wind[indices, 3]).astype(np.int32) if foliage else np.zeros(len(indices), np.int32)
        all_flex = np.maximum(ripple, np.rint(24 * bend).astype(np.int32))
        spray_flex = np.rint((all_flex - ripple) * sway).astype(np.int32)
        anchored[indices] -= all_flex
        group("Wind_Bough_" + axis.name, indices, all_flex - ripple - spray_flex)
        group("Wind_Spray_" + axis.name, indices, spray_flex)
        if foliage:
            group("Wind_Leaf_" + axis.name, indices, ripple)
    group("Wind_Anchored", np.arange(len(mesh.vertices)), anchored)
    mod = obj.modifiers.new("Hierarchical wind", "ARMATURE")
    mod.object = rig
    obj.parent = rig


def wood_levels(solid, owner, ratios):
    return [copy_mesh(solid, f"Kapok_LOD{i}_FusedWood", owner, ratio) for i, (owner, ratio) in enumerate(zip(owner, ratios))]
