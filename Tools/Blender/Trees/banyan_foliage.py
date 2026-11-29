"""Banyan leaf construction, emergent stipules and paired axillary syconia."""

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from mathutils import Vector

from banyan_rig import BoundMesh, FIXED, skin
from oak_geometry import Axis, GOLDEN_ANGLE, UP, frame, tube


@dataclass
class Blade:
    base: Vector
    origin: Vector
    forward: Vector
    side: Vector
    up: Vector
    length: float
    width: float
    curve: float
    variant: int
    tile: int
    phase: float
    station: float


def blade_set(profile, node, seed, count):
    rng = random.Random(seed)
    axis = node.axis
    turn = rng.random() * math.tau
    leaves = []
    for i in range(count):
        t = .10 + .866 * ((i + rng.uniform(.34, .78)) / count) ** .87
        anchor, direction, radius = axis.at(t)
        across, other = frame(direction)
        angle = turn + i * GOLDEN_ANGLE + rng.uniform(-.33, .33)
        off = across * math.cos(angle) + other * math.sin(angle)
        direction = (direction * rng.uniform(.57, .94) + off * rng.uniform(.70, 1.0) + UP * rng.uniform(-.30, .25)).normalized()
        side = direction.cross(UP)
        if side.length < .1:
            side = across
        side.normalize()
        up = side.cross(direction).normalized()
        side = (side * math.cos(angle * .22) + up * math.sin(angle * .22)).normalized()
        up = side.cross(direction).normalized()
        variant = rng.choices((0, 1, 2, 3, 4), (1.1, 1.3, 2, 3, 2.8))[0]
        length, width, curve = profile["leaves"][variant]
        size = rng.uniform(.87, 1.09) * (1.02 if i < count - 2 else .87)
        tinge = 7 if i == count - 1 and rng.random() < .093 else variant
        base = anchor + off * radius * .50
        origin = base + direction * rng.uniform(.022, .051) + up * rng.uniform(.001, .012)
        leaves.append(Blade(base, origin, direction, side, up, length * size, width * size,
                            curve * rng.uniform(.77, 1.16), variant, tinge, axis.phase, t))
    return leaves


