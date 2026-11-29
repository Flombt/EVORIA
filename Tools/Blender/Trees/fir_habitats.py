"""Cones, retained cone axes, localized epiphytes, litter and winter deposition."""

import math
import random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from fir_growth import FirMesh, UP, radial, site_height, sweep
from oak_geometry import Axis, GOLDEN_ANGLE, frame
from produce_oak import locator


def cone_radius(t):
    return (math.sin(math.pi * (0.08 + t * 0.91)) ** 0.49) * (1.06 - .22 * t)


def seed_cone(data, position, height, family, along, seed, ripe=False, scales=90):
    """Helical scales carry visible, thin, recurved bracts."""
    rng = random.Random(seed)
    width = height * rng.uniform(.147, .178)
    origin = position + UP * .018
    p = Axis.make("ConeStem", 3, [(*position, .0047), (*origin, .0048),
                                (*(position + UP * (height + .013)), .0017)])
    sweep(data, p, 7, 1, family=family, along=along)
    for i in range(scales):
        t = (i + .81) / (scales + .45)
        theta = i * GOLDEN_ANGLE + seed * .17
        local = origin + UP * (t * height)
        out, side = radial(theta), radial(theta + math.pi / 2)
        lip = cone_radius(t)
        r = width * lip
        half = width * (.45 - .13 * t) * rng.uniform(.87, 1.16)
        base = len(data.vertices)
        for row, (offset, spread, radial_size) in enumerate(((-.076, .37, .77), (-.021, 1, .95), (.037, .74, 1.03))):
            for j in (-1, 0, 1):
                notch = (-0.003 * abs(j) if row == 2 else 0.0) * (1 - t * .7)
                pos = local + UP * (height * offset * lip + notch) + out * (r * radial_size + .0012 * (1 - abs(j)))
                pos += side * (half * j * spread)
                data.add(pos, family, along, flex=.20)
        for row in range(2):
            for j in range(2):
                k = base + row * 3 + j
                data.face((k, k + 1, k + 4, k + 3),
                          ((j * .5, row * .5), ((j + 1) * .5, row * .5),
                           ((j + 1) * .5, (row + 1) * .5), (j * .5, (row + 1) * .5)))
        # Brown or green bract projects from under the scale, then turns down.
        if (i + seed) % 6 != 0:
            offset = len(data.vertices)
            spread = half * rng.uniform(.19, .33)
            for p in (local + out * (r * .91) - side * spread - UP * height * .020,
                      local + out * (r * .91) + side * spread - UP * height * .020,
                      local + out * (r * 1.12) + side * (spread * .55) - UP * height * .022,
                      local + out * (r * 1.12) - side * (spread * .55) - UP * height * .022,
                      local + out * (r * 1.26) - UP * height * (.045 if ripe else .032)):
                data.add(p, family, along, flex=.20)
            data.face((offset, offset + 1, offset + 2, offset + 3), ((.2, .23), (.75, .23), (.67, .70), (.3, .70)))
            data.face((offset + 3, offset + 2, offset + 4), ((.3, .70), (.67, .70), (.5, .92)))


def ellipsoid(data, p, heading, radii, family=0, along=0.0, material=0, sides=8, rings=5):
    side, up = frame(heading)
    base = len(data.vertices)
    for row in range(1, rings):
        t = math.pi * row / rings
        for col in range(sides):
            a = math.tau * col / sides
            d = (side * math.cos(a) * radii[1] + up * math.sin(a) * radii[2]) * math.sin(t)
            data.add(p + heading * (-math.cos(t) * radii[0]) + d, family, along, flex=.24)
    for row in range(rings - 2):
        for col in range(sides):
            nxt = (col + 1) % sides
            a, b = col / sides, (col + 1) / sides
            k = base + row * sides
            data.face((k + col, k + nxt, k + sides + nxt, k + sides + col),
                      ((a, row / rings), (b, row / rings), (b, (row + 1) / rings), (a, (row + 1) / rings)), material)
    for tip in (False, True):
        out = len(data.vertices)
        data.add(p + heading * radii[0] * (1 if tip else -1), family, along, flex=.24)
        ring = base + sides * (rings - 2) if tip else base
        uv_v = 1 if tip else 0
        for col in range(sides):
            nxt = (col + 1) % sides
            a, b = (col, nxt) if tip else (nxt, col)
            data.face((out, ring + a, ring + b),
                      (((col + .5) / sides, uv_v), (a / sides, .82 if tip else .18), (b / sides, .82 if tip else .18)),
                      material)


