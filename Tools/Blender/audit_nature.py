"""Read-only measurements on evaluated EVORIA geometry. Run with Blender."""

import argparse
import json
from math import atan2, degrees, dist, hypot, isfinite, tau
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree


class Unavailable(Exception):
    """The requested measurement cannot be made from the supplied data."""


def xyz(values):
    point = Vector(values)
    if len(point) != 3 or not all(isfinite(value) for value in point):
        raise ValueError("expected finite XYZ coordinates in metres")
    return point


def xy(values):
    if len(values) != 2 or not all(isfinite(value) for value in values):
        raise ValueError("expected finite XY coordinates in metres")
    return tuple(values)


def in_range(value, bounds):
    lower, upper = bounds
    if lower is None and upper is None:
        raise ValueError("at least one range bound is required")
    if any(limit is not None and not isfinite(limit) for limit in bounds):
        raise ValueError("range bounds must be finite")
    if lower is not None and upper is not None and lower > upper:
        raise ValueError("range bounds are reversed")
    return (lower is None or value >= lower) and (upper is None or value <= upper)


def maximum(value):
    if not isfinite(value) or value < 0:
        raise ValueError("maximum must be finite and non-negative")
    return value


class EvaluatedMesh:
    def __init__(self, obj):
        if obj.type != "MESH" or not obj.data.polygons:
            raise Unavailable(f"{obj.name}: an evaluated mesh with faces is required")
        self.mesh = obj.data
        self.mesh.calc_loop_triangles()
        self.triangles = [tuple(triangle.vertices) for triangle in self.mesh.loop_triangles]
        self.tree = BVHTree.FromPolygons(
            [vertex.co for vertex in self.mesh.vertices], self.triangles, all_triangles=True
        )

    def field(self, name, point, triangle):
        attribute = self.mesh.attributes.get(name)
        if attribute is None or attribute.domain != "POINT" or attribute.data_type != "FLOAT":
            raise Unavailable(f"{self.mesh.name}: missing FLOAT/POINT field {name}")
        indices = self.triangles[triangle]
        a, b, c = (self.mesh.vertices[i].co for i in indices)
        ab, ac, ap = b - a, c - a, point - a
        aa, bb, cc = ab.dot(ab), ac.dot(ac), ab.dot(ac)
        denominator = aa * bb - cc * cc
        if denominator <= 0:
            raise Unavailable(f"{self.mesh.name}: degenerate support triangle")
        wb = (bb * ap.dot(ab) - cc * ap.dot(ac)) / denominator
        wc = (aa * ap.dot(ac) - cc * ap.dot(ab)) / denominator
        va, vb, vc = (attribute.data[i].value for i in indices)
        value = va * (1 - wb - wc) + vb * wb + vc * wc
        if not isfinite(value):
            raise Unavailable(f"{self.mesh.name}: non-finite value in {name}")
        return value


class Surface:
    def __init__(self, geometry, matrix, label, bounds):
        self.geometry = geometry
        self.matrix = matrix
        self.label = label
        try:
            self.inverse = matrix.inverted()
        except ValueError as exc:
            raise Unavailable(f"{label}: singular transformation") from exc
        heights = [(matrix @ Vector(corner)).z for corner in bounds]
        self.bottom, self.top = min(heights), max(heights)

    def ray(self, start, end):
        origin = self.inverse @ start
        direction = self.inverse @ end - origin
        if direction.length == 0:
            raise Unavailable(f"{self.label}: empty ray segment")
        point, normal, face, _ = self.geometry.tree.ray_cast(origin, direction.normalized(), direction.length)
        if point is None:
            return None
        normal_world = (self.inverse.to_3x3().transposed() @ normal).normalized()
        return self.matrix @ point, normal_world, point, face

    def support(self, position):
        x, y = position
        margin = max(0.01, (self.top - self.bottom) * 0.001)
        hit = self.ray(Vector((x, y, self.top + margin)), Vector((x, y, self.bottom - margin)))
        if hit is None or hit[1].z <= 0:
            raise Unavailable(f"{self.label}: no upward-facing support at {position}")
        return hit


