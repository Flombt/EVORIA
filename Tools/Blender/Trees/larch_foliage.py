"""Dimorphic shoots, needle surfaces, cone scales and their reduced LOD geometry."""

from dataclasses import dataclass
import math
import random

from mathutils import Vector

from larch_growth import sweep
from oak_geometry import Axis, GOLDEN_ANGLE, UP, frame


SHOOT_LENGTH = 0.29
CARD_START, CARD_END, CARD_HALF_WIDTH = -0.041, 0.336, 0.059
ATLAS_WIDTH, ATLAS_HEIGHT, TILE = 2048, 1024, (512, 256)
PAD = 7


@dataclass
class Needle:
    fraction: float
    offset: Vector
    heading: Vector
    length: float
    width: float
    bend: float
    rosette: bool

    def lines(self, root):
        return [root + self.heading * (self.length * t) - UP * (t * t * self.bend * self.length)
                for t in (0, 0.36, 0.72, 1.0)]


def templates():
    results = []
    for variant in range(4):
        rng = random.Random(7132 + variant)
        spurs = []
        leaves = []
        count = (7, 8, 8, 6)[variant]
        for i in range(count):
            f = 0.095 + 0.63 * (i + rng.uniform(0.17, 0.86)) / count
            angle = i * GOLDEN_ANGLE + rng.uniform(-0.48, 0.48)
            outward = Vector((0, math.cos(angle), math.sin(angle)))
            outward.z += 0.24
            outward.normalize()
            stump = outward * rng.uniform(0.0034, 0.0082)
            spurs.append((f, stump))
            b, c = frame(outward)
            number = rng.randint(28, 40)
            for j in range(number):
                azimuth = j * GOLDEN_ANGLE + rng.uniform(-0.31, 0.31)
                ring = b * math.cos(azimuth) + c * math.sin(azimuth)
                direction = (outward * rng.uniform(0.47, 1.06) + ring).normalized()
                root = stump + ring * rng.uniform(0.0004, 0.0016)
                leaves.append(Needle(f, root, direction, rng.uniform(0.017, 0.038),
                                     rng.uniform(0.00056, 0.00102), rng.uniform(0.10, 0.37), True))
        for j in range((21, 16, 18, 20)[variant]):
            f = 0.74 + 0.25 * j / 20
            angle = j * GOLDEN_ANGLE + rng.uniform(-0.29, 0.29)
            direction = Vector((rng.uniform(0.66, 1.46), math.cos(angle), math.sin(angle))).normalized()
            offset = Vector((0, math.cos(angle), math.sin(angle))) * 0.00075
            leaves.append(Needle(f, offset, direction, rng.uniform(0.014, 0.030),
                                 rng.uniform(0.00055, 0.00096), rng.uniform(0.045, 0.20), False))
        results.append((spurs, leaves))
    return results


def atlas_card(variant, side, u, v):
    return ((variant * TILE[0] + PAD + u * (TILE[0] - 2 * PAD)) / ATLAS_WIDTH,
            ((side + 1) * TILE[1] + PAD + v * (TILE[1] - 2 * PAD)) / ATLAS_HEIGHT)


def needle_uv(variant, along, face, side):
    return ((variant * TILE[0] + 18 + along * (TILE[0] - 36)) / ATLAS_WIDTH,
            (12 + 26 * face + 20 * side) / ATLAS_HEIGHT)


def shoot_frame(tangent, spin):
    across = UP.cross(tangent).normalized()
    up = tangent.cross(across)
    return across * math.cos(spin) + up * math.sin(spin), up * math.cos(spin) - across * math.sin(spin)


def transform(local, forward, across, above):
    return forward * local.x + across * local.y + above * local.z


def motion(crown, shoot):
    branch = crown.boughs[shoot.bough]
    parent = shoot.axis.points[0]
    flex = min(1, max(0.20, (parent - branch.points[0]).length / branch.lengths[-1]))
    return flex, branch.phase


