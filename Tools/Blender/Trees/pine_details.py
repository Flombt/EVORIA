"""Reproductive modules, litter and occupancy on the Scots pine's own bark surface."""

import math
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from beech_growth import attach_families, bind
from oak_geometry import Axis, GOLDEN_ANGLE, MeshData, UP, frame, tube
from oak_habitats import moss_sprig, thallus
from pine_canopy import needles


def scale(mesh, position, axis, horizontal, depth, width, height, material=0, *, hook=0.0, root_depth=None):
    lateral = axis.cross(horizontal)
    base = len(mesh.vertices)
    # Overlapping woody scales have a rounded diamond-shaped apophysis and a raised umbo.
    shape = [(0, -0.42, -0.15), (-0.22, -0.27, -0.11), (-0.52, -0.02, 0.02), (-0.62, 0.24, 0.10),
             (-0.51, 0.56, 0.28), (-0.27, 0.77, 0.40), (0.018, 0.82, 0.49), (0.28, 0.75, 0.40),
             (0.51, 0.52, 0.26), (0.59, 0.24, 0.09), (0.53, -0.03, 0.01), (0.25, -0.27, -0.11)]
    count = len(shape)
    raised = [(x * 0.57, (z - 0.38) * 0.6 + 0.38, y * 0.6 + 0.38) for x, z, y in shape]
    crown = (0.02, 0.46, 0.76)
    if hook:
        # Leave a broad woody plate below the projecting umbo, with its lower end seated in the cone.
        shape = [(x, z * 1.06 - .045, y * .50 - .24 + .21 * max(z, 0)) for x, z, y in shape]
        raised = [(x * .80, z * .68 + .086, .46 + .25 * max(0, z) + .16 * y) for x, z, y in shape]
        crown = (0.045, 0.39, .87)
    root = -0.33 if root_depth is None else -root_depth / depth
    points = [*shape, *raised, crown, (0.025, 0.23, root)]
    mesh.vertices.extend(position + lateral * (x * width) + horizontal * (y * depth)
                         + axis * ((z - hook * max(0, y) ** 2) * height) for x, z, y in points)
    mesh.colors.extend([(0, 0, 0, 0)] * len(points))
    uv = [(0.50 + 0.66 * x, 0.29 + 0.79 * z) for x, z, _ in points]
    for j in range(count):
        k = (j + 1) % count
        ids = (j, k, count + k, count + j)
        mesh.face(tuple(base + i for i in ids), tuple(uv[i] for i in ids), material)
        ids = (count + j, count + k, 2 * count)
        mesh.face(tuple(base + i for i in ids), tuple(uv[i] for i in ids), material)
        ids = (k, j, 2 * count + 1)
        mesh.face(tuple(base + i for i in ids), tuple(uv[i] for i in ids), material)


def cone(mesh, origin, direction, length, diameter, style, rng):
    broad = diameter / 2
    across, aside = frame(direction)
    core = Axis.make("ConeAxis", 4, [(*(origin + direction * length * f), max(0.00039, broad * 0.80 * math.sin(f * math.pi) ** 0.59))
                                    for f in (0, 0.18, 0.38, 0.62, 0.82, 1)])
    tube(mesh, core, 8, material=style)
    count = 48 if style == 0 else 35
    openness = 1.05 if style == 0 else 0.54
    for j in range(count):
        t = (j + 0.64) / count
        angle = j * GOLDEN_ANGLE + rng.uniform(-0.07, 0.07)
        radial = across * math.cos(angle) + aside * math.sin(angle)
        radius = broad * (math.sin(math.pi * t) ** 0.70) * (1.20 - 0.52 * t)
        anchor = origin + direction * (length * t * 0.92) + radial * radius
        f = (1 - 0.54 * t) * (0.77 + 0.23 * min(1, t * 9))
        scale(mesh, anchor, direction, radial, length * 0.19 * openness * f,
              diameter * 0.39 * f, length * 0.23 * f, style)


def habitats(stem, materials, owner, seed):
    rng = random.Random(seed + 209)
    tree = BVHTree.FromObject(stem, bpy.context.evaluated_depsgraph_get())
    lichens, moss = MeshData(), MeshData()
    for angle, z, radius in ((3.6, 0.73, 0.075), (5.0, 1.63, 0.122), (2.45, 2.06, 0.102),
                             (3.55, 3.18, 0.10), (4.6, 0.32, 0.106), (0.9, 0.44, 0.095)):
        for _ in range(58):
            phi = angle + rng.gauss(0, radius * 2.1)
            outward = Vector((math.cos(phi), math.sin(phi), 0))
            origin = outward * 2 + UP * max(0.03, z + rng.gauss(0, radius))
            hit, normal, _, _ = tree.ray_cast(origin, -outward, 2.8)
            if hit is not None:
                thallus(lichens, hit, normal, rng.uniform(0.0024, 0.015), rng.uniform(0.00067, 0.00247), rng, 0)
    for x, y, width in ((-0.36, -0.32, 0.15), (-0.75, -0.62, 0.15), (0.45, 0.09, 0.105)):
        for _ in range(215):
            start = Vector((rng.gauss(x, width * 0.39), rng.gauss(y, width * 0.43), 1.5))
            p, n, _, _ = tree.ray_cast(start, -UP, 1.5)
            if p is not None and n.z > 0.23 and p.z < 0.65:
                moss_sprig(moss, p, n, rng.uniform(0.006, 0.025), rng)
    for data, name, mat in ((lichens, "Pine_Lichen", "PineLichen"), (moss, "Pine_Moss", "PineMoss")):
        data.colors.clear()
        data.object(name, [materials[mat]], owner)


