# -*- coding: utf-8 -*-
"""
Script Blender individuel pour creer section_ruisseau_cascade_bassin.blend (avec LOD0 / LOD1 / LOD2 automatiques pour Unity)
Asset 76 - categorie 06_Eau_Rivieres_et_Cascades
Compatible Blender 4.2 / 4.5 / 5.x (macOS, Windows, Linux)

Contrairement aux autres assets du pack, les couches restent separees pour Unity :
  section_ruisseau_cascade_bassin_solide_LOD0/1/2 : lit, berges, roches, galets et vegetation (recoit le MeshCollider)
  section_ruisseau_cascade_bassin_eau             : surfaces d'eau et lames de cascade (sans collider)
                            UV alignees sur le courant : U = metres en travers, V = metres vers l'aval
  section_ruisseau_cascade_bassin_ecume           : ecume, sillages et feuilles flottantes (sans collider)
  raccord_amont / raccord_aval (+ emetteurs pour les cascades) : empties de placement
Le .glb source est genere par 00_Outils_Unity_et_GitHub/EVORIA_construire_eau_rivieres_cascades.py
"""
import os
import bpy
import bmesh

ASSET_NAME = "section_ruisseau_cascade_bassin"
LOD_RATIOS = (("LOD1", 0.45), ("LOD2", 0.18))


def _set_bsdf(bsdf, names, val):
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = val
            return


def _bump(mat, bsdf, scale, detail, strength, distance=None, stretch=None):
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    tex = nodes.new('ShaderNodeTexCoord')
    mapping = nodes.new('ShaderNodeMapping')
    noise = nodes.new('ShaderNodeTexNoise')
    bump = nodes.new('ShaderNodeBump')
    links.new(tex.outputs['UV'] if stretch else tex.outputs['Object'], mapping.inputs['Vector'])
    if stretch:
        mapping.inputs['Scale'].default_value = stretch
    links.new(mapping.outputs['Vector'], noise.inputs['Vector'])
    noise.inputs['Scale'].default_value = scale
    noise.inputs['Detail'].default_value = detail
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    bump.inputs['Strength'].default_value = strength
    if distance is not None and 'Distance' in bump.inputs:
        bump.inputs['Distance'].default_value = distance
    links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])


def enrich_materials():
    for mat in bpy.data.materials:
        if not mat.node_tree:
            continue
        bsdf = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not bsdf:
            continue
        name = mat.name.lower()
        if name.startswith('eau'):
            # Reglages Water du depot EVORIA (tools/first-valley) : bump 0.23 / 0.018, coat 0.45, IOR 1.333.
            # Bruit etire le long de V (sens du courant).
            _bump(mat, bsdf, 32.0, 4.0, 0.23, 0.018, (1.0, 0.35, 1.0))
            _set_bsdf(bsdf, ['IOR'], 1.333)
            _set_bsdf(bsdf, ['Transmission Weight', 'Transmission'], 0.85)
            _set_bsdf(bsdf, ['Coat Weight', 'Clearcoat'], 0.45)
        elif name.startswith('ecume'):
            _bump(mat, bsdf, 60.0, 6.0, 0.25)
        elif any(k in name for k in ('roche', 'galet', 'gravier')):
            _bump(mat, bsdf, 14.0, 12.0, 0.42)
        elif any(k in name for k in ('mousse', 'terre', 'sol', 'sable')):
            _bump(mat, bsdf, 45.0, 10.0, 0.48)
        else:
            _bump(mat, bsdf, 22.0, 4.0, 0.12)


def _activate(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def _decimate_keep_borders(obj, ratio):
    """Decimation qui protege les bords ouverts : les modules restent raccordables en LOD1/LOD2."""
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    border = set()
    for e in bm.edges:
        if e.is_boundary:
            border.add(e.verts[0].index)
            border.add(e.verts[1].index)
    bm.free()
    vg = obj.vertex_groups.new(name="EVORIA_bords_proteges")
    inner = [i for i in range(len(me.vertices)) if i not in border]
    if inner:
        vg.add(inner, 1.0, 'REPLACE')
    if border:
        vg.add(sorted(border), 0.0, 'REPLACE')
    _activate(obj)
    if getattr(me, "has_custom_normals", False):
        try:
            bpy.ops.mesh.customdata_custom_splitnormals_clear()
        except Exception:
            pass
    mod = obj.modifiers.new(name="DecimateLOD", type='DECIMATE')
    mod.ratio = ratio
    mod.vertex_group = vg.name
    bpy.ops.object.modifier_apply(modifier=mod.name)
    left = obj.vertex_groups.get("EVORIA_bords_proteges")
    if left is not None:
        obj.vertex_groups.remove(left)


def build_blend(folder_dir=None, export_fbx_flag=True, generate_lods=True):
    if folder_dir is None:
        folder_dir = os.path.dirname(os.path.abspath(__file__))
    glb_path = os.path.join(folder_dir, f"{ASSET_NAME}.glb")
    blend_path = os.path.join(folder_dir, f"{ASSET_NAME}.blend")
    fbx_path = os.path.join(folder_dir, f"{ASSET_NAME}.fbx")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = 'METRIC'
    bpy.context.scene.unit_settings.scale_length = 1.0

    try:
        bpy.ops.import_scene.gltf(filepath=glb_path, merge_vertices=True)
    except TypeError:
        bpy.ops.import_scene.gltf(filepath=glb_path)

    for o in list(bpy.context.scene.objects):
        if o.parent is not None:
            mw = o.matrix_world.copy()
            o.parent = None
            o.matrix_world = mw
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in meshes:
        o.select_set(True)
    if meshes:
        bpy.context.view_layer.objects.active = meshes[0]
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    enrich_materials()

    solide = bpy.data.objects.get(ASSET_NAME + "_solide")
    if solide is not None and generate_lods and len(solide.data.polygons) >= 3000:
        solide.name = f"{ASSET_NAME}_solide_LOD0"
        for suffix, ratio in LOD_RATIOS:
            dup = solide.copy()
            dup.data = solide.data.copy()
            dup.name = f"{ASSET_NAME}_solide_{suffix}"
            bpy.context.collection.objects.link(dup)
            _decimate_keep_borders(dup, ratio)
    for o in bpy.context.scene.objects:
        if o.type == 'MESH':
            o.data.name = o.name + "_Mesh"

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
