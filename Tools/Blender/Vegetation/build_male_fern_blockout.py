"""Build EVORIA's metric Dryopteris filix-mas adult crown and its inspection scenes.

Run with Blender --background --factory-startup --python-exit-code 1
--python build_male_fern_blockout.py -- --output <folder> [--render].
"""

from __future__ import annotations

import argparse
from bisect import bisect_right
from dataclasses import dataclass
import json
from math import cos, exp, floor, pi, radians, sin, tau
from pathlib import Path
import random
import sys

import bpy
from mathutils import Matrix, Vector
from mathutils.geometry import closest_point_on_tri


ASSET = "FLORA_MALE_FERN_BLOCKOUT_01"
TAXON = "Dryopteris filix-mas"
SEED = 721049
COLUMNS = (-1.0, -0.53, 0.0, 0.53, 1.0)
Z_AXIS = Vector((0, 0, 1))


def clamp(value, low=0.0, high=1.0):
    return min(high, max(low, value))


def smooth(value):
    value = clamp(value)
    return value * value * (3 - 2 * value)


class Surface:
    def __init__(self, veins=False):
        self.points = []
        self.vein_mask = [] if veins else None
        self.uv = []
        self.faces = []
        self.slots = []

    def point(self, point, u, v, vein=0.0):
        self.points.append(point)
        self.uv.append((u, v))
        if self.vein_mask is not None:
            self.vein_mask.append(vein)
        return len(self.points) - 1

    def face(self, indices, slot):
        self.faces.append(indices)
        self.slots.append(slot)

    def object(self, name, collection, materials):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.points, [], self.faces)
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        collection.objects.link(obj)
        for material in materials:
            mesh.materials.append(material)
        mesh.polygons.foreach_set("material_index", self.slots)
        mesh.polygons.foreach_set("use_smooth", [True] * len(self.faces))
        uv = mesh.uv_layers.new(name="Blockout")
        # UVs describe organ-local position. The source has no production atlas.
        uv_data = (v for face in self.faces for i in face for v in self.uv[i])
        uv.uv.foreach_set("vector", list(uv_data))
        if self.vein_mask is not None:
            attr = mesh.attributes.new("VeinMask", "FLOAT", "POINT")
            attr.data.foreach_set("value", self.vein_mask)
        return obj


@dataclass(frozen=True)
class Frame:
    point: Vector
    tangent: Vector
    across: Vector
    normal: Vector


@dataclass(frozen=True)
class FrondSpec:
    azimuth: float
    length: float
    base_slope: float
    tip_slope: float
    pairs: int
    fertile: bool = False


SPECS = (
    FrondSpec(4, 0.94, 72, -35, 27),
    FrondSpec(49, 0.98, 61, -24, 28, True),
    FrondSpec(87, 0.82, 70, -32, 24),
    FrondSpec(123, 0.90, 77, -33, 27),
    FrondSpec(159, 0.87, 64, -40, 25, True),
    FrondSpec(220, 0.96, 65, -29, 28),
    FrondSpec(252, 0.82, 73, -26, 24),
    FrondSpec(313, 0.89, 69, -43, 25, True),
    FrondSpec(30, 0.75, 82, 5, 24),
    FrondSpec(105, 0.84, 86, 21, 26, True),
    FrondSpec(187, 0.71, 82, 10, 23),
    FrondSpec(241, 0.73, 87, 12, 25),
    FrondSpec(329, 0.62, 83, -10, 22),
)