def leaf_uv(tile, x, t):
    return ((tile % 4 + .50 + .385 * x) / 4, (tile // 4 + .082 + .836 * t) / 4)


def profile_at(t, variant):
    rounded = (.57, .65, .55, .58, .53)[variant]
    fullness = (1.19, 1.03, 1.25, 1.09, 1.19)[variant]
    w = max(0, math.sin(math.pi * t)) ** rounded * (fullness - (2 * fullness - 2) * t)
    drift = .019 * math.sin(t * 8.5 - variant) + .017 * math.sin(t * 17.4 + variant * 1.5)
    return w, drift


@lru_cache(maxsize=15)
def stations(variant, detail):
    ribs = tuple(i / 19 for i in range(1, 19)) if detail else (.20, .50, .79)
    return [(t, *profile_at(t, variant)) for t in (0., *ribs, 1.)]


def blade_mesh(data, blade, weights, *, detail=False, back=False, flat=False):
    start = len(data.vertices)
    rows = stations(blade.variant, detail)
    coords = []
    tile = blade.tile + (8 if back else 0)
    for row, (t, radius, drift) in enumerate(rows):
        base = blade.origin + blade.forward * (blade.length * t)
        base += blade.up * (blade.length * (blade.curve * .28 * math.sin(math.pi * t) - blade.curve * .19 * t**2)
                            - (.00042 if back else 0))
        edge = 0.078 + .066 * math.sin(row * 1.32 + blade.variant)
        width = blade.width * .5
        span = (-1, -.5, 0, .5, 1) if detail else (-1, 1) if flat else (-1, 0, 1)
        for s in span if 0 < row < len(rows) - 1 else (0,):
            spread = drift + s * radius * (1 + math.copysign(.012 + .012 * math.sin(t * 14.0), s))
            shape = spread * width
            fold = blade.up * (-abs(shape) * edge + shape * .11 * math.sin(4.1 * t + blade.variant))
            data.vertices.append(base + blade.side * shape + fold)
            data.colors.append((min(1., base.z / 20.), .91, blade.phase, min(1., .17 + .83 * t)))
            coords.append(leaf_uv(tile, spread, t))
    data.bind_to(weights)

    def face(indices):
        if not back:
            indices = tuple(reversed(indices))
        data.face(tuple(start + i for i in indices), tuple(coords[i] for i in indices))

    columns = len(span)
    for edge in range(columns - 1):
        face((0, 1 + edge, 2 + edge))
    for row in range(len(rows) - 3):
        a = 1 + row * columns
        for edge in range(columns - 1):
            k = a + edge
            if detail:
                face((k, k + columns, k + columns + 1))
                face((k, k + columns + 1, k + 1))
            else:
                face((k, k + columns, k + columns + 1, k + 1))
    end = len(coords) - 1
    for edge in range(columns - 1):
        k = end - columns + edge
        face((k, end, k + 1))


def petiole(data, leaf, weights, detail=False):
    bend = leaf.base.lerp(leaf.origin, .45) - leaf.up * .0036
    axis = Axis.make("Petiole", 5, [(*leaf.base, .00175), (*bend, .00134), (*leaf.origin, .00108)], phase=leaf.phase)
    tube(data, axis, 6 if detail else 4, step=1 if detail else 3)
    data.bind_to(weights)


def silhouette_petiole(data, leaf, weights):
    for cross in (leaf.side, leaf.up):
        start = len(data.vertices)
        data.vertices.extend((leaf.base - cross * .00145, leaf.base + cross * .00145,
                              leaf.origin + cross * .00093, leaf.origin - cross * .00093))
        data.colors.extend(((.3, .83, leaf.phase, .23),) * 4)
        data.face(tuple(range(start, start + 4)), ((.51, .613), (.53, .613), (.53, .655), (.51, .655)))
    data.bind_to(weights)


def sprig(data, node, weights, tile, scale):
    p, direction, _ = node.axis.at(.06)
    end = node.axis.points[-1]
    axis = (end - p).normalized()
    length = (end - p).length * .97 + .22
    side = axis.cross(UP).normalized()
    if side.length < .2:
        side = frame(axis)[0]
    up = side.cross(axis).normalized()
    roll = math.sin(node.axis.phase * math.tau + p.x * .91) * .63
    side = (side + up * roll).normalized()
    u, v = (tile % 4) / 4, (tile // 4) / 2
    start = len(data.vertices)
    coords = []
    # Follow the supporting shoot. Shoulders taper so transparent regions are seldom rasterized.
    for t, width in ((.084, .19), (.30, .41), (.67, .46), (.985, .205)):
        center = p + axis * ((t - .08) * length * (1 + (scale - 1) * .42)) + up * (.052 * math.sin(t * math.pi))
        for s in (-1, 1):
            data.vertices.append(center + side * (s * width * .62 * scale) + up * (.024 * (s * .3 - width)))
            data.colors.append((min(1., center.z / 20.), .83, node.axis.phase, t))
            coords.append((u + (.5 + s * width) / 4, v + t / 2))
    for i in range(3):
        a = i * 2
        ids = (a + 1, a + 3, a + 2, a)
        data.face(tuple(start + j for j in ids), tuple(coords[j] for j in ids))
    data.bind_to(weights)


def fig(data, center, outward, radius, phase, weights, detail=True):
    local, other = frame(outward)
    offset = len(data.vertices)
    count = 24 if detail else 10
    rings = ((-.87, .16), (-.79, .51), (-.62, .74), (-.38, .89), (-.11, 1.0), (.17, .99),
             (.43, .91), (.64, .77), (.77, .52), (.80, .23), (.765, .103))
    for row, (t, r) in enumerate(rings):
        for i in range(count):
            angle = math.tau * i / count
            lobe = 1 + .043 * math.sin(angle * 3 + phase) + .022 * math.cos(angle * 5 - phase)
            data.vertices.append(center + outward * (t * radius) + radius * r * lobe *
                                 (local * math.cos(angle) + other * math.sin(angle)))
            data.colors.append((.32, .72, phase, .28))
    for j in range(len(rings) - 1):
        for i in range(count):
            a = offset + j * count
            k = (i + 1) % count
            u, v = i / count, (i + 1) / count
            y, z = j / len(rings), (j + 1) / len(rings)
            data.face((a + i, a + k, a + count + k, a + count + i), ((u, y), (v, y), (v, z), (u, z)))
    for tip in (False, True):
        middle = len(data.vertices)
        data.vertices.append(center + outward * radius * (.71 if tip else -.88))
        data.colors.append((.32, .72, phase, .28))
        start = offset + count * (len(rings) - 1 if tip else 0)
        for i in range(count):
            j = (i + 1) % count
            y = .998 if tip else .002
            ids = (middle, start + i, start + j) if tip else (middle, start + j, start + i)
            t = (len(rings) - 1) / len(rings) if tip else .002
            data.face(ids, (((i + .5) / count, y), (i / count if tip else (i + 1) / count, t),
                            ((i + 1) / count if tip else i / count, t)))
    data.bind_to(weights)


def fig_pair(data, leaf, weights, rng, detail):
    for s in (-1, 1):
        origin = leaf.base + leaf.side * s * .004 + leaf.up * .0019
        normal = (leaf.side * s * .67 + leaf.up * .63 - leaf.forward * .27).normalized()
        radius = rng.uniform(.0076, .0106)
        fig(data, origin + normal * radius * .90, normal, radius, leaf.phase, weights, detail)


def mesh(data, name, material, collection, rig=None):
    if not data.faces:
        return None
    result = data.object(name, [material], collection)
    if rig:
        skin(result, data.bindings, rig)
    return result


def canopy(profile, levels, skeleton, rig, lods, materials, foliage_module, accessories):
    rng = random.Random(profile["seed"] + 247)
    shots = levels[5]
    low = [n for n in shots if n.axis.name.startswith("SouthArch_01_")]
    showcase = min(low or shots, key=lambda n: n.axis.points[-1].z)
    hero_angles = None
    families = {n.axis.name: [] for n in levels[1]}
    for node in shots:
        p = node
        while p.axis.order > 1:
            p = skeleton.nodes[p.parent]
        families[p.axis.name].append(node)
    totals = {"blades_lod0": 0, "sprigs_lod1": 0, "sprigs_lod2": 0, "syconia_lod0": 0}
    for family, group in families.items():
        blades, lower = BoundMesh(), BoundMesh()
        atlas = [BoundMesh(), BoundMesh()]
        petioles, close_figs = BoundMesh(), BoundMesh()
        for index, node in enumerate(group):
            detailed = node == showcase
            weights = skeleton.weight(node, 1)
            leaves = blade_set(profile, node, rng.randint(0, 2**31 - 1), 7 if detailed else rng.randint(5, 8))
            totals["blades_lod0"] += len(leaves)
            for k, blade in enumerate(leaves):
                blade_mesh(blades if not detailed else lower, blade, weights, detail=detailed, flat=not detailed and blade.origin.z > 8.5)
                if detailed:
                    blade_mesh(lower, blade, weights, detail=True, back=True)
                # Petioles are geometric on the reachable canopy and the fruiting shoot.
                if detailed or node.axis.points[-1].z < 7.0 and index % 8 < 3:
                    petiole(petioles, blade, weights, detailed)
                else:
                    silhouette_petiole(petioles, blade, weights)
                if detailed and k in (0, 2, 4) or index % 37 == 3 and k == 2 and node.axis.points[-1].z < 12:
                    fig_pair(close_figs, blade, weights, rng, detailed)
                    totals["syconia_lod0"] += 2
            if detailed:
                leaf = leaves[2]
                near = leaves[4]
                hero_angles = (leaf.base + leaf.forward * .035, leaf.forward,
                               near.origin + near.forward * near.length * .41, leaf.side)
                end, heading, _ = node.axis.at(1)
                side, up = frame(heading)
                stipule = Blade(end, end, heading, side, side.cross(heading), .022, .0075, .55, 1, 7, node.axis.phase, 1.)
                blade_mesh(lower, stipule, weights, detail=True)
                blade_mesh(lower, stipule, weights, detail=True, back=True)
            variant = rng.randrange(8)
            sprig(atlas[0], node, weights, variant, 1.0)
            totals["sprigs_lod1"] += 1
            if index % 2 == 1:
                sprig(atlas[1], node, weights, variant, 1.34)
                totals["sprigs_lod2"] += 1
        mesh(blades, "Banyan_Blade_" + family + "_LOD0", materials["leaf"], lods[0], rig)
        mesh(lower, "Banyan_Blade_Detail_LOD0", materials["study"], lods[0], rig)
        mesh(petioles, "Banyan_Petiole_" + family + "_LOD0", materials["twig"], lods[0], rig)
        mesh(close_figs, "Banyan_Syconia_" + family + "_LOD0", materials["fig"], lods[0], rig)
        for i, data in enumerate(atlas, 1):
            mesh(data, f"Banyan_Sprig_{family}_LOD{i}", materials["sprig"], lods[i], rig)
    print(f"Banyan: foliage {totals}", flush=True)
    fixed = ((FIXED, 1.),)
    for i, (length, width, curl) in enumerate(profile["leaves"]):
        v = Vector((0, 0, 0))
        stem = Vector((0, .033, 0))
        blade = Blade(v, stem, Vector((0, 1, 0)), Vector((1, 0, 0)), UP, length, width, curl, i, i, 0., .4)
        data = BoundMesh()
        blade_mesh(data, blade, fixed, detail=True)
        blade_mesh(data, blade, fixed, detail=True, back=True)
        mesh(data, f"Module_Leaf_{i + 1:02d}", materials["study"], foliage_module)
        stem_mesh = BoundMesh()
        petiole(stem_mesh, blade, fixed, True)
        mesh(stem_mesh, f"Module_Petiole_{i + 1:02d}", materials["twig"], foliage_module)
    for name, material in (("Accessory_Fig_Ripe", materials["fig"]), ("Accessory_Fig_Green", materials["immature"])):
        data = BoundMesh()
        fig(data, Vector((0, 0, .0075)), UP, .0091, .71, fixed)
        mesh(data, name, material, accessories)
    fallen = BoundMesh()
    blade = Blade(Vector((0, 0, .003)), Vector((.02, 0, .007)), Vector((1, 0, 0)), Vector((0, -1, 0)), UP,
                  .184, .104, .69, 3, 6, .27, .4)
    blade_mesh(fallen, blade, fixed, detail=True)
    blade_mesh(fallen, blade, fixed, detail=True, back=True)
    mesh(fallen, "Accessory_Fallen_Leaf", materials["litter"], accessories)
    return hero_angles, totals
