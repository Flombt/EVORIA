"""NAT-12 terrain fitting for local Blender tree variants. All distances are metres."""

from dataclasses import dataclass
from math import atan2, cos, sin, tau

import bpy
import numpy as np


BURIAL_ATTRIBUTE = "evoria_root_burial_offset_m"
ROOT_ROLE_ATTRIBUTE = "evoria_root_burial_check"
BURIAL_GROUP = "EVORIA · NAT-12 · Local root burial"


def coordinates(mesh):
    vertices = np.empty((len(mesh.vertices), 3), dtype=np.float32)
    mesh.vertices.foreach_get("co", vertices.ravel())
    return vertices


def set_point_field(mesh, name, values, data_type="FLOAT"):
    field = mesh.attributes.get(name)
    if field is None:
        field = mesh.attributes.new(name=name, type=data_type, domain="POINT")
    if len(field.data) != len(values) or field.data_type != data_type or field.domain != "POINT":
        raise ValueError(f"{name}: expected {data_type}/POINT on {mesh.name}")
    field.data.foreach_set("value", np.ascontiguousarray(values))


def smoothstep(start, end, value):
    u = np.clip((value - start) / (end - start), 0.0, 1.0)
    return u * u * (3.0 - 2.0 * u)


def burial_group():
    group = bpy.data.node_groups.get(BURIAL_GROUP)
    if group:
        return group
    group = bpy.data.node_groups.new(BURIAL_GROUP, "GeometryNodeTree")
    group.is_modifier = True
    for direction in ("INPUT", "OUTPUT"):
        group.interface.new_socket(name="Geometry", in_out=direction, socket_type="NodeSocketGeometry")
    source = group.nodes.new("NodeGroupInput")
    field = group.nodes.new("GeometryNodeInputNamedAttribute")
    field.data_type = "FLOAT"
    field.inputs["Name"].default_value = BURIAL_ATTRIBUTE
    field.label = "Décalage vertical sur le support évalué (m)"
    vector = group.nodes.new("ShaderNodeCombineXYZ")
    offset = group.nodes.new("GeometryNodeSetPosition")
    result = group.nodes.new("NodeGroupOutput")
    for node, x, y in ((source, 0, 90), (field, 0, -110), (vector, 250, -90),
                       (offset, 440, 90), (result, 660, 90)):
        node.location = (x, y)
    group.links.new(source.outputs["Geometry"], offset.inputs["Geometry"])
    group.links.new(field.outputs["Attribute"], vector.inputs["Z"])
    group.links.new(vector.outputs["Vector"], offset.inputs["Offset"])
    group.links.new(offset.outputs["Geometry"], result.inputs["Geometry"])
    return group


@dataclass(frozen=True)
class TreePose:
    x: float
    y: float
    z: float
    yaw: float

    def local_to_world(self, coords):
        c, s = cos(self.yaw), sin(self.yaw)
        x, y, z = coords.T
        return np.column_stack((self.x + c*x - s*y, self.y + s*x + c*y, self.z + z))


@dataclass(frozen=True)
class RootBand:
    """Anatomical bounds for the root-bearing mesh, with a retained basal flare."""

    flare_m: float
    root_start_m: float
    max_root_z_m: float
    cover_m: float = 0.02
    compression_depth_m: float = 0.21