def needle_solid(data, needle, axis, variant, spin, skin):
    p, tangent, _ = axis.at(needle.fraction)
    across, above = shoot_frame(tangent, spin)
    points = needle.lines(needle.offset)
    base = len(data.vertices)
    profile = ((-0.5, -0.065), (0.0, 0.17), (0.5, -0.065), (0.0, -0.225))
    widths = (0.40, 1.0, 0.78, 0.095)
    for i, point in enumerate(points):
        heading = (points[min(3, i + 1)] - points[max(0, i - 1)]).normalized()
        left = UP.cross(heading).normalized()
        top = heading.cross(left)
        for side, depth in profile:
            pos = point + (left * side + top * depth) * (widths[i] * needle.width)
            data.point(p + transform(pos, tangent, across, above), *skin)
    for i in range(3):
        for edge in range(4):
            j = (edge + 1) % 4
            data.face((base + i * 4 + edge, base + (i + 1) * 4 + edge,
                       base + (i + 1) * 4 + j, base + i * 4 + j),
                      (needle_uv(variant, i / 3, edge, 0), needle_uv(variant, (i + 1) / 3, edge, 0),
                       needle_uv(variant, (i + 1) / 3, edge, 1), needle_uv(variant, i / 3, edge, 1)))
    for ring, order in ((base, (0, 1, 2, 3)), (base + 12, (3, 2, 1, 0))):
        data.face(tuple(ring + i for i in order),
                  tuple(needle_uv(variant, (ring - base) / 12 + (i % 2) * 0.001, i // 2, i % 2) for i in order))


def foliage_cards(data, shoot, skin, plane_count):
    axis = shoot.axis
    for k in range(plane_count):
        base = len(data.vertices)
        tilt = shoot.spin + (0.18 if k == 0 else 1.31)
        for f in (0.0, 0.49, 1.0):
            fraction = (CARD_START + f * (CARD_END - CARD_START)) / SHOOT_LENGTH
            t = min(1, max(0, fraction))
            p, tangent, _ = axis.at(t)
            across, _ = shoot_frame(tangent, tilt)
            center = p + tangent * ((fraction - t) * axis.lengths[-1])
            width = CARD_HALF_WIDTH * (1.05 if plane_count > 1 else 1.08)
            data.point(center - width * across, *skin)
            data.point(center + width * across, *skin)
        for i, (a, b) in enumerate(((0, 0.49), (0.49, 1.0))):
            row = base + i * 2
            data.face((row, row + 2, row + 3, row + 1),
                      (atlas_card(shoot.variant, k, a, 0), atlas_card(shoot.variant, k, b, 0),
                       atlas_card(shoot.variant, k, b, 1), atlas_card(shoot.variant, k, a, 1)))


def cone(data, base, axis, scale, phase, material, skin=(-2, 0, 0), detail=True, immature=False):
    rng = random.Random(round(phase * 1e6))
    right, up = frame(axis)
    length = (0.024 if immature else 0.032) * scale
    radius = length * 0.34
    core = Axis.make("ConeAxis", 3, [
        (*base, radius * 0.19),
        (*(base + axis * (length * 0.31)), radius * 0.53),
        (*(base + axis * (length * 0.73)), radius * 0.46),
        (*(base + axis * (length * 0.91)), radius * 0.11),
    ], phase=phase)
    sweep(data, core, 7, length * 0.40, material, skin[0], skin[1])
    count = 32 if detail else 12
    for j in range(count):
        f = 0.15 + j / count * 0.79
        angle = j * GOLDEN_ANGLE + phase * math.tau
        outward = math.cos(angle) * right + math.sin(angle) * up
        cross = axis.cross(outward)
        section = radius * (math.sin(math.pi * (f * 0.98 + 0.032)) ** 0.71)
        start = base + axis * (length * f) + outward * section * 0.37
        rise = length * rng.uniform(0.18, 0.23) * (1.12 - 0.71 * f)
        spread = section * rng.uniform(0.33, 0.53) * (1.12 if detail else 1.48)
        protrusion = section * (0.51 if immature else rng.uniform(0.56, 0.72))
        offset = len(data.vertices)
        rows = 4 if detail else 1
        columns = 5 if detail else 3
        for row in range(rows + 1):
            t = row / rows
            for column in range(columns):
                k = 2 * column / (columns - 1) - 1
                shank = 0.22 + 0.78 * math.sin(t * 2.16)
                p = start + axis * (rise * (t - 0.29 * t**3 * k**2))
                p += outward * (protrusion * t**0.72 - k**2 * section * 0.19 * t)
                p += cross * (spread * k * shank)
                data.point(p, *skin)
        uvx = 0.26 + rng.uniform(0, 0.31)
        for row in range(rows):
            t0 = 0.2 + row / rows * 0.55
            t1 = t0 + 0.55 / rows
            for k in range(columns - 1):
                vi = offset + row * columns + k
                s0, s1 = uvx + k * 0.26 / (columns - 1), uvx + (k + 1) * 0.26 / (columns - 1)
                data.face((vi, vi + 1, vi + columns + 1, vi + columns),
                          ((s0, t0), (s1, t0), (s1, t1), (s0, t1)), material)
