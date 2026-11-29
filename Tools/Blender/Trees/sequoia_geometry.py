"""Species-specific axis layout, fibre-aligned wood and shallow rooting for giant sequoia."""

import math
import random

import bpy
import numpy as np
from mathutils import Vector
from mathutils.geometry import barycentric_transform

from beech_growth import BeechMesh, project_axial
from oak_geometry import Axis, UP, apply, copy_mesh, frame


def clamp(value, low=0.0, high=1.0):
    return max(low, min(high, value))


def ease(value):
    value = clamp(value)
    return value * value * (3.0 - 2.0 * value)


def ground_height(x, y, station):
    if station == "Flat":
        return 0.0
    if station == "Slope":
        return 0.16 * x - 0.072 * y + 0.19 * math.sin(0.61 * x) * math.sin(0.49 * y)
    # Granite-derived litter on uneven mineral soil, with a shallow scour beside the fan.
    diagonal = 0.034 * x + 0.043 * y
    relief = 0.13 * math.sin(0.66 * x) * math.cos(0.67 * y)
    scour = 0.25 * math.exp(-((x + 4.28) / 1.35) ** 2 - ((y + 2.21) / 0.82) ** 2)
    return diagonal + relief - scour


def root_axes(profile, station="Flat"):
    result = []
    for index, (name, guides) in enumerate(profile["roots"].items()):
        points = []
        for x, y, z, r in guides:
            exposed = ease((math.hypot(x, y) - 2.3) / 3.2)
            points.append((x, y, z + exposed * ground_height(x, y, station), r))
        result.append(Axis.make("Root_" + name, 1, points, phase=index * 0.3927, root=True))
    return result


def limbs(profile, stem):
    result = []
    for index, (name, z, azimuth, reach, rise, sag, radius, sweep, living) in enumerate(profile["limbs"]):
        azimuth = math.radians(azimuth)
        outward = Vector((math.cos(azimuth), math.sin(azimuth), 0))
        side = UP.cross(outward)
        origin, _, width = min(zip(stem.points, stem.lengths, stem.radii), key=lambda sample: abs(sample[0].z - z))
        origin = Vector((origin.x, origin.y, z))
        base = origin + outward * (width * 0.36)
        shoulder = origin + outward * (width * 0.93) + UP * (0.14 if living else -0.12)
        heel = min(0.50, (width * 0.51 + 0.40) / reach)
        tip = origin + outward * reach + side * sweep + UP * rise
        end_radius = max(0.006, radius * (0.034 if living else 0.28))
        guides = [(*base, radius * 1.22), (*shoulder, radius),
                  (*(origin + outward * reach * 0.44 + side * sweep * 0.18 + UP * sag), radius * (0.71 + heel * 0.13)),
                  (*(origin + outward * reach * 0.79 + side * sweep * 0.71 + UP * (sag * 0.37 + rise * 0.38)), radius * 0.32),
                  (*tip, end_radius)]
        if reach < 2.1:
            guides = [guides[0], guides[2], guides[3], guides[-1]]
        result.append(Axis.make(name, 1, guides, base, (index * 0.618034) % 1.0, dead=not living))
    return result


