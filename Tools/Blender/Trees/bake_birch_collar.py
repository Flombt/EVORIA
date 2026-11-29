"""Bake close birch bark from the saved high sculpture to an unwrapped game collar."""

import argparse
import json
import math
from pathlib import Path
import sys

import bmesh
import bpy
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bake_collar import scalars, uv_coverage
from oak_geometry import apply
from oak_materials import image_pixels, png
from produce_oak import save


def clip(obj, z_min, z_max):
    geometry = bmesh.new()
    geometry.from_mesh(obj.data)
    outside = [v for v in geometry.verts if not z_min <= v.co.z <= z_max]
    bmesh.ops.delete(geometry, geom=outside, context="VERTS")
    geometry.to_mesh(obj.data)
    geometry.free()
    obj.data.update()


def duplicate(obj, scene, name):
    new = obj.copy()
    new.data = obj.data.copy()
    new.name = new.data.name = name
    scene.collection.objects.link(new)
    new.parent = None
    new.hide_render = new.hide_viewport = False
    return new


def bake(source, output, study, size):
    if output.exists() or study.exists():
        raise FileExistsError("Choose a new folder and a new editable bake study.")
    output.mkdir(parents=True)
    scene = bpy.data.scenes.new("Birch collar | select-to-active")
    bpy.context.window.scene = scene
    scene.unit_settings.system = "METRIC"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 14
    scene.cycles.device = "CPU"

    low = duplicate(bpy.data.objects["Birch_FusedWood_LOD0"], scene, "Birch_GameCollar_Receiver")
    high = duplicate(bpy.data.objects["Birch_WoodSculpt"], scene, "Birch_Collet_Sculpt")
    for modifier in list(low.modifiers):
        low.modifiers.remove(modifier)
    before = np.empty(len(high.data.vertices) * 3, dtype=np.float32)
    high.data.vertices.foreach_get("co", before)
    bpy.context.view_layer.objects.active = high
    bpy.ops.object.shape_key_remove(all=True, apply_mix=True)
    relief = scalars(high, before.reshape(-1, 3))
    clip(low, -0.30, 2.47)
    clip(high, -0.35, 2.65)
    apply(high, high.modifiers[0])

    for obj, name in ((low, "Birch bake receiver"), (high, "Birch bark sculpture")):
        obj.data.materials.clear()
        mat = bpy.data.materials.new(name)
        mat.use_nodes = True
        obj.data.materials.append(mat)

    bpy.ops.object.select_all(action="DESELECT")
    target_uv = low.data.uv_layers.new(name="BakeUV")
    low.data.uv_layers.active = target_uv
    target_uv.active_render = True
    bpy.context.view_layer.objects.active = low
    low.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(68), island_margin=0.014, correct_aspect=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    high.select_set(True)

    setup = scene.render.bake
    setup.use_selected_to_active = True
    setup.margin = 12
    setup.cage_extrusion = 0.024
    setup.max_ray_distance = 0.065
    setup.normal_space = "TANGENT"
    setup.use_clear = True

    target_nodes = low.data.materials[0].node_tree.nodes
    target = target_nodes.new("ShaderNodeTexImage")
    source_nodes = high.data.materials[0].node_tree.nodes
    source_links = high.data.materials[0].node_tree.links
    emit = source_nodes.new("ShaderNodeEmission")
    values = source_nodes.new("ShaderNodeVertexColor")
    source_links.new(values.outputs["Color"], emit.inputs["Color"])
    sampled = uv_coverage(low.data, size)
    coverage = float(sampled.mean())
    if coverage < 0.06:
        raise RuntimeError(f"Collar UV coverage too small: {coverage:.2%}")

    audit = {"asset": "TREE_BIRCH_HERO_01", "source": source.name, "blender": bpy.app.version_string,
             "size": [size, size], "uv_coverage": coverage, "relief_range_m": relief,
             "source_faces": len(high.data.polygons), "receiver_faces": len(low.data.polygons),
             "cage_extrusion_m": setup.cage_extrusion, "max_ray_distance_m": setup.max_ray_distance,
             "padding_px": setup.margin, "normal_space": "tangent +Y", "maps": {}}
    packed = {}
    for label, bake_type, attr in (("Normal", "NORMAL", None), ("AO", "AO", None),
                                  ("Height", "EMIT", "ReliefHeight"), ("Curvature", "EMIT", "SignedCurvature")):
        if attr:
            values.layer_name = attr
            source_links.new(emit.outputs[0], source_nodes.get("Material Output").inputs["Surface"])
        image = bpy.data.images.new("Bake temporarily " + label, width=size, height=size, alpha=True,
                                    float_buffer=True, is_data=True)
        image.colorspace_settings.name = "Non-Color"
        target.image = image
        target_nodes.active = target
        print(f"Baking {label} from the saved birch sculpture", flush=True)
        bpy.ops.object.bake(type=bake_type)
        data = image_pixels(image)[..., :3 if label == "Normal" else 1]
        path = output / f"T_Birch_CollarBake_{label}.png"
        png(path, data)
        audit["maps"][label] = {"file": path.name, "min": float(data[sampled].min()), "max": float(data[sampled].max())}
        baked = bpy.data.images.load(str(path))
        baked.colorspace_settings.name = "Non-Color"
        baked.pack()
        baked.use_fake_user = True
        packed[label] = baked
        target.image = None
        bpy.data.images.remove(image)

    (output / "BakeAudit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    target.image = packed["Normal"]
    normal = target_nodes.new("ShaderNodeNormalMap")
    links = low.data.materials[0].node_tree.links
    links.new(target.outputs["Color"], normal.inputs["Color"])
    links.new(normal.outputs["Normal"], target_nodes.get("Principled BSDF").inputs["Normal"])
    source_links.new(source_nodes.get("Principled BSDF").outputs[0], source_nodes.get("Material Output").inputs["Surface"])
    high.hide_render = True
    high.hide_set(True)
    for other in list(bpy.data.scenes):
        if other != scene:
            bpy.data.scenes.remove(other)
    for obj in list(bpy.data.objects):
        if obj not in (high, low):
            bpy.data.objects.remove(obj, do_unlink=True)
    for unused in list(bpy.data.images):
        if unused not in packed.values():
            bpy.data.images.remove(unused, do_unlink=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=False, do_recursive=True)
    save(study)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--study", type=Path, required=True)
    parser.add_argument("--size", type=int, default=1024)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    bake(Path(bpy.data.filepath), args.output, args.study, args.size)


if __name__ == "__main__":
    main()
