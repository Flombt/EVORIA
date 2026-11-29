"""Artist-directed architecture, swept bark and welded structural junctions."""

import math
import random
import zlib

import bpy
from mathutils import Vector

from beech_growth import project_axial
from oak_geometry import Axis, MeshData, UP, apply, copy_mesh, frame


def rng_for(seed, name):
    return random.Random(seed ^ zlib.crc32(name.encode("utf-8")))


def smooth_axis(name, order, guides, phase=0.0, root=False):
    axis = Axis.make(name, order, guides, phase=phase, root=root)
    spans = [(Vector(b[:3]) - Vector(a[:3])).length for a, b in zip(guides, guides[1:])]
    secants = [(b[3] - a[3]) / length for a, b, length in zip(guides, guides[1:], spans)]
    slopes = [secants[0]]
    for before, after, h0, h1 in zip(secants, secants[1:], spans, spans[1:]):
        a, b = 2 * h1 + h0, h1 + 2 * h0
        slopes.append((a + b) / (a / before + b / after) if before * after > 0 else 0.0)
    slopes.append(secants[-1])
    radius = []
    for i, length in enumerate(spans):
        count = max(2, math.ceil(length / (0.12 if order < 2 else 0.34)))
        for row in range(count):
            t = row / count
            radius.append((1 + 2 * t) * (1 - t)**2 * guides[i][3]
                          + t * (1 - t)**2 * length * slopes[i]
                          + t*t * (3 - 2*t) * guides[i + 1][3]
                          + t*t * (t - 1) * length * slopes[i + 1])
    axis.radii = radius + [guides[-1][3]]
    return axis


def architecture(profile):
    stem = smooth_axis("Stem", 0, profile["stem"])
    stem.parent_name = ""
    axes = {stem.name: stem}
    structural = [stem]
    roots = []
    for record in profile["limbs"] + profile["roots"]:
        parent = axes[record["parent"]]
        is_root = record["name"].startswith("Root_")
        phase = rng_for(profile["seed"], record["name"]).random()
        axis = smooth_axis(record["name"], parent.order + 1, record["points"], phase=phase, root=is_root)
        axis.parent_name = parent.name
        axes[axis.name] = axis
        (roots if is_root else structural).append(axis)

    levels = {}
    for order, count, size, start in [
        (2, (3, 5), (1.45, 3.45), 0.33),
        (3, (3, 5), (0.91, 2.20), 0.32),
        (4, (2, 4), (0.42, 1.04), 0.33),
        (5, (2, 3), (0.20, 0.60), 0.45),
    ]:
        parents = [a for a in structural if a.order == order - 1] + levels.get(order - 1, [])
        if order == 2:
            parents = [stem] + parents
        levels[order] = []
        for parent in parents:
            rng = rng_for(profile["seed"], parent.name + str(order))
            n = rng.randint(*count)
            if parent == stem:
                n = 3
            base_angle = rng.uniform(0, math.tau)
            for idx in range(n):
                first = 0.61 if parent == stem else start
                f = first + (0.98 - first) * (idx + rng.uniform(0.25, 0.82)) / n
                p, heading, radius = parent.at(f)
                u, v = frame(heading)
                angle = base_angle + idx * 2.399963 + rng.uniform(-0.5, 0.5)
                side = u * math.cos(angle) + v * math.sin(angle)
                horizontal = Vector((p.x, p.y - 0.10, 0)).normalized()
                fall = rng.uniform(-0.05, 0.64) if order <= 3 else rng.uniform(-0.27, 0.50)
                sweep = (heading * rng.uniform(0.47, 0.95) + side * rng.uniform(0.70, 1.23)
                         + horizontal * 0.27 + UP * fall).normalized()
                length = rng.uniform(*size) * (1.12 - 0.32 * f)
                if parent == stem:
                    length *= 1.15
                end = p + sweep * length
                crown_r = math.hypot(end.x / 9.32, (end.y - 0.20) / 8.25)
                if crown_r > 1:
                    end.x /= crown_r
                    end.y = 0.20 + (end.y - 0.20) / crown_r
                end.z = min(end.z, 17.85 - 1.8 * min(crown_r, 1.0) ** 3)
                if (end - p).length < length * 0.42:
                    end = p + (side * 0.74 + UP * 0.25) * length * 0.68
                    end.z = min(end.z, 17.77)
                bend = heading.cross(sweep).normalized() * length * rng.uniform(-0.21, 0.21)
                heel = min(radius * 0.52, length * 0.185)
                base = p + side * min(radius * 0.59, radius - heel * 0.60)
                inner = p.lerp(end, 0.30) - bend * 0.47
                outer = p.lerp(end, 0.69) + bend + UP * length * rng.uniform(-0.12, 0.10)
                tip = max(0.0012, min(heel * 0.19, 0.027 / (order - 1.4)))
                guides = [(*base, heel), (*inner, heel * 0.61),
                          (*outer, max(tip * 1.35, heel * 0.33)), (*end, tip)]
                name = f"{parent.name}_{order}{idx}"
                axis = smooth_axis(name, order, guides, phase=(0.72 * parent.phase + 0.28 * rng.random()))
                axis.parent_name = parent.name
                levels[order].append(axis)
    return structural, roots, levels


