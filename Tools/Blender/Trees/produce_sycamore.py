"""Produce and review the Evoria sycamore. Run with Blender's bundled Python."""

import argparse
import json
from pathlib import Path
import sys

import bpy

TOOLS = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOLS))

from beech_growth import BeechMesh
from oak_geometry import MeshData, create_guides
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, save, unit_reference
from sycamore_growth import family, grow, sweep, terrain


VIEWS = {
    "01-front": ((0, -45, 15), (0, 0, 13), 29.4),
    "02-profile": ((45, 0, 15), (0, 0, 13), 29.4),
    "03-rear": ((0, 45, 15), (0, 0, 13), 29.4),
    "04-three-quarter": ((29, -34, 9.8), (0.2, 0.4, 12.7), 48),
    "05-under-canopy": ((2.6, -7.0, 1.65), (0.5, 0.65, 14), 20),
    "06-collet": ((-2.78, -2.67, 1.17), (-0.43, -0.31, 0.54), 39),
    "07-top": ((0.25, 0.57, 52), (0.25, 0.57, 10), 18.6),
    "08-bark": ((0.24, -0.90, 1.43), (0.09, -0.44, 1.42), 48),
    "09-fork": ((-2.4, -4.75, 2.5), (-0.29, -0.18, 6.10), 46),
    "10-distance": ((5.9, -9.2, 1.65), (0.23, 0.4, 10.0), 28),
    "11-trail": ((18.1, -23.9, 1.65), (0.22, 0.4, 12.9), 31),
}


def ground(profile, station, owner, material, radius, steps):
    data = MeshData()
    for j in range(steps + 1):
        y = (2 * j / steps - 1) * radius
        for i in range(steps + 1):
            x = (2 * i / steps - 1) * radius
            data.vertices.append((x, y, terrain(profile, station, x, y)))
    for j in range(steps):
        for i in range(steps):
            start = j * (steps + 1) + i
            ids = (start, start + 1, start + steps + 2, start + steps + 1)
            data.face(ids, [(data.vertices[k][0] / 1.9, data.vertices[k][1] / 1.9) for k in ids])
    return data.object(f"Review_{station}_Ground", [material], owner)


def cameras(owner):
    result = {name: camera_at(name, view, owner) for name, view in VIEWS.items()}
    result["07-top"].data.type = "ORTHO"
    result["07-top"].data.ortho_scale = VIEWS["07-top"][2]
    return result


def blockout(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    owner = collection("Sycamore anatomical blockout")
    review = collection("Review")
    guides = collection("Source guides")
    primaries, roots, layers = grow(profile, "Flat")
    indices = {axis.name: i for i, axis in enumerate(primaries)}
    create_guides(primaries + roots + layers[2], guides)
    guides.hide_render = True
    guides.hide_viewport = True
    form = BeechMesh()
    for axis in primaries + roots + layers[2] + layers[3]:
        sweep(form, axis, 32 if axis.order == 0 else 12 if axis.order == 1 else 6,
              family(axis, indices), step=2 if axis.order < 2 else 1, simple=True)
    clay = base_material("Neutral terracotta", (0.32, 0.255, 0.207))
    form.object("Stem, scaffold, root system and paired laterals", [clay], owner)
    ground(profile, "Flat", review, base_material("Floor", (0.128, 0.146, 0.138)), 119, 2)
    unit_reference(review, base_material("Scale survey mark", (0.48, 0.31, 0.135)))
    marker = bpy.data.objects["UnitReference_1m"]
    marker.location = (1.8, -0.25, 0)
    marker.scale.z = 1.7
    scene = configure_scene(review)
    views = cameras(review)
    scene.camera = views["04-three-quarter"]
    print(f"Scaffolds={len(primaries)}, roots={len(roots)}, laterals={[len(x) for x in layers.values()]}", flush=True)
    save(args.output)
    render_views(scene, [views[n] for n in (args.views or list(VIEWS)[:5] + ["07-top"])],
                 args.renders, args.size, args.size, args.samples)


def main():
    command = argparse.ArgumentParser(description=__doc__)
    modes = command.add_mutually_exclusive_group()
    modes.add_argument("--blockout", action="store_true")
    modes.add_argument("--render-only", action="store_true")
    modes.add_argument("--export-only", action="store_true")
    command.add_argument("--profile", type=Path, default=TOOLS / "sycamore_hero.json")
    command.add_argument("--output", type=Path)
    command.add_argument("--assets", type=Path)
    command.add_argument("--renders", type=Path)
    command.add_argument("--views", nargs="+")
    command.add_argument("--size", type=int, default=1120)
    command.add_argument("--samples", type=int, default=24)
    command.add_argument("--neutral", action="store_true")
    args = command.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile["units"] != "m" or profile["species"] != "Acer pseudoplatanus":
        command.error("Expected the sycamore profile in meters.")
    if args.blockout:
        if not args.output or not args.renders:
            command.error("--blockout needs --output and --renders.")
        blockout(profile, args)
        return
    from sycamore_production import export, production, review

    if args.render_only:
        if not args.renders:
            command.error("--render-only needs --renders.")
        review(args)
    elif args.export_only:
        if not args.assets or args.assets.exists():
            command.error("--export-only needs a new --assets directory.")
        export(profile, args.assets)
    else:
        if not args.output or not args.assets or args.output.exists() or args.assets.exists():
            command.error("Production needs new --output and --assets paths.")
        production(profile, args)


if __name__ == "__main__":
    main()