def grow(profile):
    """Lay out every attachment once. LODs select descendants of these same axes."""
    rng = random.Random(profile["seed"])
    stem = Axis.make("Leader", 0, profile["trunk"], (0, 0, 0))
    boughs = limbs(profile, stem)
    parent_by_name = {axis.name: stem.name for axis in boughs}
    primary_index = {axis.name: i for i, axis in enumerate(boughs, 1)}
    layers = {2: [], 3: [], 4: []}
    parents = boughs
    for order in layers:
        for parent in parents:
            extent = parent.lengths[-1]
            if parent.dead:
                count = rng.randint(3, 5) if order == 2 else 0
            elif order == 2:
                count = max(4, round(2.8 + 1.02 * extent + rng.uniform(-1.4, 1.3)))
            elif order == 3:
                count = max(3, round(3.9 + extent * 1.1 + rng.uniform(-1.7, 1.3)))
            else:
                count = rng.randint(4, 7)
            side_sign = rng.choice((-1, 1))
            start = (0.24 if parent.points[0].z > 38 else 0.34) if order == 2 else 0.19
            for index in range(count):
                f = start + (0.988 - start) * ((index + rng.uniform(0.13, 0.96)) / count) ** 0.87
                p, tangent, r = parent.at(f)
                fore = Vector((tangent.x, tangent.y, 0))
                if fore.length < 0.04:
                    fore = Vector((math.cos(parent.phase * math.tau), math.sin(parent.phase * math.tau), 0))
                fore.normalize()
                side = UP.cross(fore) * (side_sign if index % 2 else -side_sign)
                pointing = fore * rng.uniform(0.25, 0.86) + side * rng.uniform(0.47, 1.07)
                rise = rng.uniform(-0.34, 0.59) + tangent.z * rng.uniform(0.27, 0.54)
                pointing = (pointing + UP * rise).normalized()
                length = rng.uniform(*{2: (1.40, 3.55), 3: (0.63, 1.72), 4: (0.24, 0.77)}[order])
                length *= (1.22 - 0.58 * f) * clamp(extent / (2.65 if order == 2 else 1.45), 0.45, 1.06)
                if order == 2 and (index == 2 or index == 4) and p.z < 59.0 and not parent.dead:
                    length *= rng.uniform(1.07, 1.44)
                if parent.dead:
                    length *= 0.56
                tip = p + pointing * length
                horizontal = Vector((tip.x - 0.32, tip.y - 0.21, 0))
                crown_radius = min(profile["crown_target_m"] * 0.51, 3.0 + (65 - tip.z) * 0.74)
                if horizontal.length > crown_radius:
                    tip -= horizontal.normalized() * (horizontal.length - crown_radius) * 0.71
                tip.z = min(tip.z, profile["height_m"] - 0.10)
                curl = side * length * rng.uniform(-0.14, 0.1)
                belly = UP * length * rng.uniform(-0.19, -0.055)
                r0 = max(0.0011, r * rng.uniform(0.29, 0.52))
                controls = [(*p, r0),
                            (*(p.lerp(tip, 0.35) + curl + belly), r0 * 0.71),
                            (*(p.lerp(tip, 0.72) + curl * 0.60 + belly * 0.43), r0 * 0.35),
                            (*tip, max(0.00049, r0 * (0.18 if parent.dead else 0.074)))]
                name = f"{parent.name}.{index:02d}"
                axis = Axis.make(name, order, controls, parent.base,
                                 (parent.phase * 0.82 + rng.random() * 0.18) % 1.0, dead=parent.dead)
                layers[order].append(axis)
                parent_by_name[name] = parent.name
        parents = layers[order]
    return stem, boughs, layers, parent_by_name, primary_index


def fibre_radius(angle, distance, height, axis, detail):
    phase = axis.phase * math.tau
    basal = math.exp(-max(0.0, height) / 2.3) if axis.order == 0 else 0.0
    flow = angle + 0.039 * math.sin(distance * 0.61 + phase) + 0.052 * math.sin(3.0 * angle + distance * 0.26 + phase)
    lobes = 0.028 * math.sin(3 * flow + 0.6 + phase) + 0.023 * math.cos(5 * flow - distance * 0.13)
    lobes += basal * (0.080 * math.sin(6 * flow + 0.42) + 0.037 * math.cos(9 * flow - 0.73))
    if not detail:
        return 1 + lobes
    grains = 39 if axis.order == 0 else (17 if axis.root else 13)
    crooked = flow + 0.031 * math.sin(angle * 7 - distance * 0.39) + 0.009 * math.sin(angle * 17 + distance * 1.81)
    broad = math.sin(grains * crooked + phase + 0.51 * math.sin(distance * 0.73 + angle * 11))
    fissure = (0.5 + 0.5 * broad) ** (5.5 + 2.6 * math.sin(6 * angle + distance * 0.31))
    secondary = (0.5 + 0.5 * math.sin((grains + 23) * crooked - 1.26 + distance * 0.71)) ** 8
    cleft_depth = 0.040 + 0.017 * math.sin(angle * 13 + distance * 0.52) + 0.015 * basal
    cord = 0.009 * math.sin((grains + 11) * crooked - distance * 0.62) * math.cos(distance * 3.6 + angle * 9)
    return 1 + lobes + detail * (0.009 * broad - fissure * cleft_depth - secondary * 0.012 + cord)


