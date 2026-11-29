"""Produce, inspect or re-export the Evoria sweet chestnut using Blender."""

import argparse
import json
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

from chestnut_growth import ChestnutMesh, STATIONS, ground_mesh, grow, source_controls, sweep, write_guides
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, save


TREE_VIEWS = {
    "01-front": ((0, -49, 12.1), (0, 0, 12.1), 28.8),
    "02-profile": ((49, 0, 12.1), (0, 0, 12.1), 28.8),
    "03-rear": ((0, 49, 12.1), (0, 0, 12.1), 28.8),
    "04-three-quarter": ((26.5, -36.0, 8.6), (0, 0.08, 11.8), 46),
    "05-eye-level": ((3.5, -7.2, 1.70), (-0.40, 0.20, 7.10), 23),
    "06-top": ((0, 0, 49), (0, 0.035, 11), 20.8),
    "07-collet": ((-3.0, -3.4, 1.34), (-0.79, -0.88, 0.32), 33),
    "08-branches": ((5.8, -10, 4.4), (0.38, -0.22, 8.05), 49),
    "09-bark-20cm": ((-0.38, -0.82, 1.30), (-0.24, -0.57, 1.30), 53),
}
BOTANY_VIEWS = ("10-leaf-face", "11-leaf-reverse", "12-fruit-and-catkin", "13-shoot-backlight")
STATION_VIEWS = ("14-slope", "15-stony")


def cameras_for(collection_owner, names=tuple(TREE_VIEWS)):
    cameras = [camera_at(name, TREE_VIEWS[name], collection_owner) for name in names]
    for camera in cameras:
        if camera.name == "06-top":
            camera.data.type = "ORTHO"
            camera.data.ortho_scale = TREE_VIEWS[camera.name][2]
    return cameras


def blockout(profile, args):
    guides = collection("SOURCE_GUIDES")
    wood = collection("Clay architecture")
    review = collection("REVIEW")
    scaffold, roots, levels, relatives = grow(profile, args.station, source_controls(args.guide_blend), max_order=3)
    write_guides([*scaffold, *roots], relatives, guides)
    clay = base_material("Matte grey clay", (0.28, 0.275, 0.261))
    mesh = ChestnutMesh()
    for axis in [*scaffold, *roots, *levels[2], *levels[3]]:
        sweep(mesh, axis, relatives[axis.name][1], 36 if axis.order < 2 else 8, detail=False, step=2)
    mesh.object("Chestnut blockout", [clay], wood)
    ground_mesh(review, base_material("Grey review floor", (0.16, 0.18, 0.175)), args.station, 120, 64)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.062, depth=1.70, location=(2.3, -0.58, 0.85))
    ruler = bpy.context.object
    ruler.name = "Human height 1.70 m"
    ruler.data.materials.append(base_material("Scale reference", (0.65, 0.30, 0.095)))
    scene = configure_scene(review)
    guides.hide_viewport = guides.hide_render = True
    cameras = cameras_for(review, tuple(TREE_VIEWS)[:6])
    scene.camera = cameras[3]
    scene.render.resolution_x, scene.render.resolution_y = 950, 950
    save(args.output)
    if args.renders:
        render_views(scene, cameras, args.renders, args.width, args.height, args.samples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "chestnut_hero.json")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--guide-blend", type=Path, help="Reuse edited primary controls from a flat-station source")
    parser.add_argument("--station", choices=STATIONS, default="Flat")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--blockout", action="store_true")
    mode.add_argument("--export-only", action="store_true")
    mode.add_argument("--render-only", action="store_true")
    mode.add_argument("--refresh-part", metavar="PART", choices=("Catkin", "MixedCatkin", "BurrGreen", "BurrRipe", "BurrOpen", "Nut", "LeafLitter"))
    parser.add_argument("--neutral", action="store_true")
    parser.add_argument("--views", nargs="+", choices=[*TREE_VIEWS, *BOTANY_VIEWS, *STATION_VIEWS],
                        default=[*TREE_VIEWS, *BOTANY_VIEWS, *STATION_VIEWS])
    parser.add_argument("--width", type=int, default=1200)
    parser.add_argument("--height", type=int, default=1200)
    parser.add_argument("--samples", type=int, default=24)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile.get("species") != "Castanea sativa" or profile.get("units") != "m" or profile.get("generator_version") != 1:
        parser.error("Expected a Castanea sativa profile in metres at generator version 1.")
    if args.blockout:
        if args.output is None or args.output.exists():
            parser.error("--blockout requires a new --output path")
        bpy.ops.wm.read_factory_settings(use_empty=True)
        blockout(profile, args)
        return

    from chestnut_production import export, produce, refresh_part, render

    if args.render_only:
        if not args.renders:
            parser.error("--render-only requires --renders")
        render(args)
    elif args.export_only:
        if not args.assets:
            parser.error("--export-only requires --assets")
        export(profile["id"], args.assets)
    elif args.refresh_part:
        if not args.output or not args.assets or args.output.exists() or args.assets.exists():
            parser.error("A part refresh requires new --output and --assets paths.")
        refresh_part(profile, args)
    else:
        if not args.output or not args.assets or args.output.exists() or args.assets.exists():
            parser.error("Production requires new --output and --assets paths")
        bpy.ops.wm.read_factory_settings(use_empty=True)
        produce(profile, args, PROJECT, cameras_for)


if __name__ == "__main__":
    main()