def pollen_cluster(data, shoot, seed):
    rng = random.Random(seed)
    for i in range(6):
        p = shoot.position + shoot.forward * shoot.length * (.17 + .105 * i) + UP * -.009
        p += shoot.side * (.005 if i % 2 else -.006)
        tip = (shoot.forward * .14 + UP * -.96 + shoot.side * rng.uniform(-.33, .33)).normalized()
        ellipsoid(data, p + tip * .012, tip, (.013, .0048, .0044), shoot.family, shoot.branch_fraction)
        for t in range(7):
            phi = GOLDEN_ANGLE * t
            q = p + tip * (.005 + .0026 * t) + radial(phi) * .004
            ellipsoid(data, q, UP, (.0014, .0012, .001), shoot.family, shoot.branch_fraction, sides=5, rings=3)


def seasonal_meshes(shoots, sites, lod, owner, materials):
    result = []
    green, ripe, spring, snow = FirMesh(), FirMesh(), FirMesh(), FirMesh()
    for i, (point, family, t, amount) in enumerate(sites):
        if lod == 2 and i % 3:
            continue
        seed_cone(green, point, .125 * amount, family, t, i + 17, scales=(104, 67, 35)[lod])
        if i % 5 == 3:
            upper = point + UP * (.121 * amount)
            p = Axis.make("RetainedConeAxis", 3, [(*point, .005), (*(upper - UP * .032), .003), (*upper, .0011)])
            sweep(ripe, p, 7, 1, family=family, along=t)
        else:
            seed_cone(ripe, point, .137 * amount, family, t, i + 17, True, (101, 64, 34)[lod])
    for i, shoot in enumerate(shoots):
        if shoot.season_tip and 6.4 < shoot.position.z < 17.8 and i % 67 < (3 - lod):
            pollen_cluster(spring, shoot, i)
        normal = shoot.forward.cross(shoot.side).z
        if normal < .69 or shoot.position.z < 6 or (i * 17 + shoot.family * 13) % (8 + lod * 5) > 1:
            continue
        if not .36 < shoot.branch_fraction < .92:
            continue
        length = shoot.length
        direction = (shoot.forward + UP * .18).normalized()
        pos = shoot.position + shoot.forward * length * .53 + UP * (0.010 + .014 * normal)
        ellipsoid(snow, pos, direction, (length * .31, length * .117, .016 + length * .034),
                  shoot.family, shoot.branch_fraction, sides=6 if lod == 2 else 8, rings=4)
    for name, data, material in (("Season_Summer_Cones", green, "ConeGreen"), ("Season_Autumn_Cones", ripe, "ConeRipe"),
                                 ("Season_Spring_Pollen", spring, "ConeGreen"), ("Season_Winter_Snow", snow, "Snow")):
        if data.faces:
            result.append((data.object(name, [materials[material]], owner), data))
    return result


def epiphytes(core, root_axes, material_owner, materials, seed):
    rng = random.Random(seed + 219)
    tree = BVHTree.FromObject(core, bpy.context.evaluated_depsgraph_get())
    lichen, moss = FirMesh(), FirMesh()
    for i in range(144):
        az = rng.uniform(-3.14, 3.14)
        z = rng.uniform(0.12, 2.05)
        if math.sin(az * 2.1 + z * 1.7) + rng.uniform(-1.6, .44) < -.31:
            continue
        out = radial(az)
        hit, normal, _, _ = tree.ray_cast(out * 1.94 + UP * z, -out, 1.85)
        if hit is None:
            continue
        cap = rng.uniform(.005, .025) * (1 if i % 8 else 1.55)
        a, b = frame(normal)
        for branch in range(4):
            p = hit + a * rng.uniform(-cap, cap) + b * rng.uniform(-cap, cap)
            probe, n, _, _ = tree.ray_cast(p + normal * .044, -normal, .064)
            if probe is None:
                continue
            patch(lichen, probe, n, cap * rng.uniform(.30, .70), rng)
    for root in root_axes:
        for _ in range(58 if "." not in root.name else 12):
            s = rng.uniform(.13, .68)
            p, forward, radius = root.at(s)
            side = UP.cross(forward).normalized()
            p += side * radius * rng.uniform(-.78, .74)
            hit, normal, _, _ = tree.ray_cast(p + UP * .42, -UP, .48)
            if hit is None or hit.z < site_height(hit.x, hit.y, "Rocky") + .020 or normal.z < .40:
                continue
            for _ in range(rng.randrange(3, 8)):
                a, b = frame(normal)
                length = rng.uniform(.005, .021)
                shoot_base = hit + a * rng.uniform(-.012, .012) + b * rng.uniform(-.012, .012)
                theta = rng.random() * math.tau
                ray = (normal * .77 + a * math.cos(theta) * .33 + b * math.sin(theta) * .33).normalized()
                tip = shoot_base + ray * length
                ellipsoid(moss, shoot_base.lerp(tip, .47), ray, (length * .54, .0013, .0011), sides=4, rings=3)
                for offset in (0.33, 0.60, 0.80):
                    z = shoot_base.lerp(tip, offset)
                    leaf = (ray * .55 + (a if rng.randrange(2) else -a) * .65).normalized()
                    ellipsoid(moss, z + leaf * .0026, leaf, (.0036, .00125, .00042), sides=4, rings=3)
    return [lichen.object("Fir_Lichen", [materials["Lichen"]], material_owner),
            moss.object("Fir_Moss", [materials["Moss"]], material_owner)]