def wind(point, axis, flutter=0):
    if axis.root:
        return (0, 0, 0, 0)
    return (ease((point.z - 8.0) / 57.0), min(0.91, 0.185 * axis.order), axis.phase, flutter)


def wood_uv(axis, tile):
    # Integer circumference keeps the seam periodic while preserving metre-based density.
    mean_radius = axis.radii[min(len(axis.radii) - 1, int(len(axis.radii) * 0.28))]
    circumference = max(1, round(math.tau * mean_radius / tile[0]))
    return circumference, axis.phase * 0.714, axis.phase * 0.391


def sweep(data, axis, family, tile, sides, pitch, detail=1.0, cap_material=None):
    first = len(data.vertices)
    length = axis.lengths[-1]
    count = max(2, math.ceil(length / pitch))
    reference, shift_u, shift_v = wood_uv(axis, tile)
    right = None
    for row in range(count + 1):
        fraction = row / count
        p, tangent, radius = axis.at(fraction)
        right = frame(tangent)[0] if right is None else (right - tangent * right.dot(tangent)).normalized()
        transverse = tangent.cross(right)
        distance = fraction * length
        for side in range(sides):
            theta = side * math.tau / sides
            lateral = math.sin(theta) * (0.73 + 0.12 * math.sin(distance * 0.94)) if axis.root else math.sin(theta)
            section = right * math.cos(theta) + transverse * lateral
            size = radius * fibre_radius(theta, distance, p.z, axis, detail)
            vertex = p + section * size
            if cap_material is not None and fraction >= 0.75:
                fracture = (0.20 * math.sin(theta * 3 + 0.40) + 0.093 * math.sin(theta * 11 - 0.32))
                fracture *= min(1.0, length / 0.56) * ease((fraction - 0.75) / 0.25)
                vertex += tangent * fracture
            data.vertices.append(vertex)
            data.colors.append(wind(vertex, axis))
    for row in range(count):
        ring = first + row * sides
        v = shift_v + row * length / count / tile[1]
        v_next = v + length / count / tile[1]
        for side in range(sides):
            following = (side + 1) % sides
            u = shift_u + side * reference / sides
            u_next = u + reference / sides
            data.face((ring + side, ring + following, ring + sides + following, ring + sides + side),
                      ((u, v), (u_next, v), (u_next, v_next), (u, v_next)))
    for tip in (False, True):
        ring = first + (count * sides if tip else 0)
        cap = len(data.vertices)
        p, direction, _ = axis.at(1 if tip else 0)
        if tip and cap_material is not None:
            p -= direction * min(0.078, length * 0.15)
        data.vertices.append(p)
        data.colors.append(data.colors[ring])
        for side in range(sides):
            following = (side + 1) % sides
            a, b = (side, following) if tip else (following, side)
            def uv(index):
                angle = index * math.tau / sides
                return (0.5 + 0.475 * math.cos(angle), 0.5 + 0.475 * math.sin(angle))
            data.face((cap, ring + a, ring + b), ((0.5, 0.5), uv(a), uv(b)),
                      cap_material if tip and cap_material is not None else 0)
    data.families.extend([family] * (len(data.vertices) - first))


def fused_wood(profile, stem, boughs, roots, owner, bark):
    """Voxel union of primary axes, then transfer bark UV and skin family from the sweeps."""
    surface = BeechMesh()
    sweep(surface, stem, 0, profile["bark_tile_m"], 304, 0.090)
    for index, axis in enumerate(boughs, 1):
        sweep(surface, axis, index, profile["bark_tile_m"], 54, 0.115)
    for axis in roots:
        sweep(surface, axis, -1, profile["bark_tile_m"], 68, 0.075)
    raw = surface.object("Sequoia_AxialUVSource", [bark], owner)
    wood = copy_mesh(raw, "Sequoia_ContinuousWood", owner, 1)
    remesh = wood.modifiers.new("Unite buttresses, root forks and branch sockets", "REMESH")
    remesh.mode = "VOXEL"
    remesh.voxel_size = profile["collar_voxel_m"]
    remesh.use_smooth_shade = True
    apply(wood, remesh)
    smooth = wood.modifiers.new("Soften fused junctions and keep the long furrows", "SMOOTH")
    smooth.factor = 0.79
    smooth.iterations = 3
    apply(wood, smooth)
    project_axial(raw.data, wood.data, surface.families)
    # Longitudinal ridges already shape the mesh. This source stays editable for fibre sculpting.
    raw.hide_render = True
    raw.hide_set(True)
    return wood, raw


