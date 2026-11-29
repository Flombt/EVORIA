"""Build or review the editable Evoria Scots pine with Blender's embedded Python."""

import argparse
import json
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from oak_geometry import MeshData, tube
from oak_review import base_material, camera_at, configure_scene, render_views
from pine_growth import distal_growth, edited_guides, framework, guide_object
from produce_oak import collection, save


BLOCK_VIEWS = {
    "01-front": ((0, -44, 15.6), (0, 0, 12.3), 27.2),
    "02-profile": ((44, 0, 15.6), (0, 0, 12.3), 27.2),
    "03-rear": ((0, 44, 15.6), (0, 0, 12.3), 27.2),
    "04-top": ((0, 0, 53), (0, 0, 0), 14.2),
    "05-eye": ((-3.2, -30, 1.70), (0, 0, 11.8), 33),
    "06-under": ((2.8, -5.2, 1.70), (0, 0, 14.6), 23),
}


def reviewed_poses(owner, definitions):
    result = []
    for name, spec in definitions.items():
        camera = camera_at(name, spec, owner)
        if name == "04-top":
            camera.data.type = "ORTHO"
            camera.data.ortho_scale = spec[2]
        elif name not in {"01-front", "02-profile", "03-rear"}:
            camera.data.type = "PERSP"
            camera.data.lens = spec[2]
        camera.data.clip_start = 0.005
        result.append(camera)
    return result


def blockout(profile, args, overrides):
    structure = collection("BLOCKOUT")
    source = collection("SOURCE_GUIDES")
    review = collection("REVIEW")
    trunk, roots, limbs = framework(profile, overrides)
    distal, _ = distal_growth(trunk, limbs, profile, overrides)
    groups = [(trunk, ""), *((root, "Trunk") for root in roots), *((axis, "Trunk") for axis in limbs), *distal]
    clay = base_material("Clay", (0.35, 0.31, 0.27))
    mesh = MeshData()
    for axis, parent in groups:
        obj = guide_object(axis, source, parent)
        obj.name = f"Guide_{axis.name}"
        tube(mesh, axis, 14 if axis.order < 2 else 6)
    mesh.object("Pine Skeleton", [clay], structure)
    source.hide_render = True
    bpy.ops.mesh.primitive_cube_add(size=1, location=(1.65, -0.18, 0.85))
    marker = bpy.context.object
    marker.name = "Eye height 1.70 m"
    marker.dimensions = (0.28, 0.23, 1.7)
    marker.data.materials.append(base_material("Scale", (0.13, 0.23, 0.33)))
    axis = Vector((0, 0, 1))
    marker["Axis"] = tuple(axis)
    bpy.ops.mesh.primitive_plane_add(size=200)
    bpy.context.object.data.materials.append(base_material("Stage", (0.23, 0.25, 0.24)))
    scene = configure_scene(review)
    cameras = reviewed_poses(review, BLOCK_VIEWS)
    scene.camera = cameras[0]
    save(args.scratch / "ScotsPineBlockout.blend")
    render_views(scene, cameras, args.scratch / "blockout", 650, 730, 10)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("blockout", "production", "render", "export"))
    parser.add_argument("--scratch", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--guides", type=Path)
    parser.add_argument("--prepared-maps", type=Path, help="Reuse maps staged by an earlier build of the same profile")
    parser.add_argument("--views", nargs="+")
    parser.add_argument("--resolution", type=int, default=980)
    parser.add_argument("--samples", type=int, default=24)
    parser.add_argument("--neutral", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    args.scratch = args.scratch.resolve()
    args.scratch.mkdir(parents=True, exist_ok=True)
    if args.output:
        args.output = args.output.resolve()
    profile = json.loads((HERE / "scots_pine_hero.json").read_text(encoding="utf-8"))
    if profile["units"] != "m" or profile["identifier"] != "TREE_SCOTS_PINE_HERO_01":
        parser.error("Unsupported model profile or units")
    if args.mode in {"blockout", "production"}:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    if args.mode == "blockout":
        blockout(profile, args, edited_guides(args.guides))
    else:
        from pine_production import export_tree, production, render_selected

        if args.mode == "production":
            if not args.output or args.output.exists():
                parser.error("Production requires a fresh output path to protect the editable source")
            production(profile, args, edited_guides(args.guides))
        elif args.mode == "export":
            if not args.output:
                parser.error("Specify an export output directory")
            export_tree(args.output)
        else:
            render_selected(args)


if __name__ == "__main__":
    main()