class FrondAxis:
    def __init__(self, spec, randomizer, inner):
        self.spec = spec
        self.azimuth = radians(spec.azimuth) + randomizer.uniform(-0.07, 0.07)
        self.turn = randomizer.uniform(-0.20, 0.20)
        self.roll = randomizer.uniform(-0.18, 0.18)
        self.stipe = randomizer.uniform(0.213, 0.243)
        self.steps = 112
        radius = randomizer.uniform(0.008, 0.019) if inner else randomizer.uniform(0.025, 0.038)
        base = Vector((cos(self.azimuth) * radius, sin(self.azimuth) * radius, randomizer.uniform(0.004, 0.012)))
        self.points = [base]
        for index in range(self.steps):
            tangent, _ = self.orientation((index + 0.5) / self.steps)
            self.points.append(self.points[-1] + tangent * spec.length / self.steps)

    def orientation(self, position):
        inclination = radians(self.spec.base_slope + (self.spec.tip_slope - self.spec.base_slope) *
                              smooth((position + 0.09) / 1.09))
        yaw = self.azimuth + self.turn * smooth(position)
        tangent = Vector((cos(inclination) * cos(yaw), cos(inclination) * sin(yaw), sin(inclination)))
        across = Vector((-sin(yaw), cos(yaw), 0.0))
        normal = tangent.cross(across)
        roll = self.roll * sin(position * pi) + 0.12 * sin(position * tau) * position
        return tangent, across * cos(roll) + normal * sin(roll)

    def frame(self, position):
        index = min(self.steps - 1, floor(position * self.steps))
        blend = position * self.steps - index
        tangent, across = self.orientation(position)
        return Frame(self.points[index].lerp(self.points[index + 1], blend),
                     tangent, across, tangent.cross(across))


def tube(mesh, frame_at, radius_at, segments, sides, slot):
    rows = []
    for index in range(segments + 1):
        position = index / segments
        frame = frame_at(position)
        radius = radius_at(position)
        row = []
        for side in range(sides):
            angle = tau * side / sides
            radial = frame.across * cos(angle) + frame.normal * sin(angle)
            row.append(mesh.point(frame.point + radial * radius, position, side / sides))
        rows.append(row)
    for index in range(segments):
        for j in range(sides):
            next_j = (j + 1) % sides
            mesh.face((rows[index][j], rows[index][next_j],
                       rows[index + 1][next_j], rows[index + 1][j]), slot)
    mesh.face(tuple(reversed(rows[0])), slot)
    mesh.face(tuple(rows[-1]), slot)