def wind(point, axis, flutter=0):
    if axis.root:
        return (0.0, 0.0, 0.0, 0.0)
    return (min(1.0, max(0.0, point.z / 18.0)) ** 1.65,
            min(0.96, 0.15 * axis.order), axis.phase, flutter)


def radial_profile(angle, point, radius, distance, axis, scars):
    phase = axis.phase * math.tau
    z = point.z
    if axis.name == "Stem":
        theta = angle + 0.11 * math.sin(0.64 * z) + 0.018 * z
        height = max(0, z)
        buttress = math.exp(-height / 1.66)
        lobes = (0.037 * math.sin(3 * theta + 0.9 + 0.09 * z)
                 + 0.029 * math.cos(5 * theta - 0.26 * z)
                 + 0.012 * math.sin(11 * theta + 0.28 * z)
                 + buttress * (0.052 * math.cos(6 * theta + 0.18)
                                + 0.046 * math.sin(4 * theta - 0.8)))
        fine = 0.023 * math.sin(21 * theta + math.sin(z * 0.96) * 1.8) * (0.44 + 0.56 * buttress)
        fine += 0.012 * math.sin(35 * theta - z * 0.91 + 0.80 * math.cos(0.54 * z + theta))
        for scar in scars:
            dz = z - scar["z"]
            dtheta = math.remainder(theta - scar["azimuth"], math.tau)
            side = (dtheta * radius - scar["lean"] * dz + 0.028 * math.sin(17 * dz)) / scar["width"]
            ring = math.hypot(side, dz / scar["length"])
            fine += scar["depth"] * (0.31 * math.exp(-((ring - 1.0) / 0.28) ** 2)
                                    - math.exp(-2.65 * ring * ring))
        return radius * (1.0 + lobes) + fine * min(1.0, radius / 0.75)
    return radius * (1 + 0.088 * math.cos(2 * angle + 0.45 * distance + phase)
                     + 0.041 * math.sin(3 * angle - distance * 0.55 + phase)
                     + 0.027 * math.cos(7 * angle + math.sin(0.69 * distance) * 1.6 + phase))


