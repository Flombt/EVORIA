"""Alder reproductive organs, persistent fruits and localized riparian microhabitats."""

import math
import random

from mathutils import Vector

from alder_canopy import Leaf, basis, leaf_geometry, petiole_geometry, template
from alder_growth import ground_height
from alder_wood import AlderMesh
from oak_geometry import Axis, MeshData, UP, frame
from oak_habitats import wood_surface


def small_uv(cell, u, v):
    return ((cell % 4 + 0.052 + 0.896 * u) / 4, (cell // 4 + 0.063 + 0.874 * v) / 2)


def ovoid(data, point, direction, length, radius, cell, sides=8, bands=6, pinch=0.0):
    """Closed volume with an origin at the stalk attachment."""
    right, across = frame(direction)
    start = len(data.vertices)
    data.vertices.append(point)
    for row in range(1, bands):
        t = row / bands
        r = math.sin(math.pi * t)**(0.62 + pinch) * radius * (0.85 + 0.17 * t)
        bend = right * (t * t * length * pinch * 0.36)
        for j in range(sides):
            a = math.tau * j / sides
            data.vertices.append(point + direction * (length * t) + bend + r * (right * math.cos(a) + across * math.sin(a)))
    end = len(data.vertices)
    data.vertices.append(point + direction * length + right * (length * pinch * 0.36))
    for j in range(sides):
        k = (j + 1) % sides
        u, v = j / sides, (j + 1) / sides
        data.face((start, start + 1 + k, start + 1 + j), tuple(small_uv(cell, x, y) for x, y in (((u + v) * 0.5, 0), (v, 1 / bands), (u, 1 / bands))))
        for row in range(bands - 2):
            a = start + 1 + row * sides
            y, Y = (row + 1) / bands, (row + 2) / bands
            data.face((a + j, a + k, a + sides + k, a + sides + j), tuple(small_uv(cell, x, h) for x, h in ((u, y), (v, y), (v, Y), (u, Y))))
        last = end - sides
        data.face((last + j, last + k, end), tuple(small_uv(cell, x, h) for x, h in ((u, 1 - 1 / bands), (v, 1 - 1 / bands), ((u + v) * 0.5, 1))))


def strobile(data, point, direction, length, rng, green=False, detail=True):
    if green:
        squam, center = 3, 3
    else:
        squam, center = 2, 6
    radius = length * (0.31 if green else 0.285)
    right, across = frame(direction)
    ovoid(data, point, direction, length, radius * 0.79, center, sides=8 if detail else 6, bands=6)
    if not detail:
        return
    for row in range(6):
        fraction = 0.16 + row * 0.132
        rim = math.sin(math.pi * fraction)**0.62 * radius
        count = 5 + row % 3
        for i in range(count):
            angle = (i + 0.34 * row) * math.tau / count + rng.uniform(-0.11, 0.11)
            outward = right * math.cos(angle) + across * math.sin(angle)
            side = direction.cross(outward)
            neck = point + direction * (fraction * length) + outward * rim * 0.55
            shoulder = neck + outward * rim * rng.uniform(0.38, 0.60) - direction * length * 0.065
            lip = shoulder + outward * rim * (0.052 if green else 0.129) - direction * (length * 0.081)
            width = rim * rng.uniform(0.32, 0.47)
            index = len(data.vertices)
            data.vertices.extend((neck, shoulder - side * width, lip - side * width * 0.65,
                                  lip + outward * rim * 0.14, lip + side * width * 0.69, shoulder + side * width,
                                  shoulder - outward * rim * 0.13))
            for k in range(6):
                data.face((index + k, index + (k + 1) % 6, index + 6),
                          (small_uv(squam, 0.5 + 0.33 * math.cos(k * math.tau / 6), 0.5 + 0.42 * math.sin(k * math.tau / 6)),
                           small_uv(squam, 0.5 + 0.33 * math.cos((k + 1) * math.tau / 6), 0.5 + 0.42 * math.sin((k + 1) * math.tau / 6)),
                           small_uv(squam, 0.5, 0.5)))


def catkin(data, point, direction, length, rng, open_male, detail=True):
    if not open_male:
        ovoid(data, point, direction, length, length * 0.29, 5, 8, 7, pinch=0.10)
        return
    right, across = frame(direction)
    ovoid(data, point, direction, length, 0.0034, 5, 7, 14, pinch=0.31)
    if not detail:
        return
    for row in range(16):
        t = 0.045 + row * 0.055
        width = 0.002 + math.sin(t * math.pi) * 0.0029
        for j in range(5):
            angle = (j + 0.33 * row) * math.tau / 5
            out = right * math.cos(angle) + across * math.sin(angle)
            base = point + direction * (t * length) + right * (length * 0.11 * t * t) + out * width * 0.26
            ovoid(data, base, (out * 0.84 - direction * 0.58).normalized(), width * rng.uniform(0.76, 1.17),
                  0.0014, 4, 4, 4, pinch=0.14)


def rooted_surfaces(solid, material, collection, seed):
    rng = random.Random(seed ^ 133687)
    surface = wood_surface(solid)
    data = MeshData()
    for x, y, width, height in ((0.32, -0.49, 0.20, 0.31), (0.71, -0.89, 0.17, 0.20),
                                (-0.39, -0.33, 0.18, 0.17), (-1.0, -0.64, 0.22, 0.12),
                                (0.45, 0.32, 0.26, 0.31), (-0.47, 0.67, 0.15, 0.24)):
        for _ in range(620):
            angle, spread = rng.uniform(-math.pi, math.pi), rng.random()**0.62
            x1, y1 = x + width * spread * math.cos(angle), y + height * spread * math.sin(angle)
            if math.sin(x1 * 28 + math.cos(y1 * 26)) * math.sin(y1 * 39 - x1 * 9) < -0.41:
                continue
            p, n, _, _ = surface.ray_cast(Vector((x1, y1, 1.05)), -UP, 1.7)
            if p is None or p.z < ground_height(x1, y1) + 0.009 or n.z < 0.18:
                continue
            east, north = frame(n)
            size = rng.uniform(0.005, 0.018)
            origin = p - n * (0.0002 + rng.random() * 0.002)
            for i in range(rng.randint(4, 7)):
                heading = i * 2.4 + rng.uniform(0, 0.6)
                f = east * math.sin(heading) + north * math.cos(heading)
                across = f.cross(n)
                footing = origin + n * size * i * 0.15
                end = footing + f * size * rng.uniform(0.31, 0.60) + n * size * rng.uniform(0.18, 0.59)
                mid = footing.lerp(end, 0.48) + n * size * 0.14
                start = len(data.vertices)
                data.vertices.extend((footing, mid - across * size * 0.115, end, mid + across * size * 0.115))
                u, v = rng.uniform(0.11, 0.7), rng.uniform(0.12, 0.68)
                data.face((start, start + 1, start + 2, start + 3),
                          tuple(small_uv(0, x, y) for x, y in ((u, v), (u + 0.14, v + 0.12), (u, v + 0.24), (u - 0.09, v + 0.10))))
    for direction, height, radius in ((-1.06, 0.94, 0.16), (0.56, 1.52, 0.19), (2.61, 0.73, 0.12),
                                      (-2.42, 1.70, 0.20), (1.83, 1.04, 0.19), (0.97, 2.3, 0.085)):
        for _ in range(rng.randint(32, 71)):
            theta, d = rng.uniform(0, math.tau), rng.random()**0.68 * radius
            az = direction + 2 * math.cos(theta) * d
            ray = Vector((-math.cos(az), -math.sin(az), 0))
            origin = -ray * 1.35 + UP * (height + math.sin(theta) * d)
            p, n, _, _ = surface.ray_cast(origin, ray, 1.25)
            if p is None or -ray.dot(n) < 0.45:
                continue
            u, v = frame(n)
            size = rng.uniform(0.0032, 0.014)
            rift = 0.001 + rng.random() * 0.0018
            point, _, _, _ = surface.find_nearest(p + n * 0.005)
            index = len(data.vertices)
            data.vertices.append(point + n * rift * 1.35)
            for i in range(7):
                a = math.tau * i / 7
                q = point + (u * math.cos(a) + v * math.sin(a)) * size * rng.uniform(0.49, 1.18)
                on_bark, local_normal, _, _ = surface.find_nearest(q)
                data.vertices.append(on_bark + local_normal * (rift * 0.45))
            for i in range(7):
                uv = [(0.5 + 0.42 * math.cos(j * math.tau / 7), 0.5 + 0.43 * math.sin(j * math.tau / 7)) for j in (i, (i + 1) % 7)]
                data.face((index, index + i + 1, index + (i + 1) % 7 + 1), (small_uv(1, 0.5, 0.5), *(small_uv(1, *q) for q in uv)))
    return data.object("Alder_MossLichen_LOD0", [material], collection)


def seasonal_parts(guides, shoots, families, lods, materials, seed):
    rng = random.Random(seed ^ 0x2766)
    entries = []
    batches = {}
    for level in (0, 1):
        for part in ("Fruits", "Flowers", "Buds"):
            batches[part, level] = AlderMesh()
    for name, leaves in shoots.items():
        axis = guides[name].axis
        if axis.order < 4:
            continue
        p, tangent, _ = axis.at(0.86)
        side = tangent.cross(UP).normalized()
        chance = rng.random()
        close = p.z < 4.7
        def attach(part, levels, point, length, style):
            out = (tangent * 0.25 - UP + side * rng.uniform(-0.22, 0.18)).normalized()
            peduncle = (tangent * 0.39 + side * rng.uniform(-0.65, 0.65) - UP * 0.61).normalized()
            if part == "Buds":
                out, peduncle = (tangent + UP * 0.37).normalized(), (tangent + UP * 0.80).normalized()
            origin = point + peduncle * (0.0031 if part == "Buds" else (0.010 + 0.19 * length))
            detail_rng = random.Random(rng.getrandbits(32))
            for level in levels:
                target = batches[part, level]
                organ = MeshData()
                ovoid(organ, point, peduncle, (origin - point).length + 0.001, 0.00076, 7, 5, 3)
                if part == "Fruits":
                    strobile(organ, origin, out, length, detail_rng, detail=level == 0)
                elif part == "Flowers":
                    catkin(organ, origin, out, length, detail_rng, open_male=style, detail=level == 0)
                else:
                    ovoid(organ, origin, out, length, 0.00235, 6, 6, 5, pinch=0.18)
                offset = len(target.vertices)
                for v in organ.vertices:
                    target.vertex(v, axis, families[name], 0.24)
                target.faces.extend(tuple(i + offset for i in face) for face in organ.faces)
                target.uvs.extend(organ.uvs)
                target.materials.extend(organ.materials)

        if chance < (0.20 if close else 0.052):
            q = p + tangent * rng.uniform(-0.012, 0.012)
            for member in range(1 + rng.randrange(4)):
                length = rng.uniform(0.012, 0.022)
                attach("Fruits", (0, 1), q + tangent * member * 0.011, length, False)
        elif chance > 0.987:
            for member in range(2 + rng.randrange(3)):
                male = member != 0
                length = rng.uniform(0.048, 0.081) if male else rng.uniform(0.008, 0.014)
                attach("Flowers", (0, 1), p - tangent * (member * 0.012), length, male)
        if chance < 0.21:
            attach("Buds", (0,), leaves[0].base, rng.uniform(0.0048, 0.008), False)
    for (part, level), data in batches.items():
        if data.vertices:
            obj = data.object(f"Alder_{part}_LOD{level}", [materials["AlderSmall"]], lods[level])
            obj.hide_render = obj.hide_viewport = part != "Fruits"
            entries.append((obj, data.families))
    return entries


def accessories(collection, materials, seed):
    rng = random.Random(seed ^ 0x8762)
    modules = []
    for name, length in (("Ripe", 0.019), ("Green", 0.015), ("Fallen", 0.017)):
        data = MeshData()
        start = Vector((0, 0, 0.001 if name == "Fallen" else 0.009))
        direction = Vector((0, 0.95, 0.31)).normalized() if name == "Fallen" else UP
        strobile(data, start, direction, length, rng, green=name == "Green")
        if name != "Fallen":
            ovoid(data, Vector(), UP, 0.011, 0.00085, 7, 6, 3)
        obj = data.object("Alder_Organ_" + name, [materials["AlderSmall"]], collection)
        obj.asset_mark()
        obj.asset_data.description = "Attachment at the stalk base or at ground for fallen fruits, in metres."
        modules.append(obj)
    for name, active, size in (("MaleCatkin", True, 0.071), ("FemaleCatkin", False, 0.011)):
        data = MeshData()
        catkin(data, Vector(), -UP, size, rng, active)
        obj = data.object("Alder_Organ_" + name, [materials["AlderSmall"]], collection)
        obj.asset_mark()
        obj.asset_data.description = "An alder flower structure from the bare-branch flowering stage."
        modules.append(obj)
    data = AlderMesh()
    axis = Axis.make("Ground leaf", 5, ((0, 0, 0, 0.002), (0.001, 0.074, 0.005, 0.0005)))
    leaf = Leaf(1, Vector((0, -0.016, 0.002)), Vector((0, 0, 0.012)), basis(Vector((0, 1, 0.04)).normalized(), UP), 0.077)
    leaf_geometry(data, axis, 0, leaf, template(1, 0, 15))
    petiole = AlderMesh()
    petiole_geometry(petiole, axis, 0, leaf.base, leaf.origin, 0.00098)
    litter = data.object("Alder_LitterLeaf", [materials["AlderLitter"]], collection)
    twig = petiole.object("Alder_LitterPetiole", [materials["AlderTwigs"]], collection)
    twig.parent = litter
    litter.asset_mark()
    return modules, litter, twig
