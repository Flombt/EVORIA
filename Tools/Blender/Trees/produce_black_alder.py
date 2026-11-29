"""Build or inspect the Evoria black alder in Blender 5.2.1, in an explicit staging directory."""

import argparse
import json
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

from alder_growth import build_guides, wood_axes
from alder_review import flat_cast, collection, render_review, review_scene, scale_figure, station_mesh
from alder_wood import AlderMesh, tube


def save(path):
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)


def blockout(profile, args):
    review = collection("REVIEW")
    anatomy = collection("BLOCKOUT")
    clay, floor = flat_cast()
    wood = AlderMesh()
    for axis in wood_axes(build_guides(profile)):
        if axis.order <= 2:
            tube(wood, axis, 0, 32 if axis.order == 0 else 12, 0.15, profile["bark_tile_meters"])
    wood.object("Leader, lateral axes and roots", [clay], anatomy)
    station_mesh(review, "bank", floor)
    scale_figure(review, clay)
    scene, cameras = review_scene(review)
    save(args.output / "BlackAlder_Blockout.blend")
    render_review(scene, cameras, args.output, args.views or tuple(cameras)[:6], args.width, args.samples)


def export_guide_edits(output):
    profile = json.loads(bpy.data.texts["Black alder editable profile.json"].as_string())
    baseline = json.loads(bpy.data.texts["Anatomical graph.json"].as_string())
    manual = profile.setdefault("guide_overrides", {})
    for guide in bpy.data.collections["SOURCE_GUIDES"].objects:
        name = guide.name.removeprefix("Guide_")
        points = [[*point.co, point.radius] for point in guide.data.splines[0].bezier_points]
        original = baseline[name]["points_xyz_radius_m"]
        changed = len(original) != len(points) or any(abs(v - w) > 0.00001 for a, b in zip(points, original) for v, w in zip(a, b))
        if changed:
            manual[name] = points
    path = output / "black_alder_guide_edits.json"
    path.write_text(json.dumps(profile, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(manual)} explicitly edited guides to {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("blockout", "production", "render", "export", "guides"))
    parser.add_argument("output", type=lambda value: Path(value).resolve())
    parser.add_argument("--profile", type=Path, default=HERE / "black_alder_hero.json")
    parser.add_argument("--maps-from", type=Path, help="Reuse matching maps from an earlier staging run")
    parser.add_argument("--views", nargs="+", default=[])
    parser.add_argument("--width", type=int, default=900)
    parser.add_argument("--samples", type=int, default=16)
    parser.add_argument("--neutral", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if args.output.exists() and any(args.output.iterdir()):
        raise FileExistsError(f"Choose an empty staging directory: {args.output}")
    if args.width < 256 or args.samples < 1:
        raise ValueError("Use a render width of at least 256 px and at least one sample")
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile["units"] != "m" or len(profile["trunk"]) < 3 or len(profile["lod_screen_heights"]) != 3:
        raise ValueError("The profile needs metric guides, a trunk and three LOD thresholds")
    args.output.mkdir(parents=True, exist_ok=True)
    if args.mode == "blockout":
        bpy.ops.wm.read_factory_settings(use_empty=True)
        blockout(profile, args)
    elif args.mode == "guides":
        export_guide_edits(args.output)
    else:
        from alder_production import production, render_selected, export_selected

        if args.mode == "production":
            bpy.ops.wm.read_factory_settings(use_empty=True)
            production(profile, args, save)
        elif args.mode == "render":
            render_selected(args)
        else:
            export_selected(profile, args.output)


if __name__ == "__main__":
    main()
