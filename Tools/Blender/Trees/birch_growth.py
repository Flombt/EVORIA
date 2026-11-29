"""Architectural profile of the single-stemmed Betula pendula hero, in metres."""

from collections import defaultdict
from dataclasses import dataclass
import math
import random

import numpy as np
from mathutils import Vector

from oak_geometry import Axis, UP, frame


@dataclass
class Growth:
    stem: Axis
    roots: list
    boughs: list
    levels: dict
    parent: dict

    @property
    def wood(self):
        return [self.stem, *self.roots, *self.boughs, *(
            axis for level in self.levels.values() for axis in level
        )]


def horizontal(angle):
    return Vector((math.cos(angle), math.sin(angle), 0))


def station_height(station, x, y):
    if station == "flat":
        return 0.0
    if station == "slope":
        return 0.17 * x + 0.09 * y + 0.035 * math.sin(4 * x + y) * math.sin(3 * y)
    if station == "drained":
        gravel_hollow = 0.12 * math.exp(-((x - 0.69) / 0.52) ** 2 - ((y + 0.60) / 0.54) ** 2)
        return 0.045 * math.sin(2.9 * x + y) * math.sin(3.6 * y) - gravel_hollow
    raise ValueError(f"Unknown birch root station: {station}")


def make_roots(profile, station):
    axes = []
    for index, spec in enumerate(profile["roots"]):
        angle = math.radians(spec["azimuth"])
        along, side = horizontal(angle), horizontal(angle + math.pi / 2)
        extent, radius = spec["reach"], spec["radius"]
        guides = []
        for t, compression, depth in ((0, 1, 0.01), (0.22, 0.91, -0.011), (0.46, 0.62, -0.02),
                                      (0.70, 0.37, -0.043), (0.86, 0.19, -0.072), (1, 0.055, -0.108)):
            point = along * (0.05 + t * extent) + side * (spec["curve"] * t**1.5)
            point.z = station_height(station, point.x, point.y) + depth
            guides.append((*point, radius * compression))
        axial = Axis.make(f"Root_{index:02d}", 1, guides, root=True, phase=index / 7)
        axes.append(axial)
        for fork in range(1 + index % 2):
            point, forward, width = axial.at(0.33 + 0.21 * fork)
            out = (forward * 0.76 + side * (0.59 if (index + fork) % 2 else -0.72)).normalized()
            end = point + out * (0.56 + 0.13 * (index % 3))
            end.z = station_height(station, end.x, end.y) - 0.081
            mid = point.lerp(end, 0.51) + side * 0.059
            mid.z = station_height(station, mid.x, mid.y) - 0.020 - 0.016 * fork
            axes.append(Axis.make(f"{axial.name}_{fork}", 2,
                                  [(*point, width * 0.64), (*mid, width * 0.34), (*end, 0.008)],
                                  root=True, phase=axial.phase))
    return axes


def stem_at(stem, height):
    for index in range(len(stem.points) - 1):
        lo, hi = stem.points[index:index + 2]
        if lo.z <= height <= hi.z:
            return lo.lerp(hi, (height - lo.z) / (hi.z - lo.z))
    raise ValueError(f"Bough attaches outside stem: {height:g} m")


def primary_bough(stem, spec, phase):
    p = stem_at(stem, spec["z"])
    phi = math.radians(spec["azimuth"])
    forward, side = horizontal(phi), horizontal(phi + math.pi / 2)
    reach, rise, warp, radius = (spec[k] for k in ("reach", "rise", "curve", "radius"))
    guides = [
        (*(p - forward * radius * 0.25), radius),
        (*(p + forward * (reach * 0.13) + UP * (rise * 0.21) - side * warp * 0.23), radius * 0.80),
        (*(p + forward * (reach * 0.36) + UP * (rise * 0.56) - side * warp * 0.18), radius * 0.57),
        (*(p + forward * (reach * 0.74) + UP * (rise * 0.83) + side * warp * 0.42), radius * 0.33),
        (*(p + forward * reach + UP * rise + side * warp), max(0.0024, radius * 0.055)),
    ]
    return Axis.make(spec["name"], 1, guides, phase=phase)


def within_crown(point, profile):
    # Mild constraint at the envelope. Most axes stay inside it without correction.
    high = profile["height"]
    centre = Vector((0.16 + 0.035 * max(0, point.z - 11), 0.04, 0))
    radial = Vector((point.x, point.y, 0)) - centre
    radius = profile["target_crown_width"] * 0.5
    limit = radius
    limit *= 0.60 + 0.40 * max(0.0, math.sin(math.pi * (min(19.95, max(4.7, point.z)) - 2.8) / 21.2))**0.84
    limit *= 1 + 0.12 * math.sin(math.atan2(radial.y, radial.x) + 0.65)
    if radial.length > limit:
        scaled = centre + radial.normalized() * (limit + 0.28 * (radial.length - limit))
        point.x, point.y = scaled.x, scaled.y
    point.z = min(high + 0.015, point.z)
    return point


