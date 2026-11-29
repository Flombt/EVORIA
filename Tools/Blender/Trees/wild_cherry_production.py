"""Assemble the editable cherry, seasonal pieces, runtime models and review scenes."""

import json
import math
from pathlib import Path
import random

import bpy
from mathutils import Vector

from oak_geometry import Axis, apply, copy_mesh
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, locator, save
from produce_wild_cherry import make_ground, review_setup
from wild_cherry_botany import FIXED, drupe, fallen_assets, flower_specimen, habitats, season_meshes
from wild_cherry_canopy import editable_instances, ellipsoid, lamina, leaves_on_shoots, petiole, runtime_foliage, specimen_leaf
from wild_cherry_growth import CherryMesh, Shoot, bind, build_armature, grow, guide_objects, root_union, roots_for, solid_weights, sweep
from wild_cherry_materials import build_maps, load_materials


def relief(obj, height, strength):
    modifier = obj.modifiers.new('Bark scale relief in meters', 'DISPLACE')
    modifier.texture = height
    modifier.texture_coords = 'UV'
    modifier.uv_layer = 'SurfaceUV'
    modifier.mid_level = 0.5
    modifier.strength = strength


def roots_study(profile, trunk, main, materials):
    name = 'Root station studies'
    scene = bpy.data.scenes.new(name)
    holder = bpy.data.collections.new(name)
    setup = bpy.data.collections.new('Review roots and terrain')
    scene.collection.children.link(holder)
    scene.collection.children.link(setup)
    active = bpy.context.window.scene
    bpy.context.window.scene = scene
    try:
        configure_scene(setup)
        trunk = Shoot(Axis.make('Collar', 0, trunk.axis.guides[:5]))
        for index, station in enumerate(('flat', 'slope', 'loam')):
            origin = Vector((index * 9, 0, 0))
            owner = collection('Root substrate ' + station, holder)
            variant, _, _ = root_union(trunk, roots_for(profile, station), [], materials['Bark'], owner, 0.016)
            variant.name = 'Collet · ' + station
            variant.location += origin
            terrain = make_ground(owner, materials['Loam' if station == 'loam' else 'Soil'], station, 7.0)
            terrain.location += origin
            eye = origin + Vector((2.2, -2.45, 1.32))
            target = origin + Vector((0.24, -0.20, 0.26))
            camera_at('roots-' + station, (eye, target, 43), setup)
        scene.camera = scene.objects['roots-flat']
        marker = locator('Shared placement origin', (0, 0, 0), holder)
        marker['reference'] = main.name
    finally:
        bpy.context.window.scene = active


def botanical_study(materials):
    scene = bpy.data.scenes.new('Cherry botanical specimens')
    stage = bpy.data.collections.new('Flowers, fruit and two faces of the leaf')
    scene.collection.children.link(stage)
    active = bpy.context.window.scene
    bpy.context.window.scene = scene
    try:
        configure_scene(stage, studio=True)
        scene.view_settings.look = 'AgX - Medium High Contrast'
        panel = base_material('Specimen charcoal', (0.035, 0.045, 0.043))
        for index, reverse in enumerate((False, True)):
            name = 'Verso' if reverse else 'Recto'
            start = Vector((-0.073 + index * 0.139, -0.057, 0.026))
            blade, stalk = CherryMesh(), CherryMesh()
            sample = specimen_leaf(start, index, 0.125 - index * 0.011,
                                   (-0.14 if reverse else 0.16, 1.0, 0.07), (0, 0, -1 if reverse else 1))
            lamina(blade, sample, 'macro')
            petiole(stalk, sample, True)
            blade.object('Blade ' + name, [materials['Leaf']], stage)
            stalk.object('Petiole and paired glands ' + name, [materials['Leaf'], materials['Stem'], materials['Gland']], stage)
        flower_specimen(stage, materials, (13.0, -0.015, 0.023))
        for index, (name, size) in enumerate((('green', 0.0044), ('ripe', 0.0059), ('ripe', 0.0054))):
            fruit = CherryMesh()
            base = Vector((25.98 + index * 0.018, 0.026 + 0.006 * math.sin(index), 0.025))
            direction = Vector((0.24 * (index - 1), -1, -0.28)).normalized()
            drupe(fruit, base, direction, size, FIXED, 0, name, True)
            fruit.object(f'Cherry fruit {name} {index + 1}', [materials['FruitRipe' if name == 'ripe' else 'FruitGreen'], materials['Stem']], stage)
        for x in (0, 13, 26):
            bpy.ops.mesh.primitive_plane_add(size=1.3, location=(x, 0, 0))
            plane = bpy.context.object
            plane.name = f'Specimen surface {x}'
            plane.data.materials.append(panel)
        specs = {'specimen-leaves': ((0.005, 0.006, 0.48), (-0.004, -0.016, 0.015), 54),
                 'specimen-flower': ((13.018, -0.011, 0.206), (13.006, 0.030, 0.042), 48),
                 'specimen-fruit': ((26.01, -0.052, 0.140), (26.0, 0.006, 0.014), 57)}
        for name, position in specs.items():
            camera_at(name, position, stage)
        scene.camera = scene.objects['specimen-leaves']
    finally:
        bpy.context.window.scene = active


