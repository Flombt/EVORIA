"""Build and review the Evoria silver birch source, using Blender 5.2 LTS."""

import argparse
import json
from pathlib import Path
import math
import sys

import bpy
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
sys.path.insert(0, str(HERE))

from birch_growth import grow, station_height
from oak_geometry import MeshData, tube
from oak_review import base_material, camera_at, configure_scene, render_views
from produce_oak import collection, save


VIEWS = {
    "01-front": ((0, -29, 10.8), (0, 0, 9.9), 19.1),
    "02-profile": ((30, 0, 10.8), (0, 0, 9.9), 19.1),
    "03-rear": ((0, 29, 10.8), (0, 0, 9.9), 19.1),
    "04-three-quarter": ((13, -28, 7.1), (0.27, 0.02, 9.8), 45),
    "05-eye-level": ((3.35, -9.42, 1.70), (0.25, 0.04, 8.5), 15.5),
    "06-under-crown": ((-1.8, -2.25, 1.70), (-0.26, 0.7, 13.0), 18),
    "07-top": ((0.24, 0.01, 28), (0.24, 0.0, 14.5), 11.2),
    "08-collar": ((1.79, -2.51, 0.79), (0.03, -0.37, 0.31), 43),
    "09-stem-2m": ((0.32, -2.27, 1.81), (-0.06, -0.22, 1.51), 47),
    "10-bark-50cm": ((0.36, -0.68, 1.26), (0.07, -0.23, 1.20), 51),
    "11-bark-20cm": ((0.04, -0.432, 1.73), (-0.01, -0.236, 1.725), 51),
    "12-branches": ((6.90, -12.9, 5.5), (1.03, -0.42, 11.16), 38),
}

def edited_guides(path):
    if path is None:
        return {}
    with bpy.data.libraries.load(str(path.resolve()), link=True) as (source, imported):
        imported.objects = [name for name in source.objects if name.startswith("Guide_")]
    axes = {}
    for obj in imported.objects:
        if obj is None or obj.type != "CURVE" or len(obj.data.splines) != 1:
            raise ValueError("The guide source must contain the authored birch polylines.")
        points = obj.data.splines[0].points
        coordinates = [(*(obj.matrix_world @ p.co.to_3d()), p.radius) for p in points]
        if len(coordinates) < 2 or any(not all(map(math.isfinite, p)) or p[3] <= 0 for p in coordinates):
            raise ValueError(f"Invalid editable guide {obj.name}")
        axes[obj["axis"]] = coordinates
        bpy.data.objects.remove(obj, do_unlink=True)
    if "Stem" not in axes:
        raise ValueError("The edited guide file must contain Guide_Stem.")
    return axes


def review_ground(owner, material, station="flat", extent=16):
    surface = MeshData()
    count = 65
    for j in range(count):
        y = (j / (count - 1) * 2 - 1) * extent
        for i in range(count):
            x = (i / (count - 1) * 2 - 1) * extent
            surface.vertices.append((x, y, station_height(station, x, y)))
    for j in range(count - 1):
        for i in range(count - 1):
            a = j * count + i
            corners = (a, a + 1, a + count + 1, a + count)
            surface.face(corners, [(surface.vertices[k][0] * 0.69, surface.vertices[k][1] * 0.69) for k in corners])
    return surface.object("Review ground " + station, [material], owner)


def setup_cameras(owner):
    cameras = {name: camera_at(name, view, owner) for name, view in VIEWS.items()}
    cameras["07-top"].data.type = "ORTHO"
    cameras["07-top"].data.ortho_scale = VIEWS["07-top"][2]
    cameras["11-bark-20cm"].data.clip_start = 0.008
    return cameras


def metre_staff(owner):
    staff = MeshData()
    for i in range(17):
        z = i * 0.1
        a = len(staff.vertices)
        # A slender field scale, with a clear 1.70 m upper edge.
        for height in (z, z + 0.1):
            staff.vertices.extend(((1.12, -0.43, height), (1.16, -0.43, height),
                                   (1.16, -0.39, height), (1.12, -0.39, height)))
        for k in range(4):
            n = (k + 1) % 4
            staff.face((a + k, a + n, a + n + 4, a + k + 4), ((0, 0), (1, 0), (1, 1), (0, 1)), i % 2)
    return staff.object("Field scale 1.70 m", [base_material("Ranging white", (0.71, 0.71, 0.67)),
                                               base_material("Ranging dark", (0.09, 0.045, 0.026))], owner, False)


def blockout(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    owner, review = collection("Architecture"), collection("Review")
    growth = grow(profile, full=False, overrides=edited_guides(args.guide_source))
    wood = MeshData()
    for axis in growth.wood:
        tube(wood, axis, 32 if axis.order == 0 else 14 if axis.order == 1 else 8, step=2)
    wood.object("Betula pendula architectural clay", [base_material("Clay", (0.46, 0.39, 0.32))], owner)
    review_ground(review, base_material("Neutral substrate", (0.21, 0.23, 0.21)), extent=26)
    metre_staff(review)
    scene = configure_scene(review)
    cameras = setup_cameras(review)
    scene.camera = cameras["04-three-quarter"]
    save(args.output)
    if args.renders:
        render_views(scene, [cameras[n] for n in list(VIEWS)[:7]], args.renders, 820, 1010, 14)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "birch_hero.json")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--guide-source", type=Path, help="Optional edited birch .blend with guiding curves")
    parser.add_argument("--maps-stage", type=Path, help="Reuse a completed texture stage when repairing an interrupted run")
    parser.add_argument("--views", nargs="+")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=1440)
    parser.add_argument("--samples", type=int, default=36)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--blockout", action="store_true")
    mode.add_argument("--render-only", action="store_true")
    mode.add_argument("--export-only", action="store_true")
    parser.add_argument("--neutral", action="store_true")
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    args = parser.parse_args(argv)
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile.get("species") != "Betula pendula" or profile.get("units") != "m":
        parser.error("This profile must describe Betula pendula in metres.")
    if not args.render_only and (not args.export_only and args.output is None):
        parser.error("--output is required for a new source")
    if args.output and args.output.exists():
        parser.error(f"Choose a new source path: {args.output}")
    if args.blockout:
        blockout(profile, args)
        return
    if not args.render_only and (args.assets is None or args.assets.exists()):
        parser.error("--assets must name a new staging folder")
    if args.render_only and args.renders is None:
        parser.error("--renders is required to render")
    from birch_production import export_tree, produce, review

    if args.render_only:
        review(args)
    elif args.export_only:
        export_tree(profile, args.assets)
    else:
        produce(profile, args, PROJECT)
        if args.renders:
            review(args)


if __name__ == "__main__":
    main()