def fit_root_member(obj, evaluated, pose, support_at, band):
    """Fit a planted mesh locally after its topology-preserving bark relief.

    support_at takes arrays of world XY and returns the actual support Z.
    The input member uses the planting origin and a unit, Z-up local transform.
    Smooth compression lowers the outer crown of the roots while retaining their
    thickness and their junction inside the flare. The blend fades before the stem.
    """
    if obj.library or obj.data.library or obj.data.users != 1:
        raise ValueError(f"{obj.name}: fit the locally appended mesh variant")
    sample_transform = np.asarray(evaluated.matrix_world)
    if not np.allclose(sample_transform, np.eye(4), atol=1e-5, rtol=0.0):
        raise ValueError(f"{obj.name}: use the tree planting space with identity member transforms")
    local = coordinates(evaluated.data)
    if len(local) != len(obj.data.vertices):
        raise ValueError(f"{obj.name}: bark stack must preserve vertex indices")
    low = np.flatnonzero(local[:, 2] <= band.max_root_z_m + .12)
    basal = local[low]
    placed = pose.local_to_world(basal)
    radius = np.hypot(basal[:, 0], basal[:, 1])
    surface_z = support_at(placed[:, 0], placed[:, 1])
    relative_z = placed[:, 2] - surface_z
    shoulder = -band.cover_m - band.compression_depth_m
    height = np.maximum(0, relative_z - shoulder)
    compressed = shoulder + band.compression_depth_m * (-np.expm1(-height / band.compression_depth_m))
    displacement = np.minimum(compressed - relative_z, 0.0)
    blend = smoothstep(band.flare_m, band.root_start_m, radius)
    blend *= 1.0 - smoothstep(band.max_root_z_m, band.max_root_z_m + .12, basal[:, 2])
    displacement *= blend
    buried = (radius >= band.root_start_m) & (basal[:, 2] <= band.max_root_z_m)
    if np.any(buried) and float(np.max(relative_z[buried] + displacement[buried])) > -band.cover_m + .0002:
        raise ValueError(f"{obj.name}: root band failed to meet the specified cover")

    offsets = np.zeros(len(local), dtype=np.float32)
    offsets[low] = displacement
    role = np.zeros(len(local), dtype=np.bool_)
    role[low[buried]] = True
    set_point_field(obj.data, BURIAL_ATTRIBUTE, offsets)
    set_point_field(obj.data, ROOT_ROLE_ATTRIBUTE, role, "BOOLEAN")
    obj.data.update()
    deform = obj.modifiers.new("NAT-12 · Root variant on evaluated soil", "NODES")
    deform.node_group = burial_group()
    obj["evoria_root_fitting"] = "Smooth cover outside the basal flare; after bark"
    obj["evoria_root_cover_m"] = band.cover_m
    obj["evoria_root_following_changed_vertices"] = int(np.count_nonzero(displacement < -.0001))
    obj["evoria_root_burial_check_vertices"] = int(np.count_nonzero(buried))
    placed[:, 2] += displacement
    return placed, relative_z + displacement, int(np.count_nonzero(buried))


@dataclass(frozen=True)
class TrunkSection:
    """Directional cross-sections sampled from visible basal wood.

    Row 0 is the emergence band, row 1 is the lower stems and row 2 the
    upright foliage/rock band. Entries use world azimuth about the collet.
    """

    x: float
    y: float
    radii: np.ndarray

    @classmethod
    def from_basal_wood(cls, x, y, placed, gap, fallback_m, sections=72):
        dx, dy = placed[:, 0] - x, placed[:, 1] - y
        distances = np.hypot(dx, dy)
        angles = (np.arctan2(dy, dx) % tau) * sections / tau
        bins = angles.astype(np.int32) % sections
        table = []
        for lower, upper in ((-.004, .041), (.032, .15), (.12, .48)):
            chosen = (gap >= lower) & (gap <= upper)
            radii = np.full(sections, -1.0)
            np.maximum.at(radii, bins[chosen], distances[chosen])
            valid = np.flatnonzero(radii >= 0.0)
            if len(valid) < sections // 2:
                raise ValueError("Insufficient basal wood around the trunk circumference")
            radii = np.interp(np.arange(sections), valid, radii[valid], period=sections)
            table.append(np.maximum(radii, fallback_m * .70))
        return cls(x, y, np.asarray(table))

    def radius(self, angle, band=0):
        index = (angle % tau) * self.radii.shape[1] / tau
        i = int(index)
        t = index - i
        row = self.radii[band]
        return float((1-t)*row[i] + t*row[(i+1) % len(row)])

    def covers(self, x, y, band=0):
        dx, dy = x-self.x, y-self.y
        return dx*dx + dy*dy < self.radius(atan2(dy, dx), band)**2

    def signed_clearance(self, x, y, band=0):
        dx, dy = x-self.x, y-self.y
        return (dx*dx + dy*dy)**.5 - self.radius(atan2(dy, dx), band)

    def collision(self, x, y, yaw, scale, local_probes):
        """Test the actual oriented candidate witnesses, by their height band."""
        c, s = cos(yaw), sin(yaw)
        for dx, dy, z in local_probes:
            rx = x + scale * (c*dx - s*dy)
            ry = y + scale * (s*dx + c*dy)
            height = z * scale
            band = 0 if height < .041 else 1 if height < .15 else 2
            if self.covers(rx, ry, band):
                return True
        return False

    def contact_xy(self, angle, outward_m):
        distance = self.radius(angle) + outward_m
        return self.x + cos(angle)*distance, self.y + sin(angle)*distance
