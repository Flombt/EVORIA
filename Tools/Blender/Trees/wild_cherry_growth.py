"""Prunus avium architecture, axial UVs, fused forks and skinning."""

from dataclasses import dataclass
import math
import random

import bpy
import numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree

from oak_geometry import Axis, MeshData, UP, apply, frame, transferred_projection


@dataclass
class Shoot:
    axis: Axis
    parent: 'Shoot | None' = None
    joint: str = 'FixedRoot'
    parent_joint: str = 'FixedRoot'

    def skin(self, distance):
        if self.joint == self.parent_joint:
            return ((self.joint, 1.0),)
        if self.axis.order == 0:
            factor = min(1.0, max(0.0, (distance - 4.8) / 2.6))
        else:
            blend = 0.94 if self.axis.order == 1 else 0.44
            factor = min(1.0, max(0.0, distance / blend))
        if factor == 0.0:
            return ((self.parent_joint, 1.0),)
        if factor == 1.0:
            return ((self.joint, 1.0),)
        return ((self.parent_joint, 1 - factor), (self.joint, factor))


def station_height(station, x, y):
    if station == 'slope':
        return 0.085 * x + 0.046 * y + 0.045 * math.sin(2.2 * x) * math.sin(1.6 * y)
    if station == 'loam':
        return (0.065 * math.sin(x * 1.37) * math.cos(y * 1.41)
                + 0.10 * (math.exp(-((x + 1.1)**2 + (y - 0.48)**2) / 0.58)
                          - math.exp(-((x - 0.80)**2 + (y + 0.82)**2) / 0.82)))
    return 0.0


def roots_for(profile, station):
    return [Shoot(Axis.make('Root_' + name, 1, [
        (x, y, z + station_height(station, x, y) * min(1.0, math.hypot(x, y) / 0.7)
         - 0.048 * min(1.0, max(0.0, (math.hypot(x, y) - 0.26) / 0.63)), radius)
        for x, y, z, radius in points
    ], root=True)) for name, points in profile['roots'].items()]


def within_crown(point, profile, order):
    center = Vector((*profile['crown_center'], 0.0))
    offset = point - center
    span = math.hypot(offset.x, offset.y)
    z = point.z
    # Crown narrows above the spreading middle and keeps an asymmetric lower margin.
    allowed = profile['crown_radius'] * (0.61 + 0.39 * math.exp(-((z - 11.7) / 4.0)**2))
    allowed *= 1.015 + 0.065 * math.cos(math.atan2(offset.y, offset.x) - 1.09)
    if span > allowed:
        factor = (allowed + 0.20 * (span - allowed)) / span
        point.x, point.y = center.x + factor * offset.x, center.y + factor * offset.y
    point.z = min(profile['height'] - 0.055 * (6 - order) - 0.027 * span**2, point.z)
    return point


def grow(profile, station='flat', max_order=5):
    rng = random.Random(profile['seed'])
    trunk = Shoot(Axis.make('Stem', 0, profile['stem']), joint='Wind_Stem')
    boughs = []
    for index, (name, coordinates) in enumerate(profile['limbs'].items()):
        axis = Axis.make(name, 1, coordinates, phase=(0.19 + index * 0.618034) % 1.0)
        boughs.append(Shoot(axis, trunk, 'Wind_Bough_' + name, trunk.joint))
    levels = {1: boughs}
    for order in range(2, max_order + 1):
        level = []
        for parent in levels[order - 1]:
            axis = parent.axis
            count = rng.randint(*profile['branch_children'][order - 2])
            if axis.lengths[-1] < (1.3, 0.79, 0.32, 0.18)[order - 2]:
                count = max(1, count - 2)
            divergence = rng.uniform(2.06, 2.81)
            start = rng.uniform(0.14, 0.29)
            rotation = rng.uniform(0.0, math.tau)
            for index in range(count):
                fraction = start + (0.965 - start) * (index + rng.uniform(0.18, 0.84)) / count
                anchor, tangent, radius = axis.at(fraction)
                left, normal = frame(tangent)
                angle = rotation + index * divergence + rng.uniform(-0.31, 0.32)
                lateral = math.cos(angle) * left + math.sin(angle) * normal
                if order == 2 and index % 3 != 1:
                    lateral = (lateral - UP * lateral.z * 0.43).normalized()
                radial = Vector((anchor.x - 0.26, anchor.y - 0.16, 0.0)).normalized()
                heading = (tangent * rng.uniform(0.43, 0.84) + lateral * rng.uniform(0.70, 1.03)
                           + UP * rng.uniform(0.07, 0.38) + radial * 0.13).normalized()
                base_length, taper = profile['branch_length'][order - 2]
                length = base_length * (axis.lengths[-1] ** taper) * rng.uniform(0.72, 1.25)
                length *= 1.13 - 0.41 * fraction
                if order == 2 and index in (1, count - 2):
                    length *= 1.16
                bend = normal * length * rng.uniform(-0.19, 0.18) + UP * length * rng.uniform(0.025, 0.24)
                end = within_crown(anchor + heading * length + bend, profile, order)
                origin = anchor + lateral * radius * 0.35
                r = max((0.010, 0.0046, 0.0025, 0.0016)[order - 2], radius * rng.uniform(0.38, 0.54))
                guide = [(*origin, r), (*(anchor.lerp(end, 0.36) - 0.27 * bend), 0.72 * r),
                         (*(anchor.lerp(end, 0.71) + 0.13 * bend), r * 0.43),
                         (*end, max(0.00053, r * 0.105))]
                name = f'{axis.name}_{index + 1:02d}'
                phase = (axis.phase * 0.78 + rng.random() * 0.22) % 1.0
                branch = Axis.make(name, order, guide, phase=phase)
                if order == 2:
                    level.append(Shoot(branch, parent, 'Wind_Spray_' + name, parent.joint))
                else:
                    level.append(Shoot(branch, parent, parent.joint, parent.joint))
        levels[order] = level
    return trunk, roots_for(profile, station), levels


