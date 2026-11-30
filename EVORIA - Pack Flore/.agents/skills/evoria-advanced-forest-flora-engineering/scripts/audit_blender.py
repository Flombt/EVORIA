"""Read-only audit of the evaluated mesh export collection in Blender."""

import argparse
import json
import math
import sys

import bpy


def audit(collection, expected_height_m, height_tolerance_m, wind_color):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    unit_scale = bpy.context.scene.unit_settings.scale_length
    low = [math.inf] * 3
    high = [-math.inf] * 3
    issues = []
    objects = []
    for source in sorted(collection.all_objects, key=lambda obj: obj.name):
        if source.type == "EMPTY" and source.instance_type == "NONE":
            continue
        if source.type != "MESH" or source.instance_type != "NONE":
            issues.append(f"{source.name}: réaliser et convertir la géométrie avant l’audit")
            continue
        obj = source.evaluated_get(depsgraph)
        mesh = obj.to_mesh(preserve_all_data_layers=True, depsgraph=depsgraph)
        if mesh is None:
            issues.append(f"{source.name}: mesh évalué indisponible")
            continue
        try:
            mesh.calc_loop_triangles()
            triangles = len(mesh.loop_triangles)
            degenerate = sum(not math.isfinite(tri.area) or tri.area <= 0.0 for tri in mesh.loop_triangles)
            if not triangles or degenerate:
                issues.append(f"{source.name}: {triangles} triangles, {degenerate} dégénérés")
            uv = mesh.uv_layers.active
            if uv is None or len(uv.data) != len(mesh.loops):
                issues.append(f"{source.name}: UV actif absent ou incomplet")
            elif any(not all(math.isfinite(value) for value in point.uv) for point in uv.data):
                issues.append(f"{source.name}: coordonnées UV non finies")
            if wind_color:
                color = mesh.color_attributes.get(wind_color)
                if color is None or color.domain not in {"POINT", "CORNER"}:
                    issues.append(f"{source.name}: attribut couleur {wind_color} absent ou non exportable")
            if obj.matrix_world.to_3x3().determinant() <= 0.0:
                issues.append(f"{source.name}: transformée inversée ou singulière")
            for vert in mesh.vertices:
                point = obj.matrix_world @ vert.co
                if not all(math.isfinite(value) for value in point):
                    issues.append(f"{source.name}: position de sommet non finie")
                    break
                for axis, value in enumerate(point):
                    metres = value * unit_scale
                    low[axis] = min(low[axis], metres)
                    high[axis] = max(high[axis], metres)
            objects.append({
                "name": source.name,
                "vertices": len(mesh.vertices),
                "triangles": triangles,
                "uv": uv.name if uv else None,
                "pivot_m": [value * unit_scale for value in obj.matrix_world.translation],
                "material_slots": len(mesh.materials),
            })
        finally:
            obj.to_mesh_clear()

    bounds = {"min": low, "max": high} if all(math.isfinite(value) for value in low + high) else None
    if bounds is None or not objects:
        issues.append("Aucune géométrie mesurable dans la collection")
    height = high[2] - low[2] if bounds is not None else None
    if height is not None and expected_height_m is not None and abs(height - expected_height_m) > height_tolerance_m:
        issues.append(f"Hauteur {height:.6g} m hors de la plage de la variante")
    return {
        "blender": bpy.app.version_string,
        "collection": collection.name,
        "bounds_m": bounds,
        "height_m": height,
        "unit_scale": unit_scale,
        "objects": objects,
        "issues": issues,
    }


def self_test():
    """Exercise the real depsgraph on a small procedural probe without saving a file."""
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    collection = bpy.data.collections.new("FloraAuditProbe")
    scene.collection.children.link(collection)
    mesh = bpy.data.meshes.new("ProbeTriangle")
    mesh.from_pydata([(0, 0, 0), (0.25, 0, 0), (0, 0, 0.5)], [], [(0, 1, 2)])
    mesh.update()
    uv = mesh.uv_layers.new(name="PlantUV")
    for point, coords in zip(uv.data, ((0, 0), (1, 0), (0, 1))):
        point.uv = coords
    mesh.color_attributes.new(name="FloraWind", type="BYTE_COLOR", domain="CORNER")
    obj = bpy.data.objects.new("Probe", mesh)
    collection.objects.link(obj)
    bpy.context.view_layer.update()
    result = audit(collection, 0.5, 0.001, "FloraWind")
    if result["issues"] or result["objects"][0]["triangles"] != 1:
        raise RuntimeError(result)
    rejected = audit(collection, 1.0, 0.001, "MissingWind")
    if len(rejected["issues"]) != 2:
        raise RuntimeError(f"Expected the height and attribute checks to fail: {rejected}")
    print(json.dumps({"self_test": "passed", "valid_probe": result, "invalid_probe": rejected["issues"]}, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--collection")
    mode.add_argument("--self-test", action="store_true")
    parser.add_argument("--expected-height-m", type=float)
    parser.add_argument("--height-tolerance-m", type=float, default=0.01)
    parser.add_argument("--wind-color")
    tail = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    args = parser.parse_args(tail)
    if args.self_test:
        self_test()
        return
    if (not math.isfinite(args.height_tolerance_m) or args.height_tolerance_m < 0
            or args.expected_height_m is not None and
            (not math.isfinite(args.expected_height_m) or args.expected_height_m <= 0)):
        parser.error("La hauteur doit être positive et la tolérance finie et positive ou nulle.")
    collection = bpy.data.collections.get(args.collection)
    if collection is None:
        raise ValueError(f"Collection inconnue: {args.collection}")
    result = audit(collection, args.expected_height_m, args.height_tolerance_m, args.wind_color)
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    if result["issues"]:
        raise RuntimeError("Contrôle de la géométrie évaluée en échec")


if __name__ == "__main__":
    main()
