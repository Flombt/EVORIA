"""Generate, export or review TREE_OLIVE_HERO_01 with Blender 5.2."""

import argparse
import json
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from oak_review import base_material
from olive_growth import OliveMesh, authored, axis_curves, grow_crown, sweep
from olive_review import capture, setup_review
from produce_oak import collection, save


def blockout(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    structure, limbs, _ = authored(profile)
    levels = grow_crown(limbs, profile["seed"])
    guides = collection("SOURCE_GUIDES")
    axis_curves(structure + levels[2] + levels[3], guides)
    guides.hide_render = guides.hide_viewport = True
    cage = OliveMesh()
    for growth in structure + levels[2] + levels[3] + levels[4]:
        sweep(cage, growth, 36 if growth.axis.order < 2 else 8)
    wood = base_material("Blockout clay", (0.30, 0.288, 0.261))
    cage.object("Olive wood silhouette", [wood, wood], collection("BLOCKOUT"))
    scene, _, cameras = setup_review(neutral=True)
    if args.output:
        save(args.output)
    capture(scene, cameras, args)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "olive_hero.json")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--stage", type=Path)
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--views", nargs="+")
    parser.add_argument("--width", type=int, default=1450)
    parser.add_argument("--height", type=int, default=1160)
    parser.add_argument("--samples", type=int, default=28)
    parser.add_argument("--blockout", action="store_true")
    parser.add_argument("--render-only", action="store_true")
    parser.add_argument("--export-only", action="store_true")
    parser.add_argument("--guides-from-current", action="store_true")
    parser.add_argument("--neutral", action="store_true")
    parser.add_argument("--station", choices=("Limestone", "Flat", "Slope"), default="Limestone")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if args.output and args.output.exists():
        parser.error("Choose a new output path so that the existing .blend stays safe.")
    if args.blockout:
        if not args.renders:
            parser.error("--blockout requires --renders")
        blockout(profile, args)
        return
    from olive_production import export_tree, production, render_current

    if args.render_only:
        if not args.renders:
            parser.error("--render-only requires --renders")
        render_current(args)
    elif args.export_only:
        if not args.stage:
            parser.error("--export-only requires --stage")
        export_tree(profile["id"], args.stage)
        if args.renders:
            render_current(args)
    else:
        if not args.stage or not args.output:
            parser.error("Production requires --stage and --output")
        production(profile, args)


if __name__ == "__main__":
    main()