def patch(mesh, p, normal, size, rng):
    side, up = frame(normal)
    index = len(mesh.vertices)
    mesh.add(p + normal * (size * .13 + .00055))
    for i in range(8):
        a = i * math.tau / 8
        offset = rng.uniform(.72, 1.32) * size
        mesh.add(p + (side * math.cos(a) + up * math.sin(a)) * offset + normal * .00055)
    for i in range(8):
        mesh.face((index, index + 1 + i, index + 1 + (i + 1) % 8),
                  ((.5, .5), (.5 + .45 * math.cos(i * math.pi / 4), .5 + .45 * math.sin(i * math.pi / 4)),
                   (.5 + .45 * math.cos((i + 1) * math.pi / 4), .5 + .45 * math.sin((i + 1) * math.pi / 4))))


def litter(owner, material, seed):
    data = FirMesh()
    rng = random.Random(seed + 411)
    for i in range(2770):
        a = rng.random() * math.tau
        r = 0.55 + rng.random()**1.33 * 4.25
        x, y, _ = radial(a) * r
        g = .003 + rng.random() * .008
        point = Vector((x, y, site_height(x, y, "Rocky") + g))
        long = radial(a * 7.17) * rng.uniform(.013, .028)
        short = UP.cross(long).normalized() * .0016
        v = len(data.vertices)
        for p in (point, point + long * .48 - short * .51 + UP * .0013, point + long + UP * .001,
                  point + long * .53 + short * .48 + UP * .0017):
            data.add(p)
        data.face((v, v + 1, v + 2, v + 3), ((.03, 0), (.5, .03), (.97, 1), (.53, .97)))
    return data.object("Fir_NeedleLitter", [material], owner)


def accessory_library(owner, materials):
    for name, length, season, ripe in (("Fir_SeedCone_Green", .122, "Summer", False),
                                       ("Fir_SeedCone_Mature", .137, "Early autumn", True)):
        data = FirMesh()
        seed_cone(data, Vector((0, 0, 0)), length, 0, 0, 53, ripe, scales=137)
        asset = data.object(name, [materials["ConeRipe" if ripe else "ConeGreen"]], owner)
        asset["season"] = season
        asset["attachment"] = "Root of cone peduncle. Upper crown, pointing upward."
        asset.asset_mark()
    bud = FirMesh()
    ellipsoid(bud, UP * .005, UP, (.006, .0038, .0038), sides=9, rings=6)
    for i in range(24):
        h = .001 + i * .00034
        p = UP * h + radial(i * GOLDEN_ANGLE) * (.0039 - .000073 * i)
        ellipsoid(bud, p, (UP + radial(i * GOLDEN_ANGLE) * .25).normalized(),
                  (.00155, .0019, .00064), sides=5, rings=3)
    anchor = bud.object("Fir_VegetativeBud", [materials["ConeRipe"]], owner)
    anchor["season"] = "Dormant bud; stem attachment at origin"
    anchor.asset_mark()


def anchors(owner, limb, roots):
    locator("Anchor_Ground", (0, 0, 0), owner, .11)
    locator("Anchor_WetBark", (.35, -.35, .28), owner, .09)
    locator("Anchor_Debris", roots[0].at(.60)[0], owner, .09)
    for name, t in (("Anchor_Perch", .66), ("Anchor_Fork", .42)):
        p, _, r = limb.at(t)
        locator(name, p + UP * r, owner, .085)