class SceneAudit:
    def __init__(self, layer, depsgraph):
        self.layer = layer
        self.depsgraph = depsgraph
        self.geometries = {}
        self.surfaces = {}
        self.carriers = {}

    def resolve(self, name, member=None):
        obj = self.layer.objects.get(name)
        if obj is None:
            raise Unavailable(f"{name}: object absent from layer {self.layer.name}")
        evaluated = obj.evaluated_get(self.depsgraph)
        if member is None:
            return evaluated, evaluated.matrix_world
        collection = obj.instance_collection
        if obj.instance_type != "COLLECTION" or collection is None:
            raise Unavailable(f"{name}: expected a collection instance")
        part = collection.all_objects.get(member)
        if part is None:
            raise Unavailable(f"{name}: no collection member named {member}")
        part = part.evaluated_get(self.depsgraph)
        matrix = evaluated.matrix_world @ Matrix.Translation(-collection.instance_offset) @ part.matrix_world
        return part, matrix

    def surface(self, selector):
        name, member = (selector, None) if isinstance(selector, str) else (selector["object"], selector.get("member"))
        key = name, member
        if key not in self.surfaces:
            obj, matrix = self.resolve(name, member)
            geometry_id = obj.as_pointer()
            if geometry_id not in self.geometries:
                self.geometries[geometry_id] = EvaluatedMesh(obj)
            label = f"{name}/{member}" if member else name
            self.surfaces[key] = Surface(self.geometries[geometry_id], matrix, label, obj.bound_box)
        return self.surfaces[key]

    def contact_point(self, name, sample):
        selectors = [key for key in ("anchor", "point_local_m", "vertex") if key in sample]
        if len(selectors) != 1:
            raise ValueError("choose exactly one of anchor, point_local_m or vertex")
        obj, matrix = self.resolve(name, sample.get("member"))
        kind = selectors[0]
        if kind == "anchor":
            if sample[kind] is not True or "member" in sample:
                raise ValueError("anchor:true refers to the placement object itself")
            local = obj.get("evoria_ground_anchor_local_m")
            if local is None:
                raise Unavailable(f"{name}: missing evoria_ground_anchor_local_m")
            return matrix @ xyz(local), obj.get("evoria_ground_tolerance_m")
        if kind == "vertex":
            index = sample[kind]
            if type(index) is not int or index < 0:
                raise ValueError("vertex must be a non-negative integer")
            if obj.type != "MESH" or index >= len(obj.data.vertices):
                raise Unavailable(f"{obj.name}: evaluated vertex {index} unavailable")
            return matrix @ obj.data.vertices[index].co, None
        return matrix @ xyz(sample[kind]), None

    def contacts(self, case):
        surface = self.surface(case["support"])
        for sample in case["samples"]:
            label = sample["id"]
            try:
                position, tolerance = self.contact_point(case["object"], sample)
                limits = sample.get("gap_m")
                if limits is None:
                    if tolerance is None:
                        raise Unavailable("missing gap_m or documented anchor tolerance")
                    bounds = maximum(tolerance)
                    limits = [-bounds, bounds]
                support = surface.support((position.x, position.y))[0]
                gap = position.z - support.z
                yield measurement(label, in_range(gap, limits), xyz_m=list(position),
                                  support_z_m=support.z, gap_m=gap, bounds_m=limits)
            except Unavailable as exc:
                yield missing(label, exc)

    def root_burial(self, case):
        objects = [self.resolve(name) for name in case["supports"]]
        if not objects or not case["members"]:
            raise ValueError("root burial needs support surfaces and root-bearing members")
        supports = []
        for obj, matrix in objects:
            bounds = np.asarray([matrix @ Vector(corner) for corner in obj.bound_box])
            supports.append((obj, matrix.inverted(), bounds.min(axis=0), bounds.max(axis=0)))
        limit = float(case["max_gap_m"])
        if not isfinite(limit) or limit > 0:
            raise ValueError("root burial expects a finite, non-positive maximum gap")
        for member in case["members"]:
            mesh, matrix = self.resolve(case["object"], member)
            field = mesh.data.attributes.get("evoria_root_burial_check")
            if field is None or field.domain != "POINT" or field.data_type != "BOOLEAN":
                yield missing(member, "missing evaluated BOOLEAN/POINT root role")
                continue
            selected = np.empty(len(field.data),dtype=np.bool_)
            field.data.foreach_get("value", selected)
            if not selected.any():
                yield missing(member, "empty evaluated root role")
                continue
            coordinates = np.empty((len(mesh.data.vertices),3),dtype=np.float32)
            mesh.data.vertices.foreach_get("co",coordinates.ravel())
            placed = coordinates[selected] @ np.asarray(matrix.to_3x3()).T + np.asarray(matrix.translation)
            gaps = np.full(len(placed),np.nan)
            for obj,inverse,lower,upper in supports:
                wanted = (np.isnan(gaps) & (placed[:,0] >= lower[0]) & (placed[:,0] <= upper[0])
                          & (placed[:,1] >= lower[1]) & (placed[:,1] <= upper[1]))
                down = inverse.to_3x3() @ Vector((0,0,-1))
                for i in np.flatnonzero(wanted):
                    x,y,z = placed[i]
                    site = inverse @ Vector((x,y,float(upper[2])+.05))
                    hit, point, normal, _ = obj.ray_cast(site,down)
                    if hit and (inverse.to_3x3().transposed() @ normal).z > 0:
                        support_z = (obj.matrix_world @ point).z
                        gaps[i] = z-support_z
            hits = np.isfinite(gaps)
            if hits.any():
                worst = float(np.nanmax(gaps))
                violations = int(np.count_nonzero(gaps > limit))
                yield measurement(member, violations == 0, root_vertices=int(hits.sum()),
                                  max_gap_m=worst,max_allowed_m=limit,above_limit=violations)
            if not hits.all():
                yield missing(member, f"{int((~hits).sum())} root vertices have no evaluated support")

    def carrier_points(self, name):
        if name not in self.carriers:
            obj = self.layer.objects.get(name)
            if obj is None or obj.type != "MESH" or not obj.modifiers:
                raise Unavailable(f"{name}: declared instance carrier missing")
            mesh = obj.data
            ground = mesh.attributes.get("evaluated_ground_z_m")
            if ground is None or ground.domain != "POINT" or ground.data_type != "FLOAT":
                raise Unavailable(f"{name}: no evaluated soil attachment field")
            coords = np.empty((len(mesh.vertices),3),dtype=np.float32)
            mesh.vertices.foreach_get("co",coords.ravel())
            matrix = obj.matrix_world
            self.carriers[name] = coords @ np.asarray(matrix.to_3x3()).T + np.asarray(matrix.translation)
        return self.carriers[name]

    def collar_cover(self, case):
        obj, matrix = self.resolve(case["object"])
        contour = obj.get("evoria_wood_contour_bands_m")
        if contour is None or len(contour) < 36 or len(contour) % 3:
            raise Unavailable("missing circumference samples from basal wood")
        contour = np.asarray(contour).reshape(3,-1)[0]
        margin = maximum(case["margin_m"])
        max_empty = case["max_empty_sectors"]
        sectors = 12
        if type(max_empty) is not int or not 0 <= max_empty < sectors:
            raise ValueError("max_empty_sectors must be an integer from 0 to 11")
        origin = matrix @ xyz(obj["evoria_ground_anchor_local_m"])
        occupied = np.zeros(sectors,dtype=np.bool_)
        for family,names in case["carriers"].items():
            if not names:
                raise ValueError(f"{family}: expected at least one carrier")
            hits = np.zeros(sectors,dtype=np.int32)
            contacts=0
            closest=float("inf")
            for name in names:
                points = self.carrier_points(name)
                dx,dy = points[:,0]-origin.x,points[:,1]-origin.y
                angles = (np.arctan2(dy,dx) % tau) / tau
                radius = np.hypot(dx,dy)
                wood = np.interp(angles*len(contour), np.arange(len(contour)), contour, period=len(contour))
                gap = radius-wood
                in_contact = (gap >= -.0005) & (gap <= margin)
                if in_contact.any():
                    closest=min(closest,float(np.min(gap[in_contact])))
                    contacts+=int(in_contact.sum())
                    hits += np.bincount((angles[in_contact]*sectors).astype(int) % sectors,minlength=sectors)
            occupied |= hits > 0
            yield measurement(family, contacts > 0, contact_count=contacts,
                              closest_m=closest if contacts else None, samples_by_sector=hits.tolist())
        empty = int((~occupied).sum())
        yield measurement("circumference",empty <= max_empty,empty_sectors=empty,allowed=max_empty)

    def clearance(self, case):
        support = self.surface(case["support"])
        obstacles = [self.surface(selector) for selector in case["obstacles"]]
        if not obstacles or support in obstacles:
            raise ValueError("declare obstacles distinct from the support")
        low, high = map(maximum, case["above_support_m"])
        if high <= low:
            raise ValueError("clearance interval must have positive height")
        for raw in case["samples_xy_m"]:
            x, y = xy(raw)
            try:
                z = support.support((x, y))[0].z
                start, end = Vector((x, y, z + high)), Vector((x, y, z + low))
                hits = []
                for obstacle in obstacles:
                    if start.z < obstacle.bottom or end.z > obstacle.top:
                        continue
                    hit = obstacle.ray(start, end)
                    if hit is not None:
                        hits.append({"object": obstacle.label, "height_m": hit[0].z - z})
                yield measurement((x, y), not hits, blockers=hits)
            except Unavailable as exc:
                yield missing((x, y), exc)

    def seam(self, case):
        left, right = (self.surface(selector) for selector in case["surfaces"])
        height_limit = maximum(case["max_height_delta_m"])
        normal_limit = maximum(case["max_normal_delta_deg"])
        fields = {name: maximum(limit) for name, limit in case.get("max_field_delta", {}).items()}
        for raw in case["samples_xy_m"]:
            position = xy(raw)
            try:
                a, b = left.support(position), right.support(position)
                height = abs(a[0].z - b[0].z)
                angle = degrees(atan2(a[1].cross(b[1]).length, a[1].dot(b[1])))
                deltas = {key: abs(left.geometry.field(key, *a[2:]) - right.geometry.field(key, *b[2:]))
                          for key in fields}
                inside = height <= height_limit and angle <= normal_limit
                inside = inside and all(deltas[key] <= fields[key] for key in deltas)
                yield measurement(position, inside, height_delta_m=height, normal_delta_deg=angle,
                                  field_delta=deltas)
            except Unavailable as exc:
                yield missing(position, exc)

    def transition(self, case):
        surface = self.surface(case["support"])
        limit = maximum(case["max_delta_per_m"])
        path = [xy(raw) for raw in case["samples_xy_m"]]
        if len(path) < 2 or any(a == b for a, b in zip(path, path[1:])):
            raise ValueError("transition requires at least two distinct consecutive samples")
        values = []
        for position in path:
            try:
                hit = surface.support(position)
                values.append(surface.geometry.field(case["field"], *hit[2:]))
            except Unavailable as exc:
                values.append(None)
                yield missing(position, exc)
        for label, value, bounds in (("start", values[0], case["start_range"]),
                                     ("end", values[-1], case["end_range"])):
            if value is not None:
                yield measurement(label, in_range(value, bounds), value=value, bounds=bounds)
        for i, (a, b) in enumerate(zip(values, values[1:])):
            if a is not None and b is not None:
                change = abs(b - a) / dist(path[i], path[i + 1])
                yield measurement([path[i], path[i + 1]], change <= limit,
                                  values=[a, b], delta_per_m=change, max_delta_per_m=limit)