def wood_levels(solid, support, endings, trunk, levels, groups, materials, height, rig):
    for level, ratio in enumerate((0.27, 0.12, 0.056)):
        group = groups[level]
        wood = copy_mesh(solid, f'Cherry_LOD{level}_Wood', group, ratio)
        if level == 0:
            relief(wood, height, 0.0038)
            apply(wood, wood.modifiers[-1])
        bind(wood, solid_weights(wood, support), rig)
        branches = CherryMesh()
        for shoot in [trunk, *(entry for entries in levels.values() for entry in entries)]:
            order = shoot.axis.order
            if order > (5, 4, 4)[level]:
                continue
            if level == 2 and order == 4 and (shoot.axis.phase + 0.37) % 1.0 > 0.31:
                continue
            if level == 1 and order == 4 and shoot.axis.radii[0] < 0.0028:
                continue
            first = max(0, endings.get(shoot.axis.name, 0) - (4 if order == 0 else 3))
            sides = max(4, (26, 16, 10, 6, 5, 4)[order] - level * 2)
            use_twig = order > 2
            sweep(branches, shoot, sides, min(4, 1 + level + (order > 2)), first=first, material=int(use_twig))
        obj = branches.object(f'Cherry_LOD{level}_Branches', [materials['Bark'], materials['Twig']], group)
        bind(obj, branches.weights, rig)


def collision_and_attachments(profile, trunk, roots, owner, materials):
    data = CherryMesh()
    stem = Shoot(Axis.make('Collision stem', 0, trunk.axis.guides[:6]))
    sweep(data, stem, 14, 6)
    for root in roots:
        sweep(data, root, 9, 3)
    data.object('COL_Cherry_TrunkAndRoots', [materials['Bark']], owner, smooth=False)
    for name, location in profile['attachments'].items():
        socket = locator('Attach_' + name, location, owner, size=0.105)
        socket['affordance'] = name
    locator('Cherry_Axis_Front', (0, -1, 0), owner, size=0.1)
    locator('Cherry_Axis_Right', (1, 0, 0), owner, size=0.1)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(1.8, 0.5, 0.5))
    cube = bpy.context.object
    cube.name = 'Cherry_Unit_1m'
    for linked in list(cube.users_collection):
        linked.objects.unlink(cube)
    owner.objects.link(cube)