def reproductive(shoots, profile, materials, library, attached, rig, pivots, groups):
    rng = random.Random(profile["seed"] + 146)
    cones = [materials["PineCone"], materials["PineFreshCone"]]
    on_tree, families = MeshData(), []
    for i, (point, direction, _, _, scaffold, _) in enumerate(shoots):
        if i % 23 != 3 or scaffold == "Trunk":
            continue
        first = len(on_tree.vertices)
        p = point + direction * rng.uniform(0.16, 0.21)
        style = int(i % 7 != 0)
        cone(on_tree, p, (-UP + 0.41 * direction).normalized(), rng.uniform(0.050, 0.073), rng.uniform(0.024, 0.034), style, rng)
        families.extend([groups[scaffold]] * (len(on_tree.vertices) - first))
    on_tree.colors = [(min(1, vertex.z / 24) ** 1.55, 0.83, (families[i] * 0.618) % 1, 0.15)
                      for i, vertex in enumerate(on_tree.vertices)]
    obj = on_tree.object("Pine_SeedCones", cones, attached)
    attach_families(obj.data, families)
    bind(obj, rig, pivots)

    objects = []
    for i, (name, stage, heading, elevation, width) in enumerate((
        ("Pine_Cone_Open", 0, (0.98, 0, 0.14), 0.017, 0.035), ("Pine_Cone_Open_B", 0, (0.49, 0.84, 0.14), 0.016, 0.031),
        ("Pine_Cone_Green", 1, (0, 0, 1), 0, 0.028),
    )):
        data = MeshData()
        cone(data, UP * elevation, Vector(heading).normalized(), 0.061 + 0.006 * i, width, stage, rng)
        data.colors.clear()
        item = data.object(name, cones, library)
        item.asset_mark()
        item["Phenology"] = "Late summer or older dry cone" if stage == 0 else "Second-year green seed cone"
        objects.append(item)

    buds, catkins = MeshData(), MeshData()
    for i in range(18):
        t = (i + 0.41) / 18
        phi = i * GOLDEN_ANGLE
        radial = Vector((math.cos(phi), math.sin(phi), 0))
        scale(buds, UP * (t * 0.012) + radial * (0.0035 * math.sin(math.pi * t)**0.71), UP, radial, 0.0027, 0.0036, 0.0041)
    for i in range(12):
        phi = i * GOLDEN_ANGLE
        radial = Vector((math.cos(phi), math.sin(phi), 0))
        cone(catkins, UP * (i * 0.00225) + radial * 0.0044, (radial * 0.78 + UP * 0.58).normalized(), 0.009 + rng.uniform(-0.001, 0.002),
             0.005, 1, rng)
    catkins.materials = [0] * len(catkins.faces)
    catkins.colors.clear()
    buds.colors.clear()
    for data, name, mat, season in ((buds, "Pine_Terminal_Bud", "PineBud", "Dormant and post-growth"),
                                    (catkins, "Pine_Pollen_Cluster", "PinePollen", "Spring, at the base of new shoots")):
        item = data.object(name, [materials[mat]], library)
        item.asset_mark()
        item["Phenology"] = season
        objects.append(item)
    return objects


def litter(profile, materials, owner):
    rng = random.Random(profile["seed"] + 65)
    needles_mesh, chips = MeshData(), MeshData()
    for _ in range(296):
        angle, radius = rng.uniform(0, math.tau), rng.uniform(0.09, 1.0) ** 0.63 * 0.50
        p = Vector((math.cos(angle) * radius, math.sin(angle) * radius, rng.uniform(0.005, 0.028)))
        angle = rng.uniform(0, math.tau)
        tangent = Vector((math.cos(angle), math.sin(angle), rng.uniform(-0.14, 0.18))).normalized()
        needles(needles_mesh, p, tangent, UP * rng.uniform(0.15, 0.8), rng.uniform(0.034, 0.067),
                rng.uniform(0.00072, 0.0011), 1, 3, (0, 0.51), rng.uniform(-0.42, 0.42))
    for i in range(9):
        ang = i * GOLDEN_ANGLE
        radial = Vector((math.cos(ang), math.sin(ang), 0))
        center = Vector((rng.uniform(-0.23, 0.23), rng.uniform(-0.25, 0.25), rng.uniform(0.008, 0.014)))
        scale(chips, center, UP.cross(radial), UP, 0.017, rng.uniform(0.016, 0.033), rng.uniform(0.031, 0.062))
    outputs = []
    chips.colors.clear()
    for data, name, material in ((needles_mesh, "Pine_Needle_Litter", "PineLitter"), (chips, "Pine_Bark_Chips", "PineBasalBark")):
        item = data.object(name, [materials[material]], owner)
        item.asset_mark()
        outputs.append(item)
    return outputs