def measurement(label, passed, **data):
    return {"sample": label, "status": "PASS" if passed else "FAIL", **data}


def missing(label, exc):
    return {"sample": label, "status": "UNKNOWN", "reason": str(exc)}


def run(profile):
    scene = bpy.data.scenes[profile["scene"]]
    layer = scene.view_layers[profile["view_layer"]]
    if abs(scene.unit_settings.scale_length - 1.0) > 1e-6:
        raise ValueError("EVORIA audit profiles use a scene at one metre per Blender unit")
    window = bpy.context.window
    window.scene = scene
    window.view_layer = layer
    frames = profile.get("frames", [scene.frame_current])
    cases = profile["checks"]
    names = [case["id"] for case in cases]
    if not cases or len(set(names)) != len(names):
        raise ValueError("declare checks with distinct IDs")
    if not frames or any(type(frame) is not int for frame in frames) or len(set(frames)) != len(frames):
        raise ValueError("frames must be a non-empty list of distinct integers")
    results = []
    for frame in frames:
        scene.frame_set(frame)
        layer.update()
        audit = SceneAudit(layer, bpy.context.evaluated_depsgraph_get())
        checks = {"contacts": audit.contacts, "clearance": audit.clearance,
                  "seam": audit.seam, "transition": audit.transition,
                  "root_burial": audit.root_burial, "collar_cover": audit.collar_cover}
        for case in cases:
            kind = case["type"]
            try:
                samples = list(checks[kind](case))
            except Unavailable as exc:
                samples = [missing(case["id"], exc)]
            if not samples:
                raise ValueError(f"{case['id']}: no samples")
            counts = {status: sum(sample["status"] == status for sample in samples)
                      for status in ("PASS", "FAIL", "UNKNOWN")}
            status = "FAIL" if counts["FAIL"] else "UNKNOWN" if counts["UNKNOWN"] else "PASS"
            results.append({"id": case["id"], "type": kind, "frame": frame, "status": status,
                            "counts": counts, "samples": samples})
    return {"file": bpy.data.filepath, "scene": scene.name, "view_layer": layer.name, "checks": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--profile", type=Path)
    source.add_argument("--profile-text", help="Name of a JSON Text datablock in the .blend")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    try:
        if not bpy.data.filepath:
            raise ValueError("open an existing .blend before running the audit")
        profile = (args.profile.read_text(encoding="utf-8-sig") if args.profile
                   else bpy.data.texts[args.profile_text].as_string())
        result = run(json.loads(profile))
    except (OSError, KeyError, TypeError, ValueError) as exc:
        parser.exit(2, f"EVORIA audit: {exc}\n")
    print(json.dumps(result, ensure_ascii=False, allow_nan=False), flush=True)
    return 0 if all(case["status"] == "PASS" for case in result["checks"]) else 1


if __name__ == "__main__":
    sys.exit(main())
