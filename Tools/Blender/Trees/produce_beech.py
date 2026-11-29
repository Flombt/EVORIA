"""Build, render and export the Evoria Fagus sylvatica source using Blender."""

import argparse
import json
from pathlib import Path
import sys

import bpy

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
sys.path.insert(0, str(HERE))

from beech_growth import BeechMesh, branch_number, grow, sweep
from oak_geometry import create_guides, ground_mesh
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, save


VIEWS = {
    "01-front": ((0.0, -47, 16.8), (0, 0, 14.3), 38.5),
    "02-profile": ((50, 0, 16), (0, 0, 14.6), 38),
    "03-rear": ((0, 49, 16.7), (0, 0, 14.3), 38.5),
    "04-three-quarter": ((23, -48, 10.8), (0.35, 0.28, 14.2), 48),
    "05-canopy": ((1.9, -5.2, 1.68), (-1.7, 1.8, 12.0), 20),
    "06-stem": ((1.08, -3.40, 1.7), (-0.24, -0.02, 1.97), 45),
    "07-root": ((-3.5, -4.2, 1.35), (-0.78, -0.87, 0.31), 39),
    "08-bark-macro": ((0.13, -0.98, 1.58), (-0.09, -0.62, 1.60), 48),
}


def blockout(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    source = collection(profile["id"] + " Clay")
    setup = collection("Silhouette review")
    guides = collection("Primary axes")
    scaffold, roots, levels = grow(profile, args.station)
    create_guides(scaffold + roots, guides)
    guides.hide_viewport = guides.hide_render = True
    directions = {axis.name: index for index, axis in enumerate(scaffold)}
    wood = BeechMesh()
    for axis in scaffold + roots + levels[2] + levels[3]:
        sweep(wood, axis, 28 if axis.order < 2 else 7, branch_number(axis, directions), step=3)
    wood.object("Beech architectural blockout", [base_material("Clay beech", (0.35, 0.296, 0.25))], source)
    ground_mesh(setup, base_material("Neutral baseline", (0.16, 0.18, 0.17)))
    scene = configure_scene(setup)
    camera = [camera_at(name, VIEWS[name], setup) for name in list(VIEWS)[:5]]
    scene.camera = camera[3]
    save(args.output)
    if args.renders:
        render_views(scene, camera, args.renders, 950, 960, 12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "beech_hero.json")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--reference", type=Path, help="Optional CC0 photographic texture reference")
    parser.add_argument("--station", choices=("main", "shallow", "slope", "erosion", "rock"), default="main")
    parser.add_argument("--blockout", action="store_true")
    parser.add_argument("--render-only", action="store_true")
    parser.add_argument("--export-only", action="store_true")
    parser.add_argument("--audit-source", type=Path, help="Inspect the opened Blender file and write a JSON audit")
    parser.add_argument("--neutral", action="store_true")
    parser.add_argument("--bark-color-size", type=int, choices=(2048, 4096), help="Limit bark color for a render comparison")
    parser.add_argument("--views", nargs="+", default=[*VIEWS, "09-leaves", "10-botany", "11-shoots"])
    parser.add_argument("--width", type=int, default=1400)
    parser.add_argument("--height", type=int, default=1350)
    parser.add_argument("--samples", type=int, default=36)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile.get("species") != "Fagus sylvatica":
        parser.error("This architecture is specific to Fagus sylvatica.")
    if args.blockout:
        if args.output is None:
            parser.error("--blockout requires --output")
        blockout(profile, args)
        return
    from beech_production import audit_source, export_botanical_parts, export_tree, production, render_selected

    if args.audit_source is not None:
        audit_source(args.audit_source)
        if not (args.export_only or args.render_only):
            return

    if args.export_only:
        if args.assets is None:
            parser.error("--export-only requires --assets")
        export_tree(profile["id"], args.assets)
        export_botanical_parts(args.assets)
    elif args.render_only:
        if args.renders is None:
            parser.error("--render-only requires --renders")
        if args.bark_color_size is not None:
            image = bpy.data.images["T_Beech_Bark_BaseColor.png"]
            image.scale(args.bark_color_size, args.bark_color_size)
        render_selected(args)
    else:
        if args.assets is None or args.output is None:
            parser.error("production requires --assets and --output")
        production(profile, args, PROJECT, VIEWS)


if __name__ == "__main__":
    main()