def subtree_axis(owner, ordinal, count, order, rng, profile, *, terminal=False):
    starts = {2: 0.25, 3: 0.28, 4: 0.22}
    phase = owner.phase + rng.uniform(-0.16, 0.16)
    start = starts[order]
    t = 1.0 if terminal else start + (0.985 - start) * ((ordinal + rng.uniform(0.19, 0.91)) / count)
    p, direction, radius = owner.at(t)
    out = Vector((direction.x, direction.y, 0))
    if out.length < 0.13:
        out = horizontal(phase * math.tau)
    else:
        out.normalize()
    side = UP.cross(out) * (-1 if ordinal % 2 else 1)
    if order == 2:
        length = rng.uniform(0.53, 1.67) * (1.06 - 0.29 * t)
        length *= min(1.19, owner.lengths[-1] * 0.24)
        out = (out * rng.uniform(0.25, 0.84) + side * rng.uniform(0.67, 1.07)).normalized()
        rise = length * rng.uniform(0.12, 0.85)
        fall = rng.uniform(0.03, 0.49) * length
    elif order == 3:
        length = rng.uniform(0.22, 0.76) * (1.065 - 0.22 * t)
        out = (out * rng.uniform(0.42, 1.02) + side * rng.uniform(0.56, 0.93)).normalized()
        rise = length * rng.uniform(-0.015, 0.26)
        fall = rng.uniform(0.13, 0.80) * length
    else:
        length = rng.uniform(0.095, 0.37) * (1.16 - 0.29 * t)
        out = (out * rng.uniform(0.45, 1.29) + side * rng.uniform(0.19, 0.84)).normalized()
        rise = length * rng.uniform(-0.04, 0.14)
        fall = rng.uniform(0.16, 0.76) * (1.12 if terminal else 0.90)
        fall = min(fall, length * 2.22)
    if terminal:
        out = (out * 0.35 + Vector((direction.x, direction.y, 0)) * 0.65).normalized()
    scale = (0.43, 0.48, 0.53)[order - 2]
    r0 = max((0.0030, 0.00165, 0.00094)[order - 2], radius * scale * rng.uniform(0.75, 1.31))
    r0 = min(r0, (0.045, 0.014, 0.0041)[order - 2])
    start_point = p - out * r0 * 0.25
    drift = side * length * rng.uniform(-0.20, 0.28)
    crest = within_crown(p + out * length * 0.44 + UP * rise * 0.68 - drift * 0.31, profile)
    shoulder = within_crown(p + out * length * 0.78 + UP * (rise - fall * 0.30) + drift * 0.27, profile)
    tip = within_crown(p + out * length + UP * (rise * 0.76 - fall) + drift, profile)
    return Axis.make(f"{owner.name}_{ordinal:02d}", order,
                     [(*start_point, r0), (*crest, r0 * 0.61), (*shoulder, r0 * 0.34),
                      (*tip, max(0.00027, r0 * 0.118))], phase=phase % 1.0)


def grow(profile, station="flat", full=True, overrides=None):
    rng = random.Random(profile["seed"])
    overrides = overrides or {}

    def corrected(axis):
        guides = overrides.get(axis.name)
        return (Axis.make(axis.name, axis.order, guides, phase=axis.phase, root=axis.root)
                if guides else axis)

    stem = corrected(Axis.make("Stem", 0, profile["stem"]))
    boughs = [corrected(primary_bough(stem, spec, rng.random())) for spec in profile["boughs"]]
    roots = [corrected(root) for root in make_roots(profile, station)]
    levels = defaultdict(list)
    parent = {axis.name: stem.name for axis in boughs}
    for root in roots:
        parent[root.name] = root.name.rsplit("_", 1)[0] if root.order == 2 else stem.name
    if full:
        for bough, spec in zip(boughs, profile["boughs"]):
            count = spec["laterals"]
            for i in range(count + 1):
                lateral = corrected(subtree_axis(bough, i, count, 2, rng, profile, terminal=i == count))
                parent[lateral.name] = bough.name
                levels[2].append(lateral)
                twigs = max(2, round(rng.uniform(2.4, 5.8) * spec["density"]))
                for j in range(twigs + 1):
                    twig = subtree_axis(lateral, j, twigs, 3, rng, profile, terminal=j == twigs)
                    parent[twig.name] = lateral.name
                    levels[3].append(twig)
                    shoots = max(2, round(rng.uniform(3.1, 6.1) * spec["density"]))
                    for k in range(shoots):
                        shoot = subtree_axis(twig, k, shoots - 1, 4, rng, profile, terminal=k == shoots - 1)
                        parent[shoot.name] = twig.name
                        levels[4].append(shoot)
    else:
        for bough, spec in zip(boughs, profile["boughs"]):
            count = spec["laterals"]
            for i in range(count + 1):
                lateral = corrected(subtree_axis(bough, i, count, 2, rng, profile, terminal=i == count))
                parent[lateral.name] = bough.name
                levels[2].append(lateral)
    return Growth(stem, roots, boughs, levels, parent)


def pose_record(axis):
    """Anatomy metadata retained on the editable curve and in the source graph."""
    points = np.array(axis.points)
    tangents = np.gradient(points, axis=0)
    tangents /= np.linalg.norm(tangents, axis=1)[:, None]
    ages = [max(0, (1.0 - d / axis.lengths[-1]) * (46 if axis.order == 0 else 16 / axis.order**1.8))
            for d in axis.lengths]
    flex = [0.0 if axis.root else min(1, 0.18 * axis.order + (1 - r / axis.radii[0]) * 0.32)
            for r in axis.radii]
    return {"order": axis.order, "positions_m": points.round(6).tolist(),
            "radii_m": [round(r, 6) for r in axis.radii], "tangents": tangents.round(5).tolist(),
            "relative_age_years": [round(a, 2) for a in ages], "flex": [round(w, 4) for w in flex]}
