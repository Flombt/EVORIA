"""Build, render and export the Evoria giant sequoia without replacing artist edits."""

import argparse
import json
import math
from pathlib import Path
import random
import sys

import bpy
import bmesh
from mathutils import Vector

TOOL = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOL))

from beech_growth import BeechMesh
from oak_review import base_material
from produce_oak import collection, save
from sequoia_geometry import grow, root_axes, sweep
from sequoia_review import VIEWS, ground, human, light, render, setup


PROFILE = TOOL / "sequoia_hero.json"
REFERENCE = TOOL.parents[2] / "ArtSource/Textures/Trees/Cupressaceae/Sequoiadendron/giganteum/MammutRinde.jpg"
BLOCKOUT_VIEWS = ("01-front", "02-rear", "03-profile", "04-top", "05-eye", "06-scale")
DEFAULT_VIEWS = ("07-panorama", "08-collet", "10-bark-20cm", "11-crown", "12-foliage-upper", "14-cones-and-seeds")


def load_profile(path):
    profile = json.loads(path.read_text(encoding="utf-8"))
    if profile["units"] != "m" or profile["height_m"] <= 0 or len(profile["limbs"]) < 8:
        raise ValueError("Profile requires metres, a height and a mapped mature crown")
    highest = max(point[2] for point in profile["trunk"])
    if abs(highest - profile["height_m"]) > 0.5 or any(point[3] <= 0 for point in profile["trunk"]):
        raise ValueError("The leader must match the height and have strictly positive radii")
    return profile


def canopy_proxy(nodes, owner, material, seed):
    prototype = bmesh.new()
    bmesh.ops.create_icosphere(prototype, subdivisions=2, radius=1.0)
    prototype.verts.index_update()
    vertices = [v.co.copy() for v in prototype.verts]
    faces = [tuple(v.index for v in f.verts) for f in prototype.faces]
    prototype.free()
    rng = random.Random(seed)
    shapes = BeechMesh()
    for axis in nodes:
        if axis.dead:
            continue
        for f in (0.46, 0.81, 1.0):
            location, forward, _ = axis.at(f)
            width = rng.uniform(0.18, 0.44)
            rotation = forward.to_track_quat("X", "Z")
            scales = Vector((rng.uniform(0.32, 0.59), width, width * rng.uniform(0.55, 1.05)))
            start = len(shapes.vertices)
            for vertex in vertices:
                shapes.vertices.append(location + rotation @ Vector(tuple(a * b for a, b in zip(vertex, scales))))
            for face in faces:
                shapes.face(tuple(start + i for i in face), [(0, 0)] * len(face))
    shapes.object("Blockout_CrownEnvelope", [material], owner)


def blockout(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    owner = collection("BLOCKOUT")
    review = collection("REVIEW")
    stem, boughs, layers, _, _ = grow(profile)
    clay = base_material("Structure", (0.33, 0.25, 0.17))
    canopy = base_material("Crown mass", (0.155, 0.232, 0.152))
    soil = base_material("Ground plane", (0.23, 0.22, 0.19))
    tubes = BeechMesh()
    for axis in [stem, *boughs, *root_axes(profile), *layers[2], *layers[3]]:
        sweep(tubes, axis, 0, profile["bark_tile_m"], 38 if axis.order < 2 else 7,
              0.72 if axis.order < 2 else 0.45, detail=0)
    tubes.object("Blockout_Axes", [clay], owner)
    canopy_proxy(layers[3], owner, canopy, profile["seed"])
    ground(review, soil)
    human(review)
    scene, cameras = setup(review)
    light(scene, False)
    scene.camera = cameras["01-front"]
    save(args.output / "BLOCKOUT.blend")
    render(scene, cameras, args.output / "blockout", args.views or BLOCKOUT_VIEWS, args.samples, args.scale)


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=PROFILE)
    parser.add_argument("--bark-reference", type=Path, default=REFERENCE)
    parser.add_argument("--output", type=Path, required=True)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--blockout", action="store_true")
    modes.add_argument("--export-only", action="store_true")
    modes.add_argument("--render-only", action="store_true")
    parser.add_argument("--views", nargs="*", choices=tuple(VIEWS))
    parser.add_argument("--samples", type=int, default=24)
    parser.add_argument("--scale", type=int, default=100)
    parser.add_argument("--neutral", action="store_true")
    parser.add_argument("--resume-transfer", action="store_true", help="continue interrupted atlas renders with the same profile and inputs")
    parser.add_argument("--cpu", action="store_true", help="render with Cycles CPU")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    args.output = args.output.resolve()
    if not 1 <= args.scale <= 100 or args.samples < 1:
        parser.error("samples must be positive and scale must be in [1, 100]")
    if not args.render_only and any(args.output.glob("*.blend")):
        parser.error("destination already contains a Blender source, use a fresh directory")
    if not (args.blockout or args.export_only or args.render_only) and not args.bark_reference.is_file():
        parser.error("the public-domain bark reference is required for a full production")
    args.output.mkdir(parents=True, exist_ok=True)
    return args


def main():
    args = cli()
    profile = load_profile(args.profile)
    if args.blockout:
        blockout(profile, args)
        return
    from sequoia_production import export, produce, review
    if args.export_only:
        export(profile, args.output)
    elif args.render_only:
        review(args.output, args.views or DEFAULT_VIEWS, args.samples, args.scale, args.neutral, args.cpu)
    else:
        produce(profile, args)


if __name__ == "__main__":
    main()
