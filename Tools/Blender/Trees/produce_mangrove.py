"""Build, export or review the Rhizophora mangle hero from Blender's CLI."""

import argparse
import json
from pathlib import Path
import random
import sys

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

from mangrove_growth import MangroveMesh, fixed_axes, grow_fans, grow_roots, sweep, write_guides
from mangrove_review import BLOCKOUT_VIEWS, collection, move_object, scale_reference, setup_review, station_mesh
from oak_review import base_material, render_views


def clean_start():
    for obj in list(bpy.context.scene.objects):
        bpy.data.objects.remove(obj, do_unlink=True)


def save_new(path, compress=False):
    destination = path.resolve()
    if destination.exists():
        raise FileExistsError(f"Choose a new Blender file: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    print(f"Save Blender source to {destination} (compressed={compress})", flush=True)
    result = bpy.ops.wm.save_as_mainfile(filepath=str(destination), compress=compress, relative_remap=False)
    if "FINISHED" not in result or not destination.is_file():
        raise IOError(f"Blender did not save {destination}: {result}")


def blockout(profile, args):
    clean_start()
    scene = bpy.context.scene
    scene.name = "Red Mangrove Blockout"
    root = scene.collection
    guides = collection("SOURCE_GUIDES", root)
    wood = collection("BLOCKOUT_FRAME", root)
    crown = collection("BLOCKOUT_CANOPY_ENVELOPES", root)
    review = collection("REVIEW", root)
    scaffold, primary, parents = fixed_axes(profile)
    roots = primary + grow_roots(profile, primary, parents, random.Random(profile["seed"] + 63))
    fans = grow_fans(profile, scaffold, parents, random.Random(profile["seed"] + 11))
    write_guides(scaffold + roots + [axis for _, axis in fans], parents, guides)
    grey = base_material("Blockout_Wood", (0.27, 0.229, 0.181))
    pale = base_material("Blockout_Canopy", (0.37, 0.37, 0.34))
    material = base_material("Blockout_Substrate", (0.185, 0.172, 0.154))
    mesh = MangroveMesh()
    for axis in scaffold + roots:
        sweep(mesh, axis, 13 if axis.order < 2 else 8)
    for _, axis in fans:
        sweep(mesh, axis, 6)
    mesh.object(profile["id"] + "_Blockout", [grey], wood)
    for index, (_, axis) in enumerate(fans):
        end, heading, _ = axis.at(0.92)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=end)
        seed = bpy.context.object
        seed.name = f"Envelope_{index:03d}"
        seed.scale = (0.46 + axis.phase * 0.24, 0.45 + axis.phase * 0.17, 0.26 + axis.phase * 0.25)
        seed.rotation_euler = Vector((heading.x, heading.y, 0.20)).to_track_quat("X", "Z").to_euler()
        seed.data.materials.append(pale)
        move_object(seed, crown)
    station_mesh(review, args.station, material)
    scale_reference(review)
    _, cameras = setup_review(review)
    save_new(args.output, compress=True)
    if args.renders:
        names = args.views or BLOCKOUT_VIEWS
        render_views(scene, [cameras[name] for name in names], args.renders, args.width, args.height, args.samples)
        crown.hide_render = True
        render_views(scene, [cameras["01-front"], cameras["07-roots"]], args.renders / "axes", args.width, args.height, args.samples)
    footprint = tuple(round(max(axis.points[-1][k] for axis in roots) - min(axis.points[-1][k] for axis in roots), 3) for k in (0, 1))
    print(f"Blockout: {len(scaffold)} main axes, {len(roots)} root axes, {len(fans)} fans, root footprint {footprint}", flush=True)


def profile_from_guides(profile, output):
    """Write a new profile from the artist-edited, named structural guides."""
    if output.exists():
        raise FileExistsError(f"Choose a new profile path: {output}")
    if not bpy.data.filepath:
        raise ValueError("Open a generated Blender source or blockout first.")

    def points(name):
        curve = bpy.data.objects.get(name)
        if curve is None or curve.type != "CURVE" or len(curve.data.splines) != 1 or curve.data.splines[0].type != "POLY":
            raise ValueError(f"A polyline structural guide is required for {name}.")
        scale = curve.matrix_world.to_scale()
        if max(scale) - min(scale) > 0.001:
            raise ValueError(f"Apply uniform scaling to {name} before writing a profile.")
        result = []
        for point in curve.data.splines[0].points:
            location = curve.matrix_world @ point.co.xyz
            result.append([round(component, 6) for component in (*location, point.radius * scale.x)])
        if len(result) < 2 or any(p[3] <= 0 for p in result):
            raise ValueError(f"{name} needs at least two points with positive radii.")
        return result

    profile["trunk"] = points("Trunk")
    profile["limbs"] = {name: points(name) for name in profile["limbs"]}
    for name, record in profile["roots"].items():
        record["points"] = points("Root_" + name)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(profile, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "mangrove_hero.json")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--station", choices=("flat", "slope", "mud"), default="flat")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--blockout", action="store_true")
    mode.add_argument("--render-only", action="store_true")
    mode.add_argument("--export-only", action="store_true")
    mode.add_argument("--bake-only", action="store_true")
    mode.add_argument("--profile-from-guides", action="store_true")
    parser.add_argument("--neutral", action="store_true")
    parser.add_argument("--views", nargs="+")
    parser.add_argument("--tide", type=float, default=-1)
    parser.add_argument("--width", type=int, default=1100)
    parser.add_argument("--height", type=int, default=1180)
    parser.add_argument("--samples", type=int, default=28)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if (profile["species"], profile["units"], profile["generator_version"]) != ("Rhizophora mangle", "metres", 1):
        parser.error("Expected the metre-scale Rhizophora mangle v1 growth profile.")
    if args.blockout:
        if not args.output:
            parser.error("--blockout requires --output")
        blockout(profile, args)
        return
    if args.profile_from_guides:
        if not args.output:
            parser.error("--profile-from-guides requires --output")
        profile_from_guides(profile, args.output)
        return

    from mangrove_production import bake, export_tree, production, render_selected

    if args.render_only:
        if not args.renders:
            parser.error("--render-only requires --renders")
        render_selected(args)
    elif args.export_only:
        if not args.assets:
            parser.error("--export-only requires --assets")
        export_tree(profile["id"], args.assets)
    elif args.bake_only:
        if not args.assets or not args.output:
            parser.error("--bake-only requires --assets and --output")
        bake(args)
    else:
        if not args.assets or not args.output:
            parser.error("Production requires --assets and --output")
        production(profile, args)


if __name__ == "__main__":
    main()
