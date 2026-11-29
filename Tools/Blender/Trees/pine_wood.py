"""Tapered wood, sculpted bark relief and fused root interfaces for the Scots pine."""

import math

import bpy
from mathutils import Vector

from beech_growth import attach_families, bind
from oak_geometry import MeshData, apply, frame


def bark_uv(axis, angle, point, distance):
    u = angle / math.tau
    if axis.order == 0:
        return u, (point.z + 0.65) / 25.10
    tile = max(0.064, math.tau * axis.radii[0] / 2.0)
    return u * tile + axis.phase * 0.89, distance / 2.0 + axis.phase * 0.45


def sample_relief(height, uv, point, axial):
    u, v = uv
    if axial:
        u += 0.077 * math.sin(point.z * 0.53) + 0.047 * math.sin(point.z * 1.42 + u * math.tau)
        v = point.z / 2.17 + math.sin(uv[0] * math.tau * 2) * 0.06
    x, y = (u % 1) * height.shape[1], (v % 1) * height.shape[0]
    a, b = int(x), int(y)
    fx, fy = x - a, y - b
    c, d = (a + 1) % height.shape[1], (b + 1) % height.shape[0]
    return float((height[b, a] * (1 - fx) + height[b, c] * fx) * (1 - fy)
            + (height[d, a] * (1 - fx) + height[d, c] * fx) * fy - 0.36)


def sweep(mesh, axis, sides, step, height, relief, material=0, fracture=None):
    length = axis.lengths[-1]
    intervals = max(2, math.ceil(length / step))
    offset = len(mesh.vertices)
    rows = []
    prior = None
    for row in range(intervals + 1):
        fraction = row / intervals
        point, tangent, radius = axis.at(fraction)
        distance = length * fraction
        across = frame(tangent)[0] if prior is None else (prior - tangent * prior.dot(tangent)).normalized()
        aside = tangent.cross(across)
        prior = across
        phase = axis.phase * math.tau
        uvs = []
        for i in range(sides + 1):
            angle = math.tau * i / sides
            uv = bark_uv(axis, angle, point, distance)
            uvs.append(uv)
            if i == sides:
                continue
            lobes = 0.044 * math.sin(3 * angle + 0.71 - 0.14 * distance) + 0.031 * math.cos(5 * angle + 0.44 * distance + phase)
            if axis.order == 0:
                lobes += max(0, 1 - point.z / 2.8) * 0.077 * math.sin(7 * angle + 1.2 * math.sin(distance * 0.68))
            elif axis.root:
                lobes += 0.076 * math.sin(3 * angle - distance * 1.7)
            displacement = 0.0 if not relief else sample_relief(height, uv, point, axis.order == 0) * min(relief, radius * 0.38)
            profile = radius * (1 + lobes) + displacement
            flatten = 0.76 + 0.11 * math.cos(distance * 2.2) if axis.root else 1.0
            jitter = 0.0
            if fracture is not None and fraction > 0.73:
                jitter = (math.sin(angle * 3) * 0.056 + math.sin(angle * 7 + 0.85) * 0.029) * fraction**12
            vertex = point + profile * (across * math.cos(angle) + aside * math.sin(angle) * flatten) + tangent * jitter
            mesh.vertices.append(vertex)
            mesh.colors.append((0.0, 0.0, 0.0, 0.0) if axis.root else (
                min(1, max(0, vertex.z / 24.0)) ** 1.55, min(0.84, 0.25 * axis.order), axis.phase, 0.0))
        rows.append(uvs)
    for row in range(intervals):
        start, later = offset + row * sides, offset + (row + 1) * sides
        for j in range(sides):
            k = (j + 1) % sides
            mesh.face((start + j, start + k, later + k, later + j),
                      (rows[row][j], rows[row][j+1], rows[row+1][j+1], rows[row+1][j]), material)
    for tip in (False, True):
        ring = offset + sides * intervals if tip else offset
        point, direction, _ = axis.at(float(tip))
        middle = len(mesh.vertices)
        mesh.vertices.append(point - direction * (0.022 if tip and fracture is not None else 0))
        mesh.colors.append(mesh.colors[ring])
        for j in range(sides):
            k = (j + 1) % sides
            a = (0.5 + 0.43 * math.cos(math.tau * j / sides), 0.5 + 0.43 * math.sin(math.tau * j / sides))
            b = (0.5 + 0.43 * math.cos(math.tau * k / sides), 0.5 + 0.43 * math.sin(math.tau * k / sides))
            if tip:
                mesh.face((middle, ring + j, ring + k), ((0.5, 0.5), a, b), fracture if fracture is not None else material)
            else:
                mesh.face((middle, ring + k, ring + j), ((0.5, 0.5), b, a), material)


