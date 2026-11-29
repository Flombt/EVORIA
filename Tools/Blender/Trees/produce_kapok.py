"""Build, render or re-export the editable Evoria Kapok from Blender 5.2."""

import argparse
import json
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

from kapok_geometry import fused_wood, fit_art_directed_guides, make_guides, skeleton
from kapok_review import VIEWS, base_material, metric_reference, render_named, review_stage


def collection(name, parent=None, hidden=False):
    owner = bpy.data.collections.new(name)
    (bpy.context.scene.collection if parent is None else parent).children.link(owner)
    owner.hide_render = hidden
    owner.hide_viewport = hidden
    return owner


def save_source(path, pack=True):
    path = path.resolve()
    if path.exists():
        raise FileExistsError(f"Choose a fresh staging file: {path}")
    path.parent.mkdir(exist_ok=True, parents=True)
    if pack:
        bpy.ops.file.pack_all()
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.clip_end = 420
                area.spaces.active.region_3d.view_distance = 58
                area.spaces.active.region_3d.view_location = (0, 0, 19)
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)


def validate_profile(profile):
    if profile["id"] != "TREE_KAPOK_HERO_01" or profile["unit"] != "meter":
        raise ValueError("Kapok profile must declare the HERO id and metre units")
    for rows in [profile["stem"], *profile["boughs"].values()]:
        if len(rows) < 2 or any(len(row) != 4 or row[3] <= 0 for row in rows):
            raise ValueError("Axes require at least two xyz/radius guide points")
    for spec in profile["roots"].values():
        rows = spec["section"]
        if len(rows) < 2 or any(len(row) != 5 or row[1] <= row[3] or row[2] <= 0 for row in rows):
            raise ValueError("Root sections require distance, crest, half-width, buried depth and lateral deflection")
        if any(a[0] >= b[0] for a, b in zip(rows, rows[1:])):
            raise ValueError("Root section distances must increase")


def blockout(profile, args):
    scene = review_stage(collection("REVIEW"), blockout=True)
    solid = fused_wood(profile, skeleton(profile), base_material("Untextured scaffold", (.27, .293, .3)),
                       collection("Scaffold Blockout"), .079)
    solid["species"] = profile["species"]
    metric_reference(bpy.data.collections["REVIEW"])
    guides = collection("SOURCE_GUIDES", hidden=True)
    make_guides(guides, skeleton(profile), profile["roots"])
    scene.camera = scene.objects["04-three-quarter"]
    save_source(args.output, pack=False)
    render_named(scene, args.views, args.renders, args.width, args.height, args.samples, args.light)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "kapok_hero.json")
    parser.add_argument("--guides-from", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--views", nargs="+", choices=VIEWS)
    parser.add_argument("--width", type=int, default=1500)
    parser.add_argument("--height", type=int, default=1060)
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--light", choices=["natural", "neutral", "raking"], default="natural")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--blockout", action="store_true")
    mode.add_argument("--render-only", action="store_true")
    mode.add_argument("--export-only", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ())
    if args.views and not args.renders:
        parser.error("Named views require --renders")
    if args.render_only:
        render_named(bpy.context.scene, args.views, args.renders, args.width, args.height, args.samples, args.light)
        return
    if args.export_only:
        if not args.assets:
            parser.error("--export-only requires --assets")
        from kapok_production import export_tree

        export_tree(args.assets)
        return
    if not args.output or (not args.blockout and not args.assets):
        parser.error("Generation requires --output and production requires --assets")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if args.guides_from:
        fit_art_directed_guides(profile, args.guides_from)
    validate_profile(profile)
    if args.blockout:
        blockout(profile, args)
    else:
        from kapok_production import produce

        produce(profile, args)


if __name__ == "__main__":
    main()
