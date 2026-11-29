"""Build, export or render the Evoria white willow with Blender in background mode."""

import argparse
import json
from pathlib import Path
import sys

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oak_geometry import MeshData
from oak_review import base_material
from willow_growth import author_guides, laterals, read_guide_overrides, scaffolds, wood_tube
from willow_review import VIEWS, render, review_scene


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--blockout", action="store_true")
    mode.add_argument("--export-only", action="store_true")
    mode.add_argument("--render-only", action="store_true")
    parser.add_argument("--profile", type=Path, default=Path(__file__).with_name("willow_hero.json"))
    parser.add_argument("--guides-from-blend", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--views", nargs="+", default=["05-hero", "07-roots", "08-fracture", "11-limb"])
    parser.add_argument("--width", type=int, default=1320)
    parser.add_argument("--height", type=int, default=1320)
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--light", choices=["day", "neutral", "backlight", "moon"], default="day")
    parser.add_argument("--terrain", choices=["bank", "slope", "flat"], default="bank")
    parser.add_argument("--water-height", type=float)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if args.blockout or args.render_only:
        if not args.renders:
            parser.error("--renders is required for review")
    elif args.export_only:
        if not args.assets:
            parser.error("--assets is required for export")
    elif args.assets is None or args.output is None:
        parser.error("production requires --output and --assets")
    if args.output and args.output.exists():
        parser.error(f"Choose a fresh source path: {args.output}")
    if args.assets and args.assets.exists() and any(args.assets.iterdir()):
        parser.error(f"Choose a fresh export directory: {args.assets}")
    return args


def collection(name, parent=None):
    result = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(result)
    return result


def clear_startup():
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for group in list(bpy.data.collections):
        bpy.data.collections.remove(group)


def blockout(profile, args):
    clear_startup()
    groups = collection("SOURCE_GUIDES")
    primary, roots = scaffolds(profile)
    levels = laterals(profile, primary, blockout=True)
    author_guides(primary, roots, levels, groups)
    groups.hide_render = groups.hide_viewport = True
    marked_axes = collection("BLOCKOUT")
    wood = base_material("Blockout axes", (0.155, 0.155, 0.153))
    wood_data = MeshData()
    for item in [*primary, *roots, *levels[2]]:
        wood_tube(wood_data, item, 20 if item.order == 0 else 9, 0.2, ridges=0.0)
    wood_data.object("Fust and branching envelope", [wood], marked_axes)
    scene, cameras = review_scene(collection("REVIEW"), profile["water_height"], blockout=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()), compress=True)
    render(scene, cameras, args)


def main():
    args = arguments()
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile["units"] != "m" or profile["identifier"] != "TREE_WHITE_WILLOW_HERO_01":
        raise ValueError("Expected the metric HERO Salix alba profile")
    if args.blockout:
        blockout(profile, args)
        return
    if args.render_only:
        scene = bpy.context.scene
        render(scene, {obj.name: obj for obj in scene.objects if obj.type == "CAMERA"}, args)
        return

    from willow_production import export, produce

    if args.export_only:
        export(profile, args.assets)
    else:
        overrides = read_guide_overrides(args.guides_from_blend) if args.guides_from_blend else None
        clear_startup()
        produce(profile, args, overrides)


if __name__ == "__main__":
    main()
