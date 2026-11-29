"""Inspect the saved olive source in Blender and sample cavity and ground contacts."""

import argparse
import json
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))

from olive_growth import authored
from olive_review import terrain_height


def bounds(meshes):
    low, high = np.full(3, np.inf), np.full(3, -np.inf)
    for obj in meshes:
        xyz = np.empty(3 * len(obj.data.vertices), dtype=np.float32)
        obj.data.vertices.foreach_get("co", xyz)
        xyz = xyz.reshape(-1, 3)
        low = np.minimum(low, xyz.min(axis=0))
        high = np.maximum(high, xyz.max(axis=0))
    return low.round(4).tolist(), high.round(4).tolist()


def cavity_probes(mesh):
    selected = {}
    for x, z in ((-0.58, 0.64), (-0.30, 0.86), (-0.26, 1.02), (0.29, 1.02), (-0.28, 1.26), (-0.34, 1.46)):
        result = mesh.ray_cast(Vector((x, -2, z)), Vector((0, 1, 0)), 3)
        if result[0] is not None:
            selected[f"{x:.2f};{z:.2f}"] = round(result[0].y, 4)
    return selected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    profile = json.loads(bpy.data.texts["Olive authored anatomy.json"].as_string())
    _, _, roots = authored(profile)
    wood = bpy.data.objects["Olive_FusedWood_LOD0"].data
    wood.calc_loop_triangles()
    surface = BVHTree.FromPolygons([v.co for v in wood.vertices],
                                   [tuple(triangle.vertices) for triangle in wood.loop_triangles],
                                   all_triangles=True)
    contacts = {}
    for station in ("Flat", "Slope", "Limestone"):
        contacts[station] = {}
        for growth in roots:
            points = []
            for fraction in (0.42, 0.58, 0.76, 0.90, 1.0):
                position, _, r = growth.axis.at(fraction)
                elevation = terrain_height(position.x, position.y, station)
                points.append({"fraction": fraction,
                               "lower_above_grade_m": round(position.z - 0.74 * r - elevation, 3),
                               "upper_above_grade_m": round(position.z + 0.74 * r - elevation, 3)})
            contacts[station][growth.axis.name] = points
    geometry = bpy.data.collections["Olive LOD 0"].objects
    crown = [obj for obj in geometry if obj.name.startswith(("Olive_Leaves", "Olive_Spray"))]
    result = {
        "blender": bpy.app.version_string, "python": sys.version.split()[0], "seed": profile["seed"],
        "geometry_bounds_xyz_m": bounds(geometry), "crown_bounds_xyz_m": bounds(crown),
        "cavity_probes_front_x_z_to_first_y_m": cavity_probes(surface),
        "packed_images": sorted(image.name for image in bpy.data.images if image.packed_file),
        "root_contact_estimates": contacts,
    }
    with arguments.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")


if __name__ == "__main__":
    main()
