"""Write a new Fagus sylvatica profile from the primary guides in an open Blender source."""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy


def read_curve(guide):
    if guide.type != "CURVE" or len(guide.data.splines) != 1:
        raise ValueError(f"{guide.name} must have exactly one curve spline.")
    spline = guide.data.splines[0]
    if spline.type != "POLY" or spline.use_cyclic_u or len(spline.points) < 2:
        raise ValueError(f"{guide.name} must be an open polyline with at least two points.")

    transform = guide.matrix_world
    scale = transform.to_scale()
    if scale.x <= 0 or any(not math.isclose(scale.x, component, rel_tol=1e-5) for component in (scale.y, scale.z)):
        raise ValueError(f"{guide.name} needs uniform scale to represent its section with a single radius.")

    points = []
    for point in spline.points:
        position = transform @ point.co.xyz
        row = [round(value, 7) for value in (*position, point.radius * scale.x)]
        if not all(math.isfinite(value) for value in row) or row[3] <= 0:
            raise ValueError(f"{guide.name} has an invalid position or radius.")
        if points and points[-1][:3] == row[:3]:
            raise ValueError(f"{guide.name} has two consecutive points at the same position.")
        points.append(row)
    return points


def edited_profile():
    source = bpy.data.texts["Beech anatomy profile.json"]
    profile = json.loads(source.as_string())
    if profile["species"] != "Fagus sylvatica":
        raise ValueError("This tool requires the Fagus sylvatica production source.")

    guides = {}
    for obj in bpy.data.collections["Editable axis guides"].objects:
        axis = obj.get("axis")
        if axis is None:
            continue
        if axis in guides:
            raise ValueError(f"Duplicate guide for axis {axis}.")
        guides[axis] = obj

    profile["trunk"] = read_curve(guides["Leader"])
    for limb in profile["limbs"]:
        profile["limbs"][limb] = read_curve(guides[limb])
    collection = bpy.data.collections[profile["id"]]
    if collection["root_station"] == "main":
        for root in profile["roots"]:
            profile["roots"][root] = read_curve(guides[f"Root_{root}"])
    else:
        print("Preserving the base root guides from the embedded profile. This scene uses a derived root station.")
    return profile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    profile = edited_profile()
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(profile, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(f"Saved edited beech guides to {args.output.resolve()}")


if __name__ == "__main__":
    main()