def forest_floor(owner, materials, seed):
    rng = random.Random(seed + 9)
    data = CherryMesh()
    for k in range(154):
        distance = 0.49 + 3.4 * rng.random() ** 1.47
        angle = rng.uniform(0, math.tau)
        point = Vector((math.cos(angle) * distance, math.sin(angle) * distance, rng.uniform(0.001, 0.004)))
        size = rng.uniform(0.005, 0.037)
        if k % 4 == 1:
            ellipsoid(data, point, (size, size * 0.71, size * 0.39), FIXED, 0, 0, segments=7, rings=4, lobes=0.15)
        else:
            leaf = specimen_leaf(point, k % 5, rng.uniform(0.047, 0.097), (math.sin(k), math.cos(k), 0.085))
            leaf.bend *= 0.46
            lamina(data, leaf, 'medium', material=1)
    data.object('Review soil crumbs and old leaf litter', [materials['Loam'], materials['Autumn']], owner)


def production(profile, args):
    if args.output.exists() or args.assets.exists():
        raise FileExistsError('The editable source and staging outputs must begin at new paths.')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene, review, _ = review_setup(False)
    root = collection(profile['id'])
    game = collection('Game LODs', root)
    groups = [collection(f'LOD{index}', game) for index in range(3)]
    season = collection('Seasonal structures', root)
    accessories = collection('Habitats and optional gum', root)
    collision = collection('Collision and placement data', root)
    guides = collection('Editable anatomical axes')
    high = collection('High definition wood')
    source = collection('Geometry Nodes canopy · source')
    prototype = bpy.data.collections.new('Cherry leaf prototypes')
    modules = collection('Standalone ground accessories')
    stage = args.assets.resolve()
    textures, source_textures = stage / 'Textures', stage / 'SourceTextures'
    build_maps(textures, source_textures)
    materials, height = load_materials(textures, source_textures)
    print('Growing cherry guides and fusing the continuous wood', flush=True)
    trunk, roots, levels = grow(profile)
    guide_objects([trunk, *roots, *levels[1], *levels[2], *levels[3]], guides)
    solid, support, endings = root_union(trunk, roots, levels[1], materials['Bark'], high)
    rig = build_armature(trunk, levels[1], levels[2], game)
    wood_levels(solid, support, endings, trunk, levels, groups, materials, height, rig)
    relief(solid, height, 0.005)
    habitat_objects = habitats(profile, solid, accessories, materials)
    print('Modeling branch-attached cherry foliage and reusable seasonal pieces', flush=True)
    leaves = list(leaves_on_shoots(profile, levels))
    editable_instances(leaves, source, prototype, materials['Leaf'])
    for index in range(3):
        for obj, weights in runtime_foliage(leaves, index, groups[index], materials):
            bind(obj, weights, rig)
    for obj, weights in season_meshes(profile, levels, season, materials):
        bind(obj, weights, rig)
    collision_and_attachments(profile, trunk, roots, collision, materials)
    fallen_assets(modules, materials)
    make_ground(review, materials['Soil'])
    forest_floor(review, materials, profile['seed'])
    botanical_study(materials)
    roots_study(profile, trunk, solid, materials)
    scene['species'] = profile['species']
    scene['seed'] = profile['seed']
    scene['blade_instances'] = len(leaves)
    scene['source_guides'] = 'Editable anatomical axes. Canopy point cloud has independent rotation, size and leaf variant attributes.'
    scene['export'] = 'Game collection only. Re-export into a fresh folder with --export-only.'
    for hidden in [*groups[1:], season, collision, guides, high, source, modules]:
        hidden.hide_viewport = hidden.hide_render = True
    habitat_objects[-1].hide_viewport = habitat_objects[-1].hide_render = True
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.ops.file.pack_all()
    save(args.output)
    export_assets(profile, stage)
    if args.renders:
        render_selected(args)