def collar(trunk, roots, materials, height, owner, detail, name):
    trunk_sides, trunk_step, root_sides, root_step, relief = {
        -1: (112, 0.027, 68, 0.019, 0.058), 0: (60, 0.063, 36, 0.041, 0.031),
        1: (30, 0.146, 20, 0.094, 0.008), 2: (14, 0.245, 10, 0.16, 0.0),
    }[detail]
    slots = [materials["PineTrunk"], materials["PineBasalBark"]]
    data = MeshData()
    sweep(data, trunk, trunk_sides, trunk_step, height, relief)
    obj = data.object(name, slots, owner)
    for axis in roots:
        data = MeshData()
        sweep(data, axis, root_sides, root_step, height, 0.65 * relief, 1)
        part = data.object("RootUnionInput", slots, owner)
        modifier = obj.modifiers.new(f"Fuse {axis.name}", "BOOLEAN")
        modifier.operation = "UNION"
        modifier.solver = "EXACT"
        modifier.object = part
        apply(obj, modifier)
        part_mesh = part.data
        bpy.data.objects.remove(part, do_unlink=True)
        bpy.data.meshes.remove(part_mesh)
    # Ease the welded edge ring without changing the silhouette or the axis-aligned UVs.
    seam_vertices = set()
    edge_slots = {}
    for face in obj.data.polygons:
        for edge in face.edge_keys:
            edge = tuple(sorted(edge))
            if edge in edge_slots and edge_slots[edge] != face.material_index:
                seam_vertices.update(edge)
            edge_slots[edge] = face.material_index
    if seam_vertices:
        joint = obj.vertex_groups.new(name="RootColletJunction")
        joint.add(sorted(seam_vertices), 0.47, "REPLACE")
        smooth = obj.modifiers.new("Ease the root buttresses", "SMOOTH")
        smooth.vertex_group = joint.name
        smooth.factor = 0.34
        smooth.iterations = 2
        apply(obj, smooth)
    return obj


def wood(trunk, roots, limbs, distal, materials, height, high, levels, rig, pivots, family):
    stem = collar(trunk, roots, materials, height, high, -1, "Pine_Collar_Sculpt")
    palette = [materials[key] for key in ("PineUpperBark", "PineHeartwood", "PineBasalBark")]
    all_axes = [(axis, axis.name) for axis in limbs]
    for axis, parent in distal:
        scaffold = parent.split("_")[0]
        all_axes.append((axis, scaffold))
    for detail, owner in [(-1, high), *enumerate(levels)]:
        if detail >= 0:
            target = collar(trunk, roots, materials, height, owner, detail, f"Pine_Stem_LOD{detail}")
            attach_families(target.data, [0 if vertex.co.z > 3.0 else -1 for vertex in target.data.vertices])
            bind(target, rig, pivots)
        branches, families = MeshData(), []
        for axis, scaffold in all_axes:
            if detail == 2 and axis.order == 3:
                continue
            sides = (32, 22, 12, 7)[detail + 1] if axis.order == 1 else (10, 7, 5, 4)[detail + 1]
            step = (0.074, 0.154, 0.24, 0.41)[detail + 1] if axis.order == 1 else (0.12, 0.21, 0.36, 0.54)[detail + 1]
            prior = len(branches.vertices)
            sweep(branches, axis, sides, step, height, (0.025, 0.013, 0.003, 0)[detail + 1] if axis.order == 1 else 0,
                  material=2 if axis.dead else 0, fracture=1 if axis.name.startswith("Broken") else None)
            families.extend([family.get(scaffold, 0)] * (len(branches.vertices) - prior))
        title = "Pine_Branch_Sculpt" if detail == -1 else f"Pine_Branches_LOD{detail}"
        branch_mesh = branches.object(title, palette, owner)
        if detail != -1:
            attach_families(branch_mesh.data, families)
            bind(branch_mesh, rig, pivots)
    return stem


def root_station(materials, owner):
    def surfaces(x, y):
        fade = max(0, min(1, (10 - math.hypot(x, y)) / 6))
        return (0.0, (0.14 * x + 0.029 * math.sin(2 * y)) * fade,
                (0.045 * math.sin(2.1 * x + 1.1 * y) * math.cos(1.82 * y) + 0.063 * math.sin(0.92 * x - 2.2 * y)) * fade)

    for case, title in enumerate(("Flat", "Slope", "Rocky")):
        z = surfaces(0, 0)[case]
        grid = MeshData()
        count = 164
        for j in range(count + 1):
            for i in range(count + 1):
                u, v = i / count * 2 - 1, j / count * 2 - 1
                x, y = 165 * (u * 0.052 + u**5), 165 * (v * 0.052 + v**5)
                grid.vertices.append((x, y, surfaces(x, y)[case] - z))
                if i and j:
                    n = len(grid.vertices) - 1
                    grid.face((n-count-2, n-count-1, n, n-1), ((0, 0), (1, 0), (1, 1), (0, 1)))
        obj = grid.object(f"Station_{title}", [materials["PineGround"]], owner)
        obj.hide_render = case != 2
        obj.hide_set(case != 2)
        obj["AdjustRootsOnly"] = "Set collet at terrain height. Preserve trunk bones and retouch root endpoints under the surface."
    return surfaces
