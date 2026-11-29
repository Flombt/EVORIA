"""Root microhabitats, seasonal male organs and independent river debris."""

import math
import random

from mathutils import Vector

from oak_geometry import MeshData, UP, frame
from oak_habitats import wood_surface
from willow_growth import axis, bank_height, wood_tube


STRIP_UV = ((0, 0), (1, 0), (1, 1))


def lobe(data, center, direction, width, length, material):
    across, side = frame(direction)
    offset = len(data.vertices)
    data.vertices.extend([center - direction * length * 0.45, center + direction * length * 0.55])
    data.vertices.extend(center + (across * math.cos(i * math.tau / 6) + side * math.sin(i * math.tau / 6)) * width
                         for i in range(6))
    data.colors.extend([(0.0, 0.0, 0.0, 0.0)] * 8)
    for i in range(6):
        a, b = offset + 2 + i, offset + 2 + (i + 1) % 6
        data.face((offset, b, a), STRIP_UV, material)
        data.face((offset + 1, a, b), STRIP_UV, material)


def surface_patch(data, bvh, centre, normal, radius, lift, rng):
    side, up = frame(normal)
    edge = []
    offset = len(data.vertices)
    data.vertices.append(centre + normal * lift)
    count = rng.randint(8, 14)
    eccentricity = rng.uniform(0.55, 0.91)
    for step in range(count):
        angle = step * math.tau / count
        spread = radius * rng.uniform(0.65, 1.25)
        start = centre + spread * (side * math.cos(angle) + up * math.sin(angle) * eccentricity)
        point, _, _, distance = bvh.find_nearest(start)
        entry = point if distance < radius * 0.80 else start
        edge.append(len(data.vertices))
        data.vertices.append(entry + normal * lift * rng.uniform(0.52, 1.16))
    for first, second in zip(edge, edge[1:] + edge[:1]):
        data.face((offset, first, second), STRIP_UV)


def decorate_roots(wood, roots, group, materials, profile):
    bvh = wood_surface(wood)
    rng = random.Random(profile["seed"] + 247)
    moss, lichen, wet, fine_roots = MeshData(), MeshData(), MeshData(), MeshData()
    root_map = {item.name: item for item in roots}
    for name, begin, finish, count in (
        ("WaterRoot", 0.04, 0.52, 12),
        ("WaterFork", 0.0, 0.47, 8),
        ("NearFoot", 0.02, 0.55, 7),
        ("BankFlare", 0.11, 0.55, 10),
        ("BankEdge", 0.07, 0.45, 6),
    ):
        root = root_map[name]
        for _ in range(count):
            center, tangent, radius = root.at(rng.uniform(begin, finish))
            across, _ = frame(tangent)
            target = center + (UP + across * rng.uniform(-1.2, 1.2)).normalized() * (radius * 1.12)
            p, normal, _, distance = bvh.find_nearest(target)
            if distance > radius * 0.65 or p.z < bank_height(p.x, p.y) - 0.010 or normal.z < 0.08:
                continue
            if p.z <= profile["water_height"] + 0.12:
                surface_patch(wet, bvh, p, normal, rng.uniform(0.016, 0.065), 0.0019, rng)
                continue
            patch_size = rng.uniform(0.021, 0.10)
            side, up = frame(normal)
            for _ in range(rng.randint(42, 86)):
                angle, radius = rng.uniform(0, math.tau), math.sqrt(rng.random()) * patch_size
                start = p + radius * (side * math.cos(angle) + up * math.sin(angle) * 0.70)
                surface, direction, _, distance = bvh.find_nearest(start)
                if distance > 0.056 or direction.dot(normal) < 0.36:
                    continue
                length = rng.uniform(0.0028, 0.015)
                direction = (direction + side * rng.uniform(-0.72, 0.72) + up * rng.uniform(-0.72, 0.72)).normalized()
                lobe(moss, surface + direction * length * 0.37, direction, length * rng.uniform(0.12, 0.28),
                     length, int(rng.random() > 0.76))

    for _ in range(125):
        angle = rng.uniform(0, math.tau)
        height = rng.uniform(0.22, 4.2)
        p, normal, _, _ = bvh.find_nearest(Vector((0.06 * height + 0.55 * math.cos(angle),
                                                   0.58 * math.sin(angle), height)))
        shade = 0.85 - 0.29 * math.sin(3 * p.z + angle)
        if p.z > 0.23 and rng.random() < shade and (p.y > -0.28 or abs(p.z - 1.99) > 0.38):
            surface_patch(lichen, bvh, p, normal, rng.uniform(0.003, 0.019), 0.00076, rng)
    for name in ("WaterRoot", "WaterFork", "BankFlare"):
        parent = root_map[name]
        for index in range(7):
            p, tangent, radius = parent.at(rng.uniform(0.29, 0.74))
            right, _ = frame(tangent)
            direction = (right * rng.uniform(-0.8, 0.8) - UP * rng.uniform(0.44, 0.86) + tangent * 0.36).normalized()
            start = p + direction * (radius * 0.62)
            end = start + direction * rng.uniform(0.15, 0.36)
            end.z = min(end.z, bank_height(end.x, end.y) - 0.065)
            middle = start.lerp(end, 0.42) + right * rng.uniform(-0.06, 0.06)
            root = axis(f"Rootlet_{name}_{index:02}", 4, [(*start, 0.011), (*middle, 0.005), (*end, 0.0016)], name, root=True)
            wood_tube(fine_roots, root, 5, 0.063)

    for name, data, slots in (
        ("WillowRootlets", fine_roots, ("WillowBark",)),
        ("WillowBryophytes", moss, ("WillowMoss", "WillowMossTip")),
        ("WillowLichens", lichen, ("WillowLichen",)),
        ("WillowWaterlineBiofilm", wet, ("WillowBiofilm",)),
    ):
        if data.faces:
            data.object(name, [materials[slot] for slot in slots], group)


