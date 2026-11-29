"""Transfer the wild cherry's high-definition collet to a uniquely unwrapped LOD0 sample."""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bake_collar import collar_copy, uv_coverage
from oak_geometry import apply
from produce_oak import save
from wild_cherry_materials import png


def bake_collet(output, study, size):
    if output.exists() or study.exists():
        raise FileExistsError('Choose fresh outputs for the cherry bake and its study.')
    scene = bpy.data.scenes.new('Wild Cherry Collet Bake')
    bpy.context.window.scene = scene
    output.mkdir(parents=True)
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 20
    scene.cycles.device = 'CPU'
    low = collar_copy(bpy.data.objects['Cherry_LOD0_Wood'], 'LOD0 receiver — local collet', scene, -0.09, 1.61)
    high = collar_copy(bpy.data.objects['Cherry continuous collet and forks'], 'High collet — displaced surface', scene, -0.20, 1.73)
    fine = high.modifiers.new('Refine grain sampling before relief', 'SUBSURF')
    fine.subdivision_type = 'SIMPLE'
    fine.levels = 2
    high.modifiers.move(len(high.modifiers) - 1, 0)
    apply(high, fine)
    apply(high, next(modifier for modifier in high.modifiers if modifier.type == 'DISPLACE'))

    for item, name in ((low, 'Collar Bake Receiver'), (high, 'High Collar Source')):
        item.data.materials.clear()
        material = bpy.data.materials.new(name)
        material.use_nodes = True
        item.data.materials.append(material)
    uv = low.data.uv_layers.new(name='BakeUV')
    low.data.uv_layers.active = uv
    uv.active_render = True
    bpy.ops.object.select_all(action='DESELECT')
    low.select_set(True)
    bpy.context.view_layer.objects.active = low
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(70), island_margin=0.017, correct_aspect=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    high.select_set(True)

    bake = scene.render.bake
    bake.use_selected_to_active = True
    bake.normal_space = 'TANGENT'
    bake.cage_extrusion = 0.024
    bake.max_ray_distance = 0.060
    bake.margin = 12
    bake.margin_type = 'ADJACENT_FACES'
    nodes = low.data.materials[0].node_tree.nodes
    output_node = nodes.new('ShaderNodeTexImage')
    mask = uv_coverage(low.data, size)
    area = sum(triangle.area for triangle in low.data.loop_triangles)
    if mask.mean() < 0.08:
        raise ValueError('Unexpected collet atlas coverage.')
    audit = {'species': 'Prunus avium', 'size': size, 'atlas_coverage': float(mask.mean()),
             'surface_m2': area, 'texels_per_m': math.sqrt(int(mask.sum()) / area), 'high_faces': len(high.data.polygons),
             'receiver_triangles': len(low.data.loop_triangles), 'cage_extrusion_m': bake.cage_extrusion,
             'ray_distance_m': bake.max_ray_distance, 'margin_px': bake.margin, 'maps': {}}
    for channel, bake_type in (('Normal', 'NORMAL'), ('AO', 'AO')):
        name = 'T_Cherry_ColletBake_' + channel
        image = bpy.data.images.new(name, width=size, height=size, alpha=True, float_buffer=True, is_data=True)
        output_node.image = image
        nodes.active = output_node
        print(f'Baking {channel}: {audit["high_faces"]} high faces onto {audit["receiver_triangles"]} runtime triangles', flush=True)
        bpy.ops.object.bake(type=bake_type)
        pixels = np.empty(size * size * 4, dtype=np.float32)
        image.pixels.foreach_get(pixels)
        rgb = pixels.reshape(size, size, 4)[..., :3]
        result = output / (name + '.png')
        png(result, rgb if channel == 'Normal' else rgb[..., 0], depth=8)
        samples = rgb[mask]
        audit['maps'][channel] = {'file': result.name, 'mean': [float(value) for value in samples.mean(axis=0)],
                                  'nonzero_covered_texels': float(np.any(samples > 0, axis=1).mean())}
        packaged = bpy.data.images.load(str(result))
        packaged.colorspace_settings.name = 'Non-Color'
        packaged.pack()
        packaged.use_fake_user = True
        if channel == 'Normal':
            normal = packaged
    (output / 'BakeAudit.json').write_text(json.dumps(audit, indent=2) + '\n', encoding='utf-8')
    output_node.image = normal
    high.hide_viewport = high.hide_render = True
    for existing in list(bpy.data.scenes):
        if existing != scene:
            bpy.data.scenes.remove(existing)
    for obj in list(bpy.data.objects):
        if obj not in (low, high):
            bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=False, do_recursive=True)
    save(study)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--study', type=Path, required=True)
    parser.add_argument('--size', type=int, default=1024)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    bake_collet(args.output.resolve(), args.study, args.size)
