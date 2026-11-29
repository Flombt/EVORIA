"""Build, review or re-export TREE_BANYAN_HERO_01 in Blender background mode."""

import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True

if str(Path(__file__).parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).parent))

import bpy
from mathutils import Vector

from banyan_architecture import lateral_axes, make_guides, read_guide_overrides, scaffold
from banyan_review import OVERVIEW, create_review, render, review_material
from oak_geometry import MeshData, tube


PROFILE = Path(__file__).with_name("banyan_hero.json")


def new_collection(name, parent=None):
    result = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(result)
    return result


def blockout(args, profile):
    nodes = scaffold(profile, args.site)
    levels = lateral_axes(profile, nodes, max_order=3)
    guides = new_collection("SOURCE_GUIDES")
    make_guides(nodes, guides)
    guides.hide_render = True
    guides.hide_viewport = True
    main = new_collection("BLOCKOUT")
    data = MeshData()
    for node in nodes.values():
        if node.kind != "aerial":
            tube(data, node.axis, 24 if node.kind == "stem" else 12, step=2)
    data.object("Axes and anchorage", [review_material("Cool clay", (.42, .37, .31))], main)
    crown = new_collection("CROWN_VOLUMES")
    clay = review_material("Crown masses", (.26, .32, .25))
    for j, node in enumerate(levels[3]):
        if j % 2 == 0:
            continue
        p, _, _ = node.axis.at(.83)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, location=p + Vector((0, 0, .60)))
        obj = bpy.context.object
        obj.users_collection[0].objects.unlink(obj)
        crown.objects.link(obj)
        obj.scale = (.94 + .13 * (j % 3), 1.02, .58 + .08 * (j % 2))
        obj.data.materials.append(clay)
        for polygon in obj.data.polygons:
            polygon.use_smooth = True
    review = new_collection("REVIEW")
    create_review(review, args.site, blockout=True)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=.23, depth=1.70, location=(-1.8, -3.15, .85))
    ref = bpy.context.object
    ref.name = "Eye-height reference 1.70m"
    ref.data.materials.append(review_material("Scale marker", (.61, .27, .09)))
    if args.renders:
        render(args.renders / "crown", args.views, args.width, args.height, args.samples, args.light)
        crown.hide_render = True
        render(args.renders / "wood", args.views, args.width, args.height, args.samples, args.light)


def parse():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("blockout", "build", "render", "export", "terrain", "finish-source"))
    parser.add_argument("--profile", type=Path, default=PROFILE)
    parser.add_argument("--maps", type=Path, help="Reuse matching Textures and SourceTextures from a staged build")
    parser.add_argument("--stage", type=Path, help="New working directory for source, textures and exports")
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--views", nargs="+", default=list(OVERVIEW)[:6])
    parser.add_argument("--width", type=int, default=1200)
    parser.add_argument("--height", type=int, default=760)
    parser.add_argument("--samples", type=int, default=36)
    parser.add_argument("--light", choices=("daylight", "neutral", "raking", "overcast"), default="daylight")
    parser.add_argument("--site", choices=("level", "slope", "laterite"), default="level")
    parser.add_argument("--lod", type=int, choices=(0, 1, 2), default=0)
    parser.add_argument("--edited-guides", action="store_true", help="Read flagged curves from the currently open source")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.action in ("build", "export", "finish-source") and args.stage is None:
        parser.error("build, export and finish-source require --stage")
    if args.action in ("render", "terrain") and args.renders is None:
        parser.error("render and terrain require --renders")
    if min(args.width, args.height, args.samples) < 1:
        parser.error("render dimensions and samples must be positive")
    return args


def main():
    args = parse()
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile["id"] != "TREE_BANYAN_HERO_01" or profile["units"] != "m" or len(profile["leaves"]) != 5:
        raise ValueError("Wrong tree, units or leaf catalogue in the profile")
    if args.stage:
        args.stage = args.stage.resolve()
        args.stage.mkdir(parents=True, exist_ok=True)
        if any(args.stage.iterdir()):
            raise FileExistsError(f"Choose an empty staging directory: {args.stage}")
    overrides = read_guide_overrides() if args.edited_guides else {}
    if args.action in ("blockout", "build"):
        bpy.ops.wm.read_factory_settings(use_empty=True)
    if args.action == "blockout":
        blockout(args, profile)
    elif args.action == "render":
        for i in range(3):
            lod = bpy.data.collections[f"LOD{i}"]
            lod.hide_render = lod.hide_viewport = i != args.lod
        render(args.renders, args.views, args.width, args.height, args.samples, args.light)
    elif args.action == "terrain":
        from banyan_terrain import terrain_cases
        terrain_cases(profile, args)
    else:
        from banyan_production import build, export, save_source
        if args.action == "build":
            build(profile, args, overrides)
        elif args.action == "finish-source":
            save_source(args.stage / (profile["id"] + ".blend"))
        else:
            export(args.stage, profile)


if __name__ == "__main__":
    main()