def sweep(data, axis, sides, scars=(), step=1, families=None, family=0, start=0):
    rows = list(range(start, len(axis.points) - 1, step)) + [len(axis.points) - 1]
    origin = len(data.vertices)
    width = max(1, round(math.tau * axis.radii[max(0, len(axis.radii) // 3)] / 2.24))
    shift = axis.phase % 1
    previous = None
    for row in range(start):
        tangent = (axis.points[row + 1] - axis.points[max(row - 1, 0)]).normalized()
        previous = frame(tangent)[0] if previous is None else (previous - tangent * previous.dot(tangent)).normalized()
    for row in rows:
        p = axis.points[row]
        t = (axis.points[min(row + 1, len(axis.points) - 1)] - axis.points[max(row - 1, 0)]).normalized()
        right = frame(t)[0] if previous is None else (previous - t * previous.dot(t)).normalized()
        up = t.cross(right)
        previous = right
        s = axis.lengths[row]
        for j in range(sides):
            angle = math.tau * j / sides
            radial = right * math.cos(angle) + up * math.sin(angle)
            azimuth = math.atan2(radial.y, radial.x) if axis.name == "Stem" else angle
            value = radial_profile(azimuth, p, axis.radii[row], s, axis, scars)
            vertex = p + radial * value
            if axis.root:
                vertex.z = p.z + (vertex.z - p.z) * (0.57 + 0.07 * math.sin(s * 1.18))
            data.vertices.append(vertex)
            data.colors.append(wind(vertex, axis))
    for i in range(len(rows) - 1):
        a = origin + i * sides
        v0 = shift + axis.lengths[rows[i]] / 2.24
        v1 = shift + axis.lengths[rows[i + 1]] / 2.24
        for j in range(sides):
            k = (j + 1) % sides
            u0, u1 = shift + width * j / sides, shift + width * (j + 1) / sides
            data.face((a + j, a + k, a + sides + k, a + sides + j),
                      ((u0, v0), (u1, v0), (u1, v1), (u0, v1)))
    for i, tip in ((0, False), (len(rows) - 1, True)):
        center = len(data.vertices)
        point = axis.points[rows[-1 if tip else 0]]
        data.vertices.append(point)
        data.colors.append(wind(point, axis))
        a = origin + i * sides
        for j in range(sides):
            k = (j + 1) % sides
            order = (j, k) if tip else (k, j)
            circle = tuple((0.5 + 0.44 * math.cos(math.tau * q / sides),
                            0.5 + 0.44 * math.sin(math.tau * q / sides)) for q in order)
            data.face((center, *(a + q for q in order)), ((0.5, 0.5), *circle))
    if families is not None:
        families.extend([family] * (len(data.vertices) - origin))


def guide_collection(axes, collection):
    objects = {}
    for axis in axes:
        curve = bpy.data.curves.new(axis.name, "CURVE")
        curve.dimensions = "3D"
        curve.resolution_u = 12
        spline = curve.splines.new("BEZIER")
        spline.bezier_points.add(len(axis.guides) - 1)
        for handle, point in zip(spline.bezier_points, axis.guides):
            handle.co = point[:3]
            handle.radius = point[3]
            handle.handle_left_type = handle.handle_right_type = "AUTO"
        obj = bpy.data.objects.new("Guide_" + axis.name, curve)
        collection.objects.link(obj)
        obj["axis"] = axis.name
        obj["parent_axis"] = axis.parent_name
        obj["branch_order"] = axis.order
        obj["local_phase"] = axis.phase
        obj["root"] = axis.root
        obj["relative_age"] = 1.0 / (1.0 + 0.62 * axis.order)
        obj["flexibility"] = 0.0 if axis.root else min(0.96, 0.15 * axis.order)
        obj["initial_tangent"] = tuple((axis.points[1] - axis.points[0]).normalized())
        objects[axis.name] = obj
    return objects


def joined_wood(axes, profile, material, owner):
    data = MeshData()
    families = []
    for i, axis in enumerate(axes):
        sides = 112 if axis.name == "Stem" else 36 if not axis.root else 24
        sweep(data, axis, sides, profile["scars"], families=families, family=i)
    raw = data.object("Baobab wood projection", [material], owner)
    master = copy_mesh(raw, "Baobab_Wood_Master", owner, 1.0)
    voxel = master.modifiers.new("Weld structural forks and root collar", "REMESH")
    voxel.mode = "VOXEL"
    voxel.voxel_size = 0.048
    voxel.use_smooth_shade = True
    apply(master, voxel)
    smooth = master.modifiers.new("Blend welds while preserving fold geometry", "SMOOTH")
    smooth.factor = 0.62
    smooth.iterations = 3
    apply(master, smooth)
    project_axial(raw.data, master.data, families)
    source_mesh = raw.data
    bpy.data.objects.remove(raw, do_unlink=True)
    bpy.data.meshes.remove(source_mesh)
    return master


def make_lod_wood(fused_axes, levels, master, profile, material, groups, rig):
    fused_names = [axis.name for axis in fused_axes]
    for lod, (ratio, max_order, sides, step) in enumerate([
        (0.76, 5, 9, 1), (0.25, 5, 6, 2), (0.077, 5, 5, 2),
    ]):
        group = groups[lod]
        core = copy_mesh(master, f"Baobab_Wood_LOD{lod}", group, ratio)
        ids = core.data.attributes["BranchIndex"].data
        rig.bind(core, (fused_names[item.value] for item in ids))
        axes = MeshData()
        names = []
        for axis in fused_axes:
            # Keep the angular frame and texture coordinates continuous across the weld.
            if not axis.root:
                end = len(axis.radii) - 1
                cutoff = next((i for i, r in enumerate(axis.radii) if r < 0.086), end)
                sweep(axes, axis, max(8, sides), profile["scars"], step=step, start=max(0, cutoff - 2),
                      families=names, family=axis.name)
        for order in range(2, max_order + 1):
            for axis in levels[order]:
                if axis.name in fused_names or (order == 5 and lod == 2 and axis.phase > 0.60):
                    continue
                sweep(axes, axis, max(sides, 11 - order) if lod == 0 else sides, step=step,
                      families=names, family=axis.name)
        obj = axes.object(f"Baobab_Branches_LOD{lod}", [material], group)
        rig.bind(obj, iter(names))