class Pinna:
    def __init__(self, frame, side, length, half_width, randomizer):
        self.base = frame
        self.side = side
        self.length = length
        self.half_width = half_width
        self.sweep = randomizer.uniform(0.08, 0.25)
        self.roll = randomizer.uniform(-0.15, 0.13)
        self.droop = randomizer.uniform(0.018, 0.072)
        self.tip_scale = randomizer.uniform(0.87, 1.11)
        self.lobes = max(2, round(length / randomizer.uniform(0.0062, 0.0075)))
        self.variation = [randomizer.uniform(0.87, 1.13) for _ in range(self.lobes + 1)]
        self.sections = self.lobes * 10
        self.grid = []

    def frame(self, position):
        base = self.base
        outward = base.across * self.side
        q = position
        point = base.point + self.length * (
            outward * (q * (0.98 - 0.13 * q))
            + base.tangent * (self.sweep * q + 0.27 * q**2)
            + base.normal * (0.083 * sin(pi * q) - self.droop * q**2)
        )
        tangent = (outward * (0.98 - 0.26 * q)
                   + base.tangent * (self.sweep + 0.54 * q)
                   + base.normal * (0.083 * pi * cos(pi * q) - 2 * self.droop * q)).normalized()
        across = base.normal.cross(tangent).normalized()
        normal = tangent.cross(across)
        roll = self.roll * sin(pi * q)
        across = across * cos(roll) + normal * sin(roll)
        return Frame(point, tangent, across, tangent.cross(across))

    def phase(self, q, side):
        return clamp(q * self.lobes + (0.15 if side > 0 else 0.0), 0, self.lobes - 0.00001)

    def point(self, q, v, frame):
        phase = self.phase(q, v)
        lobe_index = int(phase)
        inner = phase - lobe_index
        roundness = max(0.0, 1 - (2 * inner - 1)**4)**0.65
        lobe = roundness * (1.0 + 0.065 * sin(tau * 2.6 * inner) * roundness)
        envelope = (0.65 + 0.53 * smooth(q / 0.25)) * (1.0 - q)**0.61
        join = 0.10 + 0.46 * smooth((q - 0.52) / 0.43)
        width = (0.00023 + self.half_width * envelope * self.variation[lobe_index] *
                 (join + (1 - join) * lobe))
        if q < 0.034:
            width *= 0.14 + 0.86 * smooth(q / 0.034)
        camber = width * (0.024 - 0.112 * abs(v)**1.54) * sin(pi * q)
        lean = abs(v) * self.half_width * 0.16 * sin(pi * q)
        return frame.point + frame.tangent * lean + frame.across * width * v + frame.normal * camber

    def add_blade(self, mesh, slot):
        self.first_face = len(mesh.faces)
        indices = []
        for j in range(self.sections + 1):
            q = j / self.sections
            frame = self.frame(q)
            row = [self.point(q, v, frame) for v in COLUMNS]
            self.grid.append(row)
            indices_row = []
            for point, v in zip(row, COLUMNS):
                phase = self.phase(q, v)
                proximity = exp(-((phase % 1 - 0.49) / 0.115)**2)
                vein = 0.36 if v == 0 else 0.30 * proximity * abs(v)**0.4 * (1 - abs(v))**0.5
                indices_row.append(mesh.point(point, q, 0.5 * (v + 1), vein))
            indices.append(indices_row)
        for j, row in enumerate(indices[:-1]):
            beyond = indices[j + 1]
            for k in range(len(COLUMNS) - 1):
                mesh.face((row[k], beyond[k], beyond[k + 1]), slot)
                mesh.face((row[k], beyond[k + 1], row[k + 1]), slot)

    def patch(self, q, v):
        y = min(int(q * self.sections), self.sections - 1)
        x = min(bisect_right(COLUMNS, v) - 1, len(COLUMNS) - 2)
        u = q * self.sections - y
        w = (v - COLUMNS[x]) / (COLUMNS[x + 1] - COLUMNS[x])
        base = self.grid[y][x]
        opposite = self.grid[y + 1][x + 1]
        if u >= w:
            other = self.grid[y + 1][x]
            point = base * (1 - u) + other * (u - w) + opposite * w
            normal = (other - base).cross(opposite - base).normalized()
        else:
            other = self.grid[y][x + 1]
            point = base * (1 - w) + opposite * u + other * (w - u)
            normal = (opposite - base).cross(other - base).normalized()
        face_index = self.first_face + 2 * (y * (len(COLUMNS) - 1) + x) + int(u < w)
        return point, normal, face_index

    def add_sori(self, mesh, randomizer):
        contacts = []
        for side in (-1, 1):
            phase = 0.15 if side > 0 else 0
            for lobe in range(1, self.lobes - 2):
                if randomizer.random() < 0.12:
                    continue
                rows = 2 if lobe < self.lobes * 0.71 else 1
                for layer in range(rows):
                    v = side * (0.40 + layer * 0.24 + randomizer.uniform(-0.04, 0.04))
                    for bank in (-1, 1):
                        center = lobe + 0.48 - phase + bank * 0.139
                        q = (center + randomizer.uniform(-0.028, 0.028)) / self.lobes
                        point, normal, face_index = self.patch(q, v)
                        radius = randomizer.uniform(0.00054, 0.00082)
                        tangent = self.frame(q).tangent
                        add_sorus(mesh, point, -normal, tangent, radius, randomizer)
                        contacts.append((point - normal * 0.00033, face_index, radius * 2))
        return contacts


def add_sorus(mesh, point, outward, tangent, radius, randomizer):
    along = (tangent - outward * tangent.dot(outward)).normalized()
    across = outward.cross(along)
    sides = 12
    attach = point + outward * 0.000025
    lower, upper = [], []
    for index in range(sides):
        angle = index * tau / sides
        radial = along * cos(angle) + across * sin(angle)
        lower.append(mesh.point(attach + radial * radius, 0, index / sides))
        upper.append(mesh.point(attach + radial * (radius * 0.82) + outward * 0.00023, 1, index / sides))
    center = mesh.point(attach + outward * 0.00026, 0.5, 0.5)
    tone = randomizer.randrange(3)
    for i in range(sides):
        j = (i + 1) % sides
        mesh.face((lower[i], lower[j], upper[j], upper[i]), tone)
        mesh.face((upper[i], upper[j], center), tone)

    # Flattened, reniform indusium. The round outline of the sorus stays visible.
    if randomizer.random() < 0.70:
        turn = randomizer.uniform(0, tau)
        rim = []
        lobed_rim = 16
        for index in range(lobed_rim):
            angle = index * tau / lobed_rim
            radial = along * cos(angle + turn) + across * sin(angle + turn)
            notch = 1.0 - 0.83 * max(0.0, cos(angle))**6
            rim.append(mesh.point(attach + radial * (radius * 0.83 * notch) +
                                  outward * 0.000265, 0, index / lobed_rim))
        cap = mesh.point(attach - (along * cos(turn) + across * sin(turn)) * radius * 0.22
                         + outward * 0.00034, 0.5, 0.5)
        for i in range(lobed_rim):
            mesh.face((rim[i], rim[(i + 1) % lobed_rim], cap), 3)


