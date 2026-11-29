"""Build the editable Evoria wild cherry source, FBXs and repeatable review renders."""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, save
from wild_cherry_growth import CherryMesh, grow, guide_objects, station_height, sweep


VIEWS = {
    '01-front': ((0, -38, 10), (0, 0, 10), 22.8),
    '02-profile': ((38, 0, 10), (0, 0, 10), 22.8),
    '03-rear': ((0, 38, 10), (0, 0, 10), 22.8),
    '04-crown': ((21, -26, 8.0), (0.23, 0.25, 10.0), 41),
    '05-under-canopy': ((2.45, -4.5, 1.70), (-0.48, 0.78, 11.7), 17),
    '06-collet': ((2.15, -2.55, 1.23), (0.19, -0.32, 0.31), 47),
    '07-bark': ((0.09, -0.70, 1.67), (-0.054, -0.306, 1.62), 43),
    '08-branches': ((2.5, -8.8, 6.0), (0.75, -0.78, 8.17), 42),
    '09-top': ((0.1, 0, 44), (0, 0, 0), 15.3),
    '10-bark-grain': ((0.003, -0.492, 1.43), (-0.064, -0.293, 1.43), 48),
}


def make_ground(owner, material, station='flat', extent=300):
    data = CherryMesh()
    count = 91
    for iy in range(count):
        for ix in range(count):
            a, b = 2 * ix / (count - 1) - 1, 2 * iy / (count - 1) - 1
            x, y = [0.5 * extent * (0.040 * q + 0.960 * q**3) for q in (a, b)]
            data.vertices.append((x, y, station_height(station, x, y)))
    for iy in range(count - 1):
        for ix in range(count - 1):
            p = iy * count + ix
            face = (p, p + 1, p + 1 + count, p + count)
            data.face(face, [(data.vertices[v][0], data.vertices[v][1]) for v in face])
    return data.object('Review ground ' + station, [material], owner)


def review_setup(studio):
    owner = collection('Review • lights, ground and cameras')
    scene = configure_scene(owner, studio=studio)
    scene.name = 'Evoria · Prunus avium'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    if not studio:
        sky = scene.world.node_tree.nodes.get('Background')
        sky.inputs['Strength'].default_value = 0.105
        sun = scene.objects['Raking daylight']
        sun.rotation_euler = Vector((-0.47, 0.67, -0.57)).to_track_quat('-Z', 'Y').to_euler()
        sun.data.energy = 3.1
        sun.data.color = (1.0, 0.90, 0.78)
    cameras = {name: camera_at(name, view, owner) for name, view in VIEWS.items()}
    top = cameras['09-top']
    top.data.type = 'ORTHO'
    top.data.ortho_scale = VIEWS['09-top'][2]
    scene.camera = cameras['04-crown']
    return scene, owner, cameras


def blockout(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene, owner, cameras = review_setup(True)
    structure = collection('Wild cherry blockout')
    guides = collection('Editable axes')
    trunk, roots, levels = grow(profile, max_order=3)
    axes = [trunk, *roots, *(shoot for layer in levels.values() for shoot in layer)]
    guide_objects([trunk, *roots, *levels[1], *levels[2]], guides)
    guides.hide_viewport = guides.hide_render = True
    wood = CherryMesh()
    for shoot in axes:
        sweep(wood, shoot, 26 if shoot.axis.order < 2 else 7, 2)
    clay = base_material('Neutral clay', (0.33, 0.25, 0.185))
    wood.object('Stem, collar and branching without foliage', [clay], structure)
    make_ground(owner, base_material('Neutral terrain', (0.145, 0.166, 0.142)))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.95, 0.10, 0.85))
    scale = bpy.context.object
    scale.name = '1.70 m reference'
    scale.scale = (0.25, 0.25, 1.70)
    scale.data.materials.append(base_material('Scale marker', (0.13, 0.23, 0.32)))
    if args.output:
        save(args.output)
    render_views(scene, [cameras[name] for name in args.views], args.renders, args.width, args.height, args.samples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', type=Path, default=HERE / 'wild_cherry_hero.json')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--assets', type=Path)
    parser.add_argument('--renders', type=Path)
    parser.add_argument('--blockout', action='store_true')
    parser.add_argument('--render-only', action='store_true')
    parser.add_argument('--export-only', action='store_true')
    parser.add_argument('--neutral', action='store_true')
    parser.add_argument('--views', nargs='+', default=['01-front', '02-profile', '03-rear', '04-crown', '05-under-canopy', '09-top'])
    parser.add_argument('--width', type=int, default=1152)
    parser.add_argument('--height', type=int, default=1152)
    parser.add_argument('--samples', type=int, default=24)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    profile = json.loads(args.profile.read_text(encoding='utf-8'))
    if profile['species'] != 'Prunus avium' or profile['units'] != 'meters':
        parser.error('This generator requires a Prunus avium profile in meters.')
    if args.blockout:
        if args.renders is None:
            parser.error('The blockout requires a new --renders directory.')
        blockout(profile, args)
        return
    from wild_cherry_production import export_assets, production, render_selected

    if args.render_only:
        if args.renders is None:
            parser.error('--render-only requires --renders.')
        render_selected(args)
    elif args.export_only:
        if args.assets is None:
            parser.error('--export-only requires a new --assets directory.')
        export_assets(profile, args.assets)
    else:
        if args.assets is None or args.output is None:
            parser.error('Production requires new --assets and --output paths.')
        production(profile, args)


if __name__ == '__main__':
    main()