def export_group(group, path, armature):
    if path.exists():
        raise FileExistsError(f'Choose a new FBX destination: {path}')
    collection_state = [(item, item.hide_viewport) for item in [group, *group.children_recursive]]
    object_state = [(obj, obj.hide_viewport) for obj in group.all_objects]
    audit = {}
    try:
        for item, _ in [*collection_state, *object_state]:
            item.hide_viewport = False
        bpy.context.view_layer.update()
        bpy.ops.object.select_all(action='DESELECT')
        for obj in group.all_objects:
            obj.select_set(True)
            if obj.type != 'MESH':
                continue
            mesh = obj.data
            mesh.calc_loop_triangles()
            if not mesh.loop_triangles or (not mesh.uv_layers and obj.name != 'Cherry_Unit_1m'):
                raise ValueError(f'Missing triangles or surface UVs for {obj.name}')
            audit[obj.name] = {'triangles': len(mesh.loop_triangles), 'vertices': len(mesh.vertices),
                               'degenerate_triangles': sum(t.area <= 1e-13 for t in mesh.loop_triangles),
                               'wind_groups': len(obj.vertex_groups), 'uv': list(mesh.uv_layers.keys())}
        bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True,
                                 object_types={'MESH', 'ARMATURE', 'EMPTY'} if armature else {'MESH'},
                                 axis_forward='-Z', axis_up='Y', global_scale=1.0, mesh_smooth_type='OFF',
                                 use_mesh_modifiers=True, use_tspace=False, bake_anim=False, add_leaf_bones=False,
                                 use_armature_deform_only=True, use_custom_props=True, use_triangles=True,
                                 path_mode='STRIP', colors_type='LINEAR')
    finally:
        bpy.ops.object.select_all(action='DESELECT')
        for item, previous in [*collection_state, *object_state]:
            item.hide_viewport = previous
    return audit


def export_assets(profile, destination):
    directory = Path(destination).resolve()
    directory.mkdir(parents=True, exist_ok=True)
    root = bpy.data.collections[profile['id']]
    main = export_group(root, directory / f"{profile['id']}.fbx", armature=True)
    parts = export_group(bpy.data.collections['Standalone ground accessories'], directory / 'PRUNUS_AVIUM_GROUND_PARTS.fbx', armature=False)
    summary = dict(asset=profile['id'], units='meters', seed=profile['seed'], blender=bpy.app.version_string,
                   individual_leaves=bpy.context.scene['blade_instances'], meshes={**main, **parts})
    (directory / 'MeshAudit.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')


def render_selected(args):
    main = bpy.data.scenes['Evoria · Prunus avium']
    original = bpy.context.window.scene
    seasonal = bpy.data.collections['Seasonal structures']
    foliage = [obj for obj in main.objects if obj.name in ('Cherry_LOD0_Foliage', 'Cherry_LOD0_Petiole')]
    if args.neutral:
        neutral_lighting(main)
    try:
        for name in args.views:
            scene = bpy.data.scenes['Cherry botanical specimens'] if name.startswith('specimen-') else (
                bpy.data.scenes['Root station studies'] if name.startswith('roots-') else main)
            bpy.context.window.scene = scene
            camera_name = '04-crown' if name in ('spring', 'winter', 'autumn') else name
            camera = scene.objects[camera_name]
            for obj in foliage:
                obj.hide_render = name in ('spring', 'winter')
            seasonal.hide_render = name not in ('spring', 'winter')
            for obj in seasonal.objects:
                obj.hide_render = obj.name != ('Cherry_Season_Blossom' if name == 'spring' else 'Cherry_Season_Bud')
            blade = main.objects['Cherry_LOD0_Foliage']
            blade.data.materials[0] = bpy.data.materials['Cherry_Autumn' if name == 'autumn' else 'Cherry_Leaf']
            base = camera.name
            camera.name = name
            try:
                render_views(scene, [camera], args.renders, args.width, args.height, args.samples)
            finally:
                camera.name = base
    finally:
        for obj in foliage:
            obj.hide_render = False
        seasonal.hide_render = True
        for obj in seasonal.objects:
            obj.hide_render = False
        main.objects['Cherry_LOD0_Foliage'].data.materials[0] = bpy.data.materials['Cherry_Leaf']
        bpy.context.window.scene = original