def catkin(data, origin, direction, state, seed):
    rng = random.Random(seed)
    side, up = frame(direction)
    length = 0.046 if state == "anthesis" else 0.036
    end = origin + direction * length + up * 0.007
    support = axis("Male_catkin_rachis", 4, [(*origin, 0.00087), (*origin.lerp(end, 0.55), 0.00068), (*end, 0.00028)])
    wood_tube(data, support, 6, 0.008)
    for index in range(64):
        t = (index + 0.5) / 65
        knot, _, _ = support.at(t)
        angle = index * 2.399963 + rng.uniform(-0.21, 0.21)
        radial = side * math.cos(angle) + up * math.sin(angle)
        reach = 0.0033 * (0.28 + 0.72 * math.sin(math.pi * t) ** 0.64)
        normal = (radial + direction * 0.43).normalized()
        bract = knot + radial * reach * 0.48
        lobe(data, bract, normal, 0.00066, 0.0021, 0)
        for sign in (-1, 1):
            filament = (normal + normal.cross(direction) * (sign * 0.18)).normalized()
            h = reach * (1.02 if state == "anthesis" else 0.62)
            head = bract + filament * h
            lobe(data, head - filament * 0.00059, filament, 0.00018, 0.00185, 0)
            lobe(data, head, (direction + filament * 0.41).normalized(), 0.00057, 0.0014, 1)


def seasonal_modules(shoots, modules, outside, materials):
    rng = random.Random(588)
    close = [item for item in shoots if item.name.startswith("FirstPersonRecurve") and item.points[0].z < 5.1]
    selected = close[::max(1, len(close) // 18)][:18]
    buds = MeshData()
    reproductive = [materials["WillowCatkinBract"], materials["WillowCatkinAnther"]]
    for state in ("immature", "anthesis"):
        data = MeshData()
        for index, item in enumerate(selected):
            point, tangent, radius = item.at(0.02)
            side, _ = frame(tangent)
            direction = (UP * (0.4 + 0.3 * rng.random()) + tangent * 0.41 + side * rng.uniform(-0.5, 0.5)).normalized()
            catkin(data, point + direction * radius * 0.41, direction, state, 861 + index)
            if state == "immature":
                lobe(buds, point + tangent * 0.005, tangent, 0.00135, 0.0064, 0)
        data.object(f"WillowCatkins_{state}", reproductive, modules)
    buds.object("WillowWinterBuds", [materials["WillowBud"]], modules)
    for state in ("immature", "anthesis", "fallen"):
        data = MeshData()
        direction = Vector((0.06, 0.99, 0.1)).normalized()
        catkin(data, Vector((0, 0, 0.005 if state == "fallen" else 0)), direction, state, 251)
        obj = data.object(f"SalixAlba_Catkin_{state}", reproductive, outside)
        obj.asset_mark()


def debris_objects(group, materials, profile):
    from willow_canopy import blade

    driftwood = MeshData()
    body = axis("AlluvialWillowBranch", 1, [
        (-0.46, -0.08, 0.08, 0.046), (-0.28, -0.048, 0.087, 0.056), (0.02, 0.04, 0.063, 0.046),
        (0.28, 0.085, 0.086, 0.029), (0.51, 0.14, 0.073, 0.011)])
    wood_tube(driftwood, body, 19, 0.044, 0)
    fork = axis("TornDriftwoodFork", 2, [(0.067, 0.041, 0.065, 0.023), (0.13, 0.116, 0.10, 0.016),
                                      (0.24, 0.173, 0.125, 0.007)], body.name)
    wood_tube(driftwood, fork, 12, 0.032, 0)
    obj = driftwood.object("SalixAlba_Driftwood", [materials["WillowFibre"]], group)
    obj.asset_mark()

    debris = MeshData()
    for i, (x, y, tilt) in enumerate(((-0.041, -0.034, 0.2), (0.047, -0.022, 1.2), (-0.016, 0.05, 2.4))):
        spec = profile["leaves"][i]
        blade(debris, Vector((x, y, 0.009)), Vector((math.sin(tilt), math.cos(tilt), 0.055)).normalized(),
              UP, spec, i, 0.94, 20, (0, 0, 0, 0))
    obj = debris.object("SalixAlba_LeafLitter", [materials["WillowBlade"]], group)
    obj.asset_mark()