def environment_uv(mesh):
    layout = mesh.uv_layers.get("EnvironmentUV") or mesh.uv_layers.new(name="EnvironmentUV")
    points = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    normals = np.empty_like(points)
    loops = np.empty(len(mesh.loops), dtype=np.int32)
    mesh.vertices.foreach_get("co", points)
    mesh.vertices.foreach_get("normal", normals)
    mesh.loops.foreach_get("vertex_index", loops)
    xyz = points.reshape(-1, 3)[loops]
    nz = normals.reshape(-1, 3)[loops, 2]
    altitude = np.clip((xyz[:, 2] - 25.0) / 21.0, 0.0, 1.0)
    snow = np.clip((nz - 0.26) / 0.68, 0.0, 1.0) * altitude
    exposed = np.clip((nz + 0.32) * 0.68, 0.08, 1)
    layout.uv.foreach_set("vector", np.column_stack((snow, exposed)).astype(np.float32).ravel())


def bark_lamellae(base, owner, bark, seed):
    """Irregular paper-thin layers lift from the actual lower trunk and follow its source UVs."""
    rng = random.Random(seed + 781)
    data = BeechMesh()
    mesh = base.data
    texture = mesh.uv_layers["SurfaceUV"].uv
    for fragment in range(1220):
        theta = rng.uniform(0.0, math.tau)
        z0 = 0.32 + rng.random() ** 1.36 * 12.1
        span = rng.uniform(0.10, 0.69) * (1.32 if fragment % 9 == 0 else 1.0)
        breadth = rng.uniform(0.025, 0.099)
        lift = rng.uniform(0.003, 0.034)
        finish = rng.uniform(-0.062, 0.045)
        positions, coordinates = [], []
        for segment in range(7):
            f = segment / 6
            middle = theta + math.sin(f * 8 + fragment) * breadth * 0.19 + finish * f
            width = breadth * (0.08 + 0.92 * math.sin(f * math.pi) ** 0.73) * rng.uniform(0.64,1.16) / 2.45
            for edge in range(4):
                g = edge / 3
                angle = middle + (g * 2 - 1) * width
                radial = Vector((math.cos(angle), math.sin(angle), 0))
                z = z0 + span * f + (g - 0.5) * span * 0.07
                hit, p, normal, polygon = base.ray_cast(radial * 7 + UP * z, -radial, distance=8)
                if not hit:
                    continue
                profile = math.sin(math.pi * f) ** 0.62 * (0.16 + 0.76 * math.sin(math.pi * g) ** 0.83)
                edge_drop = 0.0030 + (0.0062 if segment in (0, 6) else 0)
                surface = mesh.polygons[polygon]
                triangle = tuple(surface.loop_indices)[:3]
                a, b, c = (mesh.vertices[mesh.loops[i].vertex_index].co for i in triangle)
                uv = [Vector((*texture[i].vector, 0)) for i in triangle]
                if (b - a).cross(c - a).length_squared < 1e-12:
                    texel = uv[0].xy
                else:
                    texel = barycentric_transform(p, a, b, c, *uv).xy
                positions.append(p + normal * (lift * profile - edge_drop))
                coordinates.append(texel)
        if len(positions) != 28:
            continue
        start = len(data.vertices)
        data.vertices.extend(positions)
        data.families.extend([0] * len(positions))
        data.colors.extend([(0, 0, 0, 0)] * len(positions))
        for row in range(6):
            for column in range(3):
                i = row * 4 + column
                face = (i, i+1, i+5, i+4)
                origin = coordinates[i]
                uvs = []
                for j in face:
                    uv = coordinates[j] - origin
                    uvs.append((origin.x + uv.x - round(uv.x), origin.y + uv.y - round(uv.y)))
                data.face(tuple(start + j for j in face), tuple(uvs))
    return data.object("Sequoia_LOD0_BarkFibres", [bark], owner)