class CherryMesh(MeshData):
    def __init__(self):
        super().__init__()
        self.weights = []
        self.environment = []

    def vertex(self, point, skin, phase, stiffness, flutter=0.0, exposure=0.0):
        self.vertices.append(point)
        height = max(0.0, min(1.0, point[2] / 20.0))
        self.colors.append((height**1.55, stiffness, phase, flutter))
        self.weights.append(skin)
        self.environment.append((exposure, height))

    def object(self, name, materials, collection, smooth=True):
        obj = super().object(name, materials, collection, smooth)
        if self.environment:
            set_environment_uv(obj, self.environment)
        return obj


def set_environment_uv(obj, values):
    mesh = obj.data
    uv = mesh.uv_layers.get('EnvironmentUV') or mesh.uv_layers.new(name='EnvironmentUV')
    indices = np.empty(len(mesh.loops), dtype=np.int32)
    mesh.loops.foreach_get('vertex_index', indices)
    uv.uv.foreach_set('vector', np.asarray(values, dtype=np.float32)[indices].ravel())


def sweep(data, shoot, sides, step=1, first=0, last=None, material=0):
    axis = shoot.axis
    last = len(axis.points) - 1 if last is None else last
    rings = [*range(first, last, step), last]
    offset = len(data.vertices)
    turns = max(1, round(math.tau * axis.radii[0] / 1.18))
    shift = (sum(ord(c) for c in axis.name) * 0.07413) % 1.0
    old_right = None
    for index in rings:
        point = axis.points[index]
        tangent = (axis.points[min(index + 1, len(axis.points) - 1)] - axis.points[max(0, index - 1)]).normalized()
        right = frame(tangent)[0] if old_right is None else (old_right - old_right.dot(tangent) * tangent).normalized()
        up = tangent.cross(right)
        old_right = right
        distance = axis.lengths[index]
        skin = shoot.skin(distance)
        for side in range(sides):
            angle = math.tau * side / sides
            foot = max(0.0, 1.0 - max(point.z, 0.0) / 1.8) if axis.order == 0 else 0
            wave = (0.018 * math.sin(3 * angle + 0.32 * distance) + 0.011 * math.cos(5 * angle - 0.6 * distance)
                    + 0.037 * foot * math.sin(7 * angle + 0.42 * distance))
            radial = right * math.cos(angle) + up * (math.sin(angle) * (0.77 if axis.root else 1.0))
            vertex = point + radial * axis.radii[index] * (1.0 + wave)
            exposure = 0.0 if axis.order == 0 else max(0.0, (radial.z + 0.14) / 1.14)
            data.vertex(vertex, skin, axis.phase, 0.0 if axis.root else axis.order * 0.15, exposure=exposure)
    for row in range(len(rings) - 1):
        a = offset + row * sides
        v0, v1 = (axis.lengths[index] / 1.20 + shift for index in rings[row:row + 2])
        for side in range(sides):
            next_side = (side + 1) % sides
            u0, u1 = shift + turns * side / sides, shift + turns * (side + 1) / sides
            data.face((a + side, a + next_side, a + sides + next_side, a + sides + side),
                      ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), material)
    for tip, row in ((False, 0), (True, len(rings) - 1)):
        ring = offset + row * sides
        center = len(data.vertices)
        index = rings[row]
        data.vertex(axis.points[index], shoot.skin(axis.lengths[index]), axis.phase, 0.0)
        for side in range(sides):
            after = (side + 1) % sides
            a, b = (side, after) if tip else (after, side)
            def radial_uv(k):
                angle = math.tau * k / sides
                return (0.5 + 0.42 * math.cos(angle), 0.5 + 0.42 * math.sin(angle))
            data.face((center, ring + a, ring + b), ((0.5, 0.5), radial_uv(a), radial_uv(b)), material)