def add_stipe_scales(mesh, axis, randomizer):
    for index in range(45):
        q = 0.004 + randomizer.random()**2 * axis.stipe * 1.12
        frame = axis.frame(q)
        azimuth = index * 2.39996
        radial = frame.across * cos(azimuth) + frame.normal * sin(azimuth)
        lateral = frame.tangent.cross(radial)
        root = frame.point + radial * (0.0052 * (1 - q)**1.35)
        length = randomizer.uniform(0.004, 0.010) * (1 - q)
        width = length * randomizer.uniform(0.17, 0.31)
        points = (
            root, root + frame.tangent * length * 0.35 + lateral * width + radial * 0.0005,
            root + frame.tangent * length * 0.99 + lateral * width * 0.14 + radial * 0.0014,
            root + frame.tangent * length * 0.48 - lateral * width * 0.74 + radial * 0.0008,
        )
        mesh.face(tuple(mesh.point(p, i / 3, 0.5) for i, p in enumerate(points)), randomizer.randrange(3))


def colour_slot(number, index, side):
    return (number * 3 + index // 6 + (side > 0)) % 8


def add_frond(number, spec, collection, materials):
    randomizer = random.Random(SEED + number * 1009)
    axis = FrondAxis(spec, randomizer, number >= 9)
    branches, blade, scales, sori = Surface(), Surface(veins=True), Surface(), Surface()
    tube(branches, axis.frame, lambda q: 0.00038 + 0.0051 * (1 - q)**1.43, 74, 9, 0)
    add_stipe_scales(scales, axis, randomizer)
    contacts = []
    pinnae = []
    longest_width = randomizer.uniform(0.138, 0.157) * spec.length
    for pair in range(spec.pairs):
        fraction = pair / spec.pairs
        for side in (-1, 1):
            step = (pair + 0.44 + randomizer.uniform(-0.09, 0.09) + side * 0.15) / (spec.pairs + 0.12)
            position = axis.stipe + (1 - axis.stipe) * step
            length_profile = (0.46 + 0.65 * smooth(fraction / 0.27)) * (1 - fraction)**0.87
            pinna_length = longest_width * length_profile * randomizer.uniform(0.90, 1.10) + 0.0033
            width = min(pinna_length * 0.179, 0.0148) * randomizer.uniform(0.87, 1.11)
            pinna = Pinna(axis.frame(position), side, pinna_length, width, randomizer)
            pinna.add_blade(blade, colour_slot(number, pair, side))
            tube(branches, pinna.frame, lambda q: 0.00010 + width * 0.070 * (1 - q)**1.5, 13, 5, 1)
            if spec.fertile and 0.24 < fraction < 0.86 and pinna.lobes >= 7:
                contacts.extend(pinna.add_sori(sori, randomizer))
            pinnae.append((pair, side, pinna))
    # Final narrow terminal division centered on the rachis instead of an abrupt fork.
    tip_frame = axis.frame(0.968)
    tip = Pinna(Frame(tip_frame.point, -tip_frame.across, tip_frame.tangent, tip_frame.normal),
                1, spec.length * 0.037, 0.0025, randomizer)
    tip.add_blade(blade, colour_slot(number, spec.pairs, 0))

    tag = f"Frond_{number:02d}"
    group = bpy.data.collections.new(tag)
    collection.children.link(group)
    axis_object = branches.object(f"{tag}_Stipe_Rachis_Rachillae", group, materials["axes"])
    blade_object = blade.object(f"{tag}_Pinnae", group, materials["blade"])
    scales_object = scales.object(f"{tag}_Stipe_Scales", group, materials["scales"])
    items = [axis_object, blade_object, scales_object]
    if contacts:
        items.append(sori.object(f"{tag}_Sori_Indusia", group, materials["sori"]))
    blade_object["taxon"] = TAXON
    blade_object["primary_pinna_pairs"] = spec.pairs
    blade_object["frond_axis_length_m"] = spec.length
    blade_object["fertile"] = bool(contacts)
    return axis, items, blade, pinnae, contacts





def material(name, color, roughness, underside=None):
    result = bpy.data.materials.new(name)
    result.diffuse_color = (*color, 1)
    result.use_nodes = True
    nodes = result.node_tree.nodes
    shader = nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Specular IOR Level"].default_value = 0.26
    if underside is not None:
        links = result.node_tree.links
        geometry = nodes.new("ShaderNodeNewGeometry")
        mix = nodes.new("ShaderNodeMixRGB")
        mix.inputs[1].default_value = (*color, 1)
        mix.inputs[2].default_value = (*underside, 1)
        links.new(geometry.outputs["Backfacing"], mix.inputs[0])
        vein_attribute = nodes.new("ShaderNodeAttribute")
        vein_attribute.attribute_name = "VeinMask"
        vein_mix = nodes.new("ShaderNodeMixRGB")
        vein_mix.inputs[2].default_value = (0.23, 0.295, 0.055, 1)
        links.new(vein_attribute.outputs["Fac"], vein_mix.inputs[0])
        links.new(mix.outputs[0], vein_mix.inputs[1])
        links.new(vein_mix.outputs[0], shader.inputs["Base Color"])
        shader.inputs["Subsurface Weight"].default_value = 0.065
        shader.inputs["Subsurface Scale"].default_value = 0.003
    return result


def plant_materials():
    greens = ((0.033, 0.099, 0.009), (0.028, 0.091, 0.010),
              (0.044, 0.121, 0.015), (0.032, 0.107, 0.009),
              (0.046, 0.126, 0.013), (0.054, 0.139, 0.014),
              (0.032, 0.098, 0.012), (0.040, 0.116, 0.014))
    return {
        "blade": [
            material(f"Blade_{i + 1:02d}", green, 0.59,
                     (green[0] * 1.21, green[1] * 1.13, green[2] * 1.75))
            for i, green in enumerate(greens)
        ],
        "axes": [material("Stipe_Straw_Olive", (0.147, 0.197, 0.035), 0.57),
                 material("Rachilla_Green", (0.116, 0.174, 0.026), 0.60)],
        "scales": [material("Scale_Pale_Brown", (0.29, 0.155, 0.058), 0.74),
                   material("Scale_Amber", (0.34, 0.202, 0.074), 0.70),
                   material("Scale_Faded", (0.22, 0.123, 0.048), 0.77)],
        "sori": [material("Sorus_Rust", (0.31, 0.102, 0.035), 0.68),
                 material("Sorus_Brown", (0.16, 0.052, 0.023), 0.73),
                 material("Sorus_Ochre", (0.32, 0.160, 0.052), 0.68),
                 material("Indusium_Tan", (0.255, 0.201, 0.072), 0.72)],
        "core": [material("Rhizome_Dark", (0.082, 0.049, 0.021), 0.82)],
    }


def add_rhizome(collection, materials):
    surface = Surface()
    rings = [(-0.028, 0.028), (-0.010, 0.043), (0.014, 0.046), (0.036, 0.038), (0.055, 0.018)]
    sides = 28
    rows = []
    for z, width in rings:
        row = []
        for i in range(sides):
            angle = i * tau / sides
            r = width * (1 + 0.055 * sin(5 * angle) + 0.045 * cos(11 * angle))
            point = Vector((r * cos(angle), r * sin(angle), z + 0.0027 * cos(3 * angle)))
            row.append(surface.point(point, i / sides, (z + 0.028) / 0.083))
        rows.append(row)
    for j, row in enumerate(rows[:-1]):
        for i in range(sides):
            k = (i + 1) % sides
            surface.face((row[i], row[k], rows[j + 1][k], rows[j + 1][i]), 0)
    surface.face(tuple(reversed(rows[0])), 0)
    surface.face(tuple(rows[-1]), 0)
    return surface.object("Rhizome_Visible_Block", collection, materials["core"])


def audit_sori(blade, contacts):
    if not contacts:
        return None
    count = 0
    furthest = 0.0
    for course_point, face_index, _ in contacts:
        a, b, c = (blade.points[i] for i in blade.faces[face_index])
        hit = closest_point_on_tri(course_point, a, b, c)
        normal = (b - a).cross(c - a).normalized()
        offset = course_point - hit
        furthest = max(offset.length, furthest)
        if offset.dot(normal) < -0.00008 and offset.length <= 0.00045:
            count += 1
    if count != len(contacts):
        raise ValueError(f"Sori on unexpected surface: {len(contacts) - count} / {len(contacts)}")
    return {"count": count, "largest_contact_offset_mm": round(furthest * 1000, 3),
            "diameter_range_mm": [round(fn(v[2] for v in contacts) * 1000, 3) for fn in (min, max)]}


def world_box(objects):
    return [obj.matrix_world @ Vector(corner) for obj in objects if obj.type == "MESH" for corner in obj.bound_box]


def frame_camera(collection, name, direction, up, aspect, points, margin):
    toward_camera = Vector(direction).normalized()
    vertical = (Vector(up) - toward_camera * Vector(up).dot(toward_camera)).normalized()
    horizontal = vertical.cross(toward_camera)
    coordinates = [(p.dot(horizontal), p.dot(vertical), p.dot(toward_camera)) for p in points]
    low = [min(row[i] for row in coordinates) for i in range(3)]
    high = [max(row[i] for row in coordinates) for i in range(3)]
    mid = [(a + b) / 2 for a, b in zip(low, high)]
    width = max(high[0] - low[0], aspect * (high[1] - low[1])) * margin
    center = horizontal * mid[0] + vertical * mid[1] + toward_camera * mid[2]
    return fixed_camera(collection, name, toward_camera, vertical, center, width, (high[2] - low[2]) * 0.5)


def fixed_camera(collection, name, toward_camera, up, target, width, depth=0.0):
    horizontal = up.cross(toward_camera).normalized()
    vertical = toward_camera.cross(horizontal)
    rotation = Matrix((horizontal, vertical, toward_camera)).transposed().to_quaternion()
    data = bpy.data.cameras.new(name)
    data.type = "ORTHO"
    data.ortho_scale = width
    data.sensor_fit = 'HORIZONTAL'
    data.clip_start = 0.001
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.location = target + toward_camera * (max(0.28, width * 1.4) + depth)
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = rotation
    return obj


def lamp(collection, name, location, aim, power, size):
    data = bpy.data.lights.new(name, type="AREA")
    data.energy = power
    data.shape = "DISK"
    data.size = size
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (Vector(aim) - obj.location).to_track_quat("-Z", "Y").to_euler()


def configure_scene(scene, transparent):
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    world = bpy.data.worlds.new(f"{scene.name} World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.58, 0.62, 0.66, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.29
    scene.world = world
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 5
    scene.render.film_transparent = transparent
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA" if transparent else "RGB"
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    setup = bpy.data.collections.new(f"{scene.name} - Cameras and Lights")
    scene.collection.children.link(setup)
    return setup


def render_device(scenes):
    preferences = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX", "CUDA"):
        try:
            preferences.compute_device_type = backend
            preferences.get_devices()
            usable = [device for device in preferences.devices if device.type == backend]
        except (RuntimeError, TypeError):
            usable = []
        if usable:
            for device in preferences.devices:
                device.use = device in usable
            for scene in scenes:
                scene.cycles.device = "GPU"
            return backend
    return "CPU"


def remove_startup_objects():
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for collection in list(bpy.data.collections):
        bpy.data.collections.remove(collection)


def build(output, render, only_view):
    remove_startup_objects()
    scene = bpy.context.scene
    scene.name = "Adult Crown"
    setup = configure_scene(scene, transparent=False)
    crown = bpy.data.collections.new(ASSET)
    scene.collection.children.link(crown)
    datum = bpy.data.objects.new("Crown_Datum_1m", None)
    datum.empty_display_size = 0.08
    crown.objects.link(datum)
    datum["stable_id"] = "flora-dryopteris-filix-mas"
    datum["status"] = "adult_blockout"
    datum["seed"] = SEED
    datum["datum"] = "Soil contact plane at Z=0 m; rhizome continues below datum."
    materials = plant_materials()
    core = add_rhizome(crown, materials)
    core.parent = datum
    plant_items = [core]
    controls = []
    specimen = None

    for number, spec in enumerate(SPECS, 1):
        axis, items, blade, pinnae, contacts = add_frond(number, spec, crown, materials)
        group = bpy.data.collections[f"Frond_{number:02d}"]
        holder = bpy.data.objects.new(f"Frond_{number:02d}_Pivot", None)
        group.objects.link(holder)
        holder.empty_display_size = 0.020
        holder.parent = datum
        holder.location = axis.points[0]
        # Put each organ mesh in stipe-base local coordinates to keep editing pivots stable.
        shift = -axis.points[0]
        for obj in items:
            obj.data.transform(Matrix.Translation(shift))
            obj.parent = holder
        plant_items.extend(items)

        base_xy = axis.points[0].xy.length
        if base_xy > 0.039 or not 0 <= axis.points[0].z <= 0.020:
            raise ValueError(f"Stipe {number} is outside the rhizome base")
        maximum = max(p[2].length for p in pinnae)
        first = max(p[2].length for p in pinnae if p[0] == 0)
        last = max(p[2].length for p in pinnae if p[0] == spec.pairs - 1)
        if not (0.30 <= spec.length <= 1.20 and 20 <= spec.pairs <= 35 and
                0.20 <= axis.stipe <= 0.25 and first < maximum * 0.65 and last < maximum * 0.22):
            raise ValueError(f"Frond dimensions or pinna taper outside the model targets: {number}")
        controls.append({
            "frond": number, "length_m": spec.length, "pairs": spec.pairs,
            "stipe_fraction": round(axis.stipe, 4), "attachment_radius_m": round(base_xy, 4),
            "first_pinna_relative_length": round(first / maximum, 3),
            "last_pinna_relative_length": round(last / maximum, 3),
            "fertile_side_control": audit_sori(blade, contacts),
        })
        if number == 2:
            focus = next(p[2] for p in pinnae if p[0] == 12 and p[1] == 1)
            specimen = (axis, items, group, focus)

    bpy.context.view_layer.update()
    crown_box = world_box(plant_items)
    box_min = [min(p[i] for p in crown_box) for i in range(3)]
    box_max = [max(p[i] for p in crown_box) for i in range(3)]
    floor = Surface()
    floor_size = 200.0
    floor.face(tuple(floor.point(Vector((x, y, -0.0025)), j / 3, 0.5)
                     for j, (x, y) in enumerate(((-floor_size, -floor_size), (floor_size, -floor_size),
                                                 (floor_size, floor_size), (-floor_size, floor_size)))), 0)
    floor.object("Neutral_Studio_Ground", setup, [material("Studio_Warm_Neutral", (0.59, 0.62, 0.59), 0.82)])
    lamp(setup, "Crown_Key", (-1.5, -2.4, 3.5), (0, 0, 0.35), 370, 2.85)
    lamp(setup, "Crown_Fill", (2.25, -0.1, 2.0), (0, 0, 0.4), 85, 2.1)
    lamp(setup, "Crown_Edge", (0.4, 2.1, 3.1), (0, 0, 0.5), 270, 1.8)
    plant_cameras = [
        ("01-crown", frame_camera(setup, "Crown_Three_Quarter", (1.8, -2.9, 1.83), Z_AXIS,
                                  1500 / 1140, crown_box, 1.17), (1500, 1140)),
        ("02-crown-top", frame_camera(setup, "Crown_Zenith", (0, 0, 1), (0, 1, 0),
                                      1, crown_box, 1.105), (1120, 1120)),
    ]

    study = bpy.data.scenes.new("Frond 02 - Recto Verso")
    study_setup = configure_scene(study, transparent=True)
    axis, sample_objects, sample_collection, focus = specimen
    study.collection.objects.link(datum)
    study.collection.children.link(sample_collection)
    section = axis.frame(0.57)
    camera_normal = section.normal
    camera_up = section.tangent
    outline = world_box(sample_objects)
    # Vertical renders fit the complete frond and use an identical orthographic scale.
    face = frame_camera(study_setup, "Frond_02_Adaxial", camera_normal, camera_up,
                        1020 / 1420, outline, 1.12)
    reverse = frame_camera(study_setup, "Frond_02_Abaxial", -camera_normal, camera_up,
                           1020 / 1420, outline, 1.12)
    crop = focus.frame(0.65)
    macro = fixed_camera(study_setup, "Frond_02_Sori_Macro", -crop.normal, crop.tangent, crop.point, 0.043)
    center = section.point
    lamp(study_setup, "Study_Adaxial_Key", center + camera_normal * 1.3 + section.across * 0.45, center, 95, 1.4)
    lamp(study_setup, "Study_Abaxial_Key", center - camera_normal * 1.19 - section.across * 0.36, center, 90, 1.4)
    lamp(study_setup, "Study_Fill", center + camera_up * 1.25 + section.across * 0.7, center, 65, 1.4)
    study_cameras = [
        ("03-frond-top", face, (1020, 1420)),
        ("04-frond-underside", reverse, (1020, 1420)),
        ("05-sori-macro", macro, (1300, 970)),
    ]

    geometry_count = 0
    for obj in plant_items:
        obj.data.calc_loop_triangles()
        geometry_count += len(obj.data.loop_triangles)
        if any(triangle.area <= 0 for triangle in obj.data.loop_triangles):
            raise ValueError(f"Degenerate triangle in {obj.name}")

    def select_view(stage_scene, camera, size):
        stage_scene.camera = camera
        stage_scene.render.resolution_x, stage_scene.render.resolution_y = size

    select_view(scene, plant_cameras[0][1], plant_cameras[0][2])
    select_view(study, reverse, study_cameras[1][2])
    for editor in bpy.context.screen.areas:
        if editor.type == "VIEW_3D":
            editor.spaces.active.region_3d.view_perspective = "CAMERA"
            editor.spaces.active.overlay.show_overlays = False
    scene["variant"] = "Example adult, midsummer. Four fertile fronds."
    study["provenance"] = "Frond_02 shared from Adult Crown; original meshes, pose, scale, and shader."
    renderer = render_device((scene, study)) if render else "CYCLES"
    output.mkdir(parents=True, exist_ok=True)
    saved = output / f"{ASSET}.blend"
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(saved), compress=True, check_existing=False)

    all_views = [(scene, v) for v in plant_cameras] + [(study, v) for v in study_cameras]
    metrics = {
        "asset": ASSET,
        "taxon": TAXON,
        "seed": SEED,
        "blender": bpy.app.version_string,
        "geometry_triangles": geometry_count,
        "higher_point_m": round(box_max[2], 4),
        "extent_xy_m": [round(box_max[i] - box_min[i], 4) for i in range(2)],
        "fronds": controls,
        "views": {k: {"camera": c.name, "width_m": round(c.data.ortho_scale, 5),
                      "size_px": list(size)} for _, (k, c, size) in all_views},
    }
    result = json.dumps(metrics, ensure_ascii=False, indent=2) + "\n"
    (output / "metrics.json").write_text(result, encoding="utf-8")
    print(f"{ASSET}: {len(controls)} fronds, {geometry_count} triangles; render device {renderer}", flush=True)
    if render:
        for stage_scene, (key, camera, size) in all_views:
            if only_view and key not in only_view:
                continue
            select_view(stage_scene, camera, size)
            stage_scene.render.filepath = str(output / f"{key}.png")
            bpy.ops.render.render(write_still=True, scene=stage_scene.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--view", action="append", choices=(
        "01-crown", "02-crown-top", "03-frond-top", "04-frond-underside", "05-sori-macro"))
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    build(args.output.resolve(), args.render or bool(args.view), args.view)


if __name__ == "__main__":
    main()
