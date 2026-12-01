# -*- coding: utf-8 -*-
"""
Script Blender individuel pour creer pot_terre_cuite_casse_succulentes.blend (avec LOD0 / LOD1 / LOD2 automatiques pour Unity)
Compatible Blender 3.6 / 4.x / 5.x (macOS, Windows, Linux)
"""
import os
import bpy

ASSET_NAME = "pot_terre_cuite_casse_succulentes"

def _set_bsdf(bsdf, names, val):
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = val
            return

def enrich_materials():
    for mat in bpy.data.materials:
        if not mat.use_nodes or not mat.node_tree:
            continue
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links
        bsdf = next((n for n in nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not bsdf:
            continue
        mname = mat.name.lower()
        tex_coord = nodes.new('ShaderNodeTexCoord')
        mapping = nodes.new('ShaderNodeMapping')
        noise = nodes.new('ShaderNodeTexNoise')
        bump = nodes.new('ShaderNodeBump')
        links.new(tex_coord.outputs['Object'], mapping.inputs['Vector'])
        links.new(mapping.outputs['Vector'], noise.inputs['Vector'])
        links.new(noise.outputs['Fac'], bump.inputs['Height'])
        links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])

        if any(k in mname for k in ('fourrure', 'plumes')):
            mapping.inputs['Scale'].default_value = (2.5, 6.0, 1.5)
            noise.inputs['Scale'].default_value = 80.0
            noise.inputs['Detail'].default_value = 11.0
            bump.inputs['Strength'].default_value = 0.22
            _set_bsdf(bsdf, ['Sheen Weight', 'Sheen'], 0.72)
        elif any(k in mname for k in ('ecorce', 'bois', 'pomme_pin', 'corde')):
            mapping.inputs['Scale'].default_value = (4.0, 4.0, 0.8)
            noise.inputs['Scale'].default_value = 18.0
            noise.inputs['Detail'].default_value = 10.0
            bump.inputs['Strength'].default_value = 0.36
        elif any(k in mname for k in ('roche', 'pierre', 'brique', 'mortier', 'galet', 'terre_cuite')):
            noise.inputs['Scale'].default_value = 14.0
            noise.inputs['Detail'].default_value = 12.0
            bump.inputs['Strength'].default_value = 0.42
        elif any(k in mname for k in ('mousse', 'lichen', 'terre')):
            noise.inputs['Scale'].default_value = 45.0
            noise.inputs['Detail'].default_value = 10.0
            bump.inputs['Strength'].default_value = 0.48
        elif 'eau' in mname:
            noise.inputs['Scale'].default_value = 12.0
            bump.inputs['Strength'].default_value = 0.04
            _set_bsdf(bsdf, ['Transmission Weight', 'Transmission'], 0.92)
            _set_bsdf(bsdf, ['Roughness'], 0.04)
            _set_bsdf(bsdf, ['IOR'], 1.333)
        else:
            noise.inputs['Scale'].default_value = 22.0
            bump.inputs['Strength'].default_value = 0.12

def build_blend(folder_dir=None, export_fbx_flag=True, generate_lods=True):
    if folder_dir is None:
        folder_dir = os.path.dirname(os.path.abspath(__file__))
    glb_path = os.path.join(folder_dir, f"{ASSET_NAME}.glb")
    blend_path = os.path.join(folder_dir, f"{ASSET_NAME}.blend")
    fbx_path = os.path.join(folder_dir, f"{ASSET_NAME}.fbx")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = 'METRIC'
    bpy.context.scene.unit_settings.scale_length = 1.0

    bpy.ops.import_scene.gltf(filepath=glb_path)

    mesh_objs = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in mesh_objs:
        o.select_set(True)
    if mesh_objs:
        bpy.context.view_layer.objects.active = mesh_objs[0]
        if len(mesh_objs) > 1:
            bpy.ops.object.join()
        lod0 = bpy.context.view_layer.objects.active
        if lod0.parent is not None:
            bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

        for o in list(bpy.data.objects):
            if o != lod0:
                bpy.data.objects.remove(o, do_unlink=True)

        enrich_materials()

        poly_count = len(lod0.data.polygons)
        if generate_lods and poly_count >= 3000:
            lod0.name = f"{ASSET_NAME}_LOD0"
            lod0.data.name = f"{ASSET_NAME}_LOD0_Mesh"
            for suffix, ratio in [("LOD1", 0.45), ("LOD2", 0.18)]:
                dup = lod0.copy()
                dup.data = lod0.data.copy()
                dup.name = f"{ASSET_NAME}_{suffix}"
                dup.data.name = f"{ASSET_NAME}_{suffix}_Mesh"
                bpy.context.collection.objects.link(dup)
                bpy.ops.object.select_all(action='DESELECT')
                dup.select_set(True)
                bpy.context.view_layer.objects.active = dup
                mod = dup.modifiers.new(name="DecimateLOD", type='DECIMATE')
                mod.ratio = ratio
                bpy.ops.object.modifier_apply(modifier=mod.name)
        else:
            lod0.name = ASSET_NAME
            lod0.data.name = f"{ASSET_NAME}_Mesh"

    if export_fbx_flag:
        bpy.ops.export_scene.fbx(
            filepath=fbx_path,
            use_selection=False,
            apply_scale_options='FBX_SCALE_ALL',
            axis_forward='-Z',
            axis_up='Y',
            bake_space_transform=True,
            path_mode='AUTO'
        )

    bpy.ops.wm.save_as_mainfile(filepath=blend_path, compress=True)
    print(f"[EVORIA OK] {blend_path}")

if __name__ == "__main__":
    build_blend()