def root_union(trunk, roots, boughs, bark, collection, resolution=0.014):
    data = CherryMesh()
    stem_end = next((i for i, radius in enumerate(trunk.axis.radii) if radius < 0.035), len(trunk.axis.points) - 1)
    support = [(trunk, 0, stem_end)]
    support.extend((root, 0, len(root.axis.points) - 1) for root in roots)
    for bough in boughs:
        if bough.axis.radii[0] > 0.043:
            end = next(i for i, radius in enumerate(bough.axis.radii) if radius < 0.037)
            support.append((bough, 0, end))
    for shoot, first, last in support:
        sweep(data, shoot, 72 if shoot is trunk else 30, first=first, last=last)
    source = data.object('Cherry axial projection', [bark], collection)
    solid = source.copy()
    solid.data = source.data.copy()
    solid.name = 'Cherry continuous collet and forks'
    collection.objects.link(solid)
    remesh = solid.modifiers.new('Fuse structural junctions', 'REMESH')
    remesh.mode, remesh.voxel_size, remesh.use_smooth_shade = 'VOXEL', resolution, True
    apply(solid, remesh)
    smooth = solid.modifiers.new('Round the junction surface', 'SMOOTH')
    smooth.factor, smooth.iterations = 0.74, 4
    apply(solid, smooth)
    transferred_projection(source, solid, None)
    mesh = source.data
    bpy.data.objects.remove(source, do_unlink=True)
    bpy.data.meshes.remove(mesh)
    endings = {shoot.axis.name: last for shoot, _, last in support if not shoot.axis.root}
    return solid, support, endings


def solid_weights(obj, support):
    samples = [(shoot, index) for shoot, first, last in support for index in range(first, last + 1)]
    tree = KDTree(len(samples))
    for k, (shoot, index) in enumerate(samples):
        tree.insert(shoot.axis.points[index], k)
    tree.balance()
    result = []
    exposure = []
    for vert in obj.data.vertices:
        _, nearest, _ = tree.find(vert.co)
        shoot, index = samples[nearest]
        axis = shoot.axis
        result.append(shoot.skin(axis.lengths[index]))
        exposure.append((max(0.0, vert.normal.z) if axis.order else 0.0, max(0.0, vert.co.z / 20.0)))
    set_environment_uv(obj, exposure)
    return result


def build_armature(trunk, boughs, sprays, owner):
    data = bpy.data.armatures.new('Cherry branch joints')
    rig = bpy.data.objects.new('Cherry Wind Rig', data)
    owner.objects.link(rig)
    rig.show_in_front = False
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    fixed = data.edit_bones.new('FixedRoot')
    fixed.head, fixed.tail = (0, 0, 0), (0, 0, 0.9)
    for shoot in [trunk, *boughs, *sprays]:
        bone = data.edit_bones.new(shoot.joint)
        axis = shoot.axis
        index = 5 if shoot is trunk else 0
        bone.head = axis.guides[index][:3]
        bone.tail = axis.guides[index + 1][:3]
        bone.parent = data.edit_bones[shoot.parent_joint]
    bpy.ops.object.mode_set(mode='OBJECT')
    return rig


def bind(obj, weights, rig):
    spans = {}
    for index, vertex in enumerate(weights):
        for joint, weight in vertex:
            spans.setdefault(joint, {}).setdefault(round(weight, 3), []).append(index)
    for joint, bins in spans.items():
        group = obj.vertex_groups.new(name=joint)
        for weight, indices in bins.items():
            group.add(indices, weight, 'REPLACE')
    obj.parent = rig
    obj.modifiers.new('Hierarchical canopy flexion', 'ARMATURE').object = rig


def guide_objects(shoots, collection):
    for shoot in shoots:
        axis = shoot.axis
        curve = bpy.data.curves.new(axis.name, 'CURVE')
        curve.dimensions = '3D'
        curve.resolution_u = 12
        curve.bevel_depth = 0.006
        spline = curve.splines.new('BEZIER')
        spline.bezier_points.add(len(axis.guides) - 1)
        for point, coordinate in zip(spline.bezier_points, axis.guides):
            point.co = coordinate[:3]
            point.radius = coordinate[3] * 6.0
            point.handle_left_type = point.handle_right_type = 'AUTO'
        obj = bpy.data.objects.new('Guide_' + axis.name, curve)
        collection.objects.link(obj)
        obj['parent_axis'] = shoot.parent.axis.name if shoot.parent else ('Stem' if axis.root else '')
        obj['order'] = axis.order
        obj['apparent_age'] = 'mature' if axis.order < 2 else 'established' if axis.order < 4 else 'current growth'
        obj['rest_tangent'] = tuple(axis.at(0)[1])
        obj['flexion_joint'] = shoot.joint
        obj['start_radius_m'] = axis.radii[0]
