"""Build and review TREE_LARCH_HERO_01 using Blender in background mode."""

import argparse
import json
from pathlib import Path
import sys

import bpy
from mathutils import Vector


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
from larch_foliage import templates
from larch_growth import LarchMesh, crown_axes, make_rig, sweep
from larch_materials import materials
from larch_production import (UNITY, anchors, export_model, habitats, levels, locator, mesh_audit, modules,
                              profile_guides, review_ground_modules, save_source)
from larch_review import collection, ground, marker, render, setup
from oak_geometry import create_guides
from oak_review import base_material


def load_profile(path):
    profile = json.loads(path.read_text(encoding="utf-8"))
    trunk = profile["trunk"]
    if trunk[-1][2] != profile["height_m"] or any(a[2] >= b[2] for a, b in zip(trunk, trunk[1:])):
        raise ValueError("Trunk controls must increase up to height_m")
    breast = next((r for _, _, z, r in trunk if z == 1.30), 0)
    if abs(breast * 2 - profile["dbh_m"]) > 0.0001:
        raise ValueError("The profile must include the nominal radius at 1.30 metres")
    return profile


def review_blockout(crown, output):
    model = collection("Silhouette study")
    axes = LarchMesh()
    sweep(axes, crown.trunk, 20, 0.17)
    for root in crown.roots:
        sweep(axes, root, 14, 0.16)
    for bough in crown.boughs:
        sweep(axes, bough, 9, 0.31)
    for stem, _ in crown.laterals:
        sweep(axes, stem, 5, 0.33)
    axes.object("Larch wood structure", [base_material("Neutral bark clay", (0.17, 0.154, 0.145))], model)
    guides = collection("SOURCE_GUIDES")
    create_guides([crown.trunk, *crown.roots, *crown.boughs], guides)
    guides.hide_render = True
    guides.hide_viewport = True
    studio = collection("REVIEW")
    ground(studio, "slope")
    marker(studio)
    scene = setup(studio, studio=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "Silhouette.blend"), compress=True)
    render(scene, ("01-front", "02-profile", "03-rear", "05-canopy", "12-top"), output, 16, 820, neutral=True)


def produce(crown, output, scene_views, resolution, samples, cpu, photograph):
    study = templates()
    mat, height = materials(output / "Textures", output / "SourceMaps", study, photograph)
    game = collection("GAME_LOD")
    rig = make_rig(crown, game)
    objects = levels(crown, study, game, mat, height, rig)
    exports = collection("EXPORT")
    points = anchors(crown, exports)
    optional = collection("MICROHABITAT")
    details = habitats(objects[0], optional, mat["Habitat"])
    profile_guides(crown)
    accessories = modules(crown, study, mat)
    laboratory = collection("REVIEW")
    scan = REPO / "Assets/_Project/Environment/Trees/Textures"
    ground(laboratory, "slope", scan)
    station = collection("Laboratory terrain samples", laboratory)
    sample = ground(station, "slope", pad_edge=True)
    sample.name = "LarchGround_Slope"
    flat = ground(station, "flat", pad_edge=True)
    flat.name = "LarchGround_Flat"
    rock = ground(station, "stones", pad_edge=True)
    rock.name = "LarchGround_Stones"
    station.hide_render = True
    station.hide_viewport = True
    review_ground_modules(accessories, laboratory)
    scene = setup(laboratory, studio=False, shoot=crown.close_shoot)
    metre = collection("Scale witness", station)
    corners = LarchMesh()
    box = [(x, y, z) for z in (0, 1) for y in (-0.085, 0.085) for x in (-0.124, 0.124)]
    for vertex in box:
        corners.point(Vector(vertex))
    for sides in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6)):
        corners.face(sides, ((0, 0), (0, 1), (1, 1), (1, 0)))
    reference = corners.object("Larch_UnitReference_1m", [mat["Bark"]], metre, False)
    mesh_audit([*objects, details, *accessories], output / "MeshAudit.json")
    export_model([rig, *objects, details, *points], output / f"{UNITY}.fbx")
    export_model(accessories, output / "LarchAccessories.fbx")
    export_model([sample, flat, rock, reference], output / "LarchLaboratoryTerrain.fbx")
    save_source(output / f"{UNITY}.blend")
    if scene_views:
        render(scene, scene_views, output / "Blender", samples, resolution, cpu=cpu)


def reexport(output):
    group = bpy.data.collections["GAME_LOD"]
    optional = bpy.data.collections["MICROHABITAT"]
    model = [*group.all_objects, *optional.objects, *bpy.data.collections["EXPORT"].objects]
    accessories = list(bpy.data.collections["ACCESSORIES"].objects)
    scene = bpy.context.scene
    mesh_audit([*model, *accessories], output / "MeshAudit.json")
    export_model(model, output / f"{UNITY}.fbx")
    export_model(accessories, output / "LarchAccessories.fbx")
    export_model([scene.objects[name] for name in
                  ("LarchGround_Slope", "LarchGround_Flat", "LarchGround_Stones", "Larch_UnitReference_1m")],
                 output / "LarchLaboratoryTerrain.fbx")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=HERE / "larch_hero.json")
    parser.add_argument("--bark-photo", type=Path,
                        default=REPO / "ArtSource/Textures/Trees/Larch/Larix_decidua_bark_MONGO.jpg")
    parser.add_argument("--output", type=Path, required=True)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--blockout", action="store_true")
    modes.add_argument("--render-only", action="store_true")
    modes.add_argument("--export-only", action="store_true")
    parser.add_argument("--views", nargs="*", default=[])
    parser.add_argument("--resolution", type=int, default=1200)
    parser.add_argument("--samples", type=int, default=42)
    parser.add_argument("--neutral", action="store_true")
    parser.add_argument("--cpu", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    args.output = args.output.resolve()
    args.output.mkdir(parents=True, exist_ok=False)
    if args.render_only:
        render(bpy.context.scene, args.views, args.output, args.samples, args.resolution, args.neutral, args.cpu)
        return
    if args.export_only:
        reexport(args.output)
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    profile = load_profile(args.profile)
    crown = crown_axes(profile)
    print(f"{profile['id']} v{profile['version']}, seed {profile['seed']}: "
          f"{len(crown.boughs)} primary branches, {len(crown.shoots)} shoots", flush=True)
    if args.blockout:
        review_blockout(crown, args.output)
    else:
        if not args.bark_photo.is_file():
            raise FileNotFoundError(args.bark_photo)
        produce(crown, args.output, args.views, args.resolution, args.samples, args.cpu, args.bark_photo.resolve())


if __name__ == "__main__":
    main()
