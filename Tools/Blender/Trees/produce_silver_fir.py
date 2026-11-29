"""Build and review TREE_SILVER_FIR_HERO_01 in Blender background mode."""

import argparse
import json
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

from fir_growth import FirMesh, canopy, guides, read_guides, roots, scaffolds, site_height, sweep
from oak_geometry import MeshData
from oak_review import base_material, camera_at, configure_scene, render_views
from produce_oak import collection, save


VIEWS = {
    "01-front": ((0, -61, 16.85), (0, 0, 16.85), 39),
    "02-profile": ((61, 0, 16.85), (0, 0, 16.85), 39),
    "03-rear": ((0, 61, 16.85), (0, 0, 16.85), 39),
    "04-whole": ((29, -52, 8.9), (0.0, 0, 15.9), 48),
    "05-eye": ((2.6, -7.4, 1.70), (-0.3, 0.5, 7.2), 22),
    "06-top": ((0, 0, 50), (0, 0, 0), 15),
    "07-collar": ((1.9, -2.25, 0.86), (0.12, -0.09, 0.44), 42),
    "08-bark": ((0.72, -0.64, 1.50), (0.28, -0.28, 1.49), 47),
    "09-branch": ((-2.1, -8.2, 4.30), (-1.3, -2.7, 5.61), 44),
}


def ground(owner, material, station="Flat", size=40.0, steps=64):
    data = MeshData()
    for j in range(steps + 1):
        for i in range(steps + 1):
            x = size * (i / steps - 0.5)
            y = size * (j / steps - 0.5)
            data.vertices.append((x, y, site_height(x, y, station)))
    for j in range(steps):
        for i in range(steps):
            v = j * (steps + 1) + i
            face = (v, v + 1, v + steps + 2, v + steps + 1)
            data.face(face, [tuple(k / 1.4 for k in data.vertices[w][:2]) for w in face])
    return data.object("ReviewGround_" + station, [material], owner)


def cameras(review):
    result = {name: camera_at(name, spec, review) for name, spec in VIEWS.items()}
    result["06-top"].data.type = "ORTHO"
    result["06-top"].data.ortho_scale = 15
    result["08-bark"].data.clip_start = 0.006
    return result


def human_scale(review):
    from oak_geometry import Axis

    material = base_material("Scale reference 1.70 m", (0.56, 0.246, 0.068))
    data = FirMesh()
    sweep(data, Axis.make("Reference", 0, [(-1.8, -0.9, 0, 0.032), (-1.8, -0.9, 1.7, 0.032)]), 12, 2)
    return data.object("Reference_1.70m", [material], review)


def blockout(profile, output, overrides):
    stem, limbs = scaffolds(profile, overrides)
    root_axes = roots(profile, "Rocky", overrides)
    branches, _, _ = canopy(profile, stem, limbs, overrides)
    tree = collection("BLOCKOUT")
    guide_collection = collection("SOURCE_GUIDES")
    guides(guide_collection, stem, limbs, root_axes, branches)
    review = collection("REVIEW")
    clay = base_material("Neutral clay", (0.30, 0.275, 0.245))
    data = FirMesh()
    for wood in [stem, *root_axes, *limbs]:
        sweep(data, wood, 32 if wood.order == 0 else 12, 2)
    for wood, family, along, _ in branches:
        sweep(data, wood, 5, 2, family=family, along=along)
    data.object("SilverFirScaffold", [clay], tree)
    ground(review, base_material("Neutral ground", (0.19, 0.18, 0.166)), "Rocky", 140)
    human_scale(review)
    scene = configure_scene(review)
    poses = cameras(review)
    scene.camera = poses["04-whole"]
    save(output / "SilverFirBlockout.blend")
    render_views(scene, [poses[name] for name in list(poses)[:6]], output / "blockout", 760, 900, 12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("blockout", "build", "export", "review", "bake"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--profile", type=Path, default=HERE / "silver_fir_hero.json")
    parser.add_argument("--guides", type=Path)
    parser.add_argument("--views", nargs="+")
    parser.add_argument("--neutral", action="store_true")
    parser.add_argument("--reuse-maps", action="store_true", help="Resume a build with its existing staging maps")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    args.output = args.output.resolve()
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if profile["units"] != "metres" or profile["stem"][-1][2] != profile["height"]:
        raise ValueError("The profile must be in metres and terminate at the specified height")
    if args.stage == "review":
        from fir_production import review
        review(args)
        return
    if args.stage == "bake":
        from bake_collar import COLLARS, generate
        COLLARS["silver_fir"] = ("Fir", "Fir_Core_L0", "Fir_HighDefinition_Core", 0.019, 0.049, 0.014)
        generate(Path(bpy.data.filepath), args.output / "collar", args.output / "SilverFirCollar_Bake.blend", 1024,
                 "silver_fir")
        return
    if args.stage == "export":
        from fir_production import export_saved_tree
        export_saved_tree(args.output)
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    overrides = read_guides(args.guides.resolve()) if args.guides else {}
    if args.stage == "blockout":
        blockout(profile, args.output, overrides)
    else:
        from fir_production import build
        build(profile, args.output, overrides, args.reuse_maps)


if __name__ == "__main__":
    main()
