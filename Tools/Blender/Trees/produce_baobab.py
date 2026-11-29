"""Generate and review the editable Evoria Adansonia digitata HERO."""

import argparse
import json
from pathlib import Path
import sys

import bpy

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from baobab_growth import architecture, guide_collection, joined_wood, sweep
from baobab_review import render_review, setup_review
from oak_geometry import MeshData
from oak_review import base_material
from produce_oak import collection, save


def clay(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene, _ = setup_review(clay=True)
    group = collection("Clay")
    structural, roots, levels = architecture(profile)
    guides = collection("SOURCE_GUIDES")
    guide_collection(structural + roots + levels[2] + levels[3], guides)
    guides.hide_render = guides.hide_viewport = True
    material = base_material("Clay reference", (0.28, 0.31, 0.31), 0.78)
    joined_wood(structural + roots, profile, material, group)
    detail = MeshData()
    for axis in levels[2] + levels[3]:
        sweep(detail, axis, 10 if axis.order == 2 else 7)
    detail.object("Secondary structure", [material], group)
    if args.output:
        save(args.output)
    render_review(scene, args)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "baobab_hero.json")
    parser.add_argument("--mode", choices=("clay", "production", "export", "review", "refresh-organs"), default="production")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--guides-from", type=Path, help="Read artist-edited stem, limb and root control points.")
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--views", nargs="+", default=[])
    parser.add_argument("--light", choices=("natural", "neutral", "backlight"), default="natural")
    parser.add_argument("--station", choices=("Flat", "Slope", "Laterite"))
    parser.add_argument("--dry", action="store_true", help="Inspect the leafless state without flowering.")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=1050)
    parser.add_argument("--samples", type=int, default=32)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if args.views and args.renders is None:
        parser.error("--views requires --renders")
    if args.mode in {"production", "refresh-organs"} and (args.output is None or args.assets is None):
        parser.error(f"{args.mode} requires --output and --assets in a fresh staging directory")
    if args.mode == "export" and args.assets is None:
        parser.error("export requires a fresh --assets directory")

    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile["id"] != "TREE_BAOBAB_HERO_01" or profile["units"] != "m":
        parser.error("Expected the baobab HERO profile in metres")
    if args.output is not None and args.output.exists():
        parser.error(f"Choose a new file to preserve artist edits: {args.output}")
    if args.guides_from:
        bpy.ops.wm.open_mainfile(filepath=str(args.guides_from.resolve()))

        def points(name):
            obj = bpy.data.objects["Guide_" + name]
            return [(*(obj.matrix_world @ p.co), p.radius) for p in obj.data.splines[0].bezier_points]

        profile["stem"] = points("Stem")
        for record in profile["limbs"] + profile["roots"]:
            record["points"] = points(record["name"])
    print(f"{profile['id']} v{profile['generatorVersion']} · seed {profile['seed']} · Blender {bpy.app.version_string}",
          flush=True)
    if args.mode == "clay":
        clay(profile, args)
    elif args.mode == "review":
        render_review(bpy.data.scenes["Baobab Field Review"], args)
    else:
        from baobab_production import export_model, produce, refresh_organs
        if args.mode == "production":
            produce(profile, args)
        elif args.mode == "refresh-organs":
            refresh_organs(profile, args)
        else:
            export_model(profile, args.assets)


if __name__ == "__main__":
    main()
