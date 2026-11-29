"""Transfer the edited Kapok collar to a uniquely unwrapped LOD0 sample in Cycles."""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

from bake_collar import collar_copy, uv_coverage
from kapok_materials import png
from produce_kapok import save_source


def bake(output, study, size):
    source = Path(bpy.data.filepath).name
    if not source or output.exists() or study.exists():
        raise ValueError("Open the Kapok source and select fresh study and texture destinations.")
    output.mkdir(parents=True)
    render_scene = bpy.data.scenes.new("Kapok Collar Bake")
    bpy.context.window.scene = render_scene
    render_scene.unit_settings.system = "METRIC"
    render_scene.render.engine = "CYCLES"
    render_scene.cycles.device = "CPU"
    render_scene.cycles.samples = 16
    high = collar_copy(bpy.data.objects["Kapok_Wood_Sculpt_HD"], "Kapok_HD_Collar", render_scene, -.24, 4.85)
    low = collar_copy(bpy.data.objects["Kapok_LOD0_FusedWood"], "Kapok_Runtime_Collar", render_scene, -.08, 4.6)
    for obj, label in ((high, "Relief Source"), (low, "Bake Target")):
        obj.data.materials.clear()
        material = bpy.data.materials.new(label)
        material.use_nodes = True
        obj.data.materials.append(material)

    uv = low.data.uv_layers.new(name="BakeUV")
    low.data.uv_layers.active = uv
    uv.active_render = True
    bpy.context.view_layer.objects.active = low
    low.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.018, correct_aspect=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    coverage = uv_coverage(low.data, size)
    if coverage.mean() < .10:
        raise ValueError("The unique bake UV has unexpectedly low coverage")

    high.select_set(True)
    settings = render_scene.render.bake
    settings.use_selected_to_active = True
    settings.cage_extrusion = .049
    settings.max_ray_distance = .135
    settings.margin = 14
    settings.normal_space = "TANGENT"
    settings.normal_g = "POS_Y"
    nodes = low.data.materials[0].node_tree.nodes
    tex = nodes.new("ShaderNodeTexImage")
    nodes.active = tex
    maps = {}
    for label, bake_type, channels in (("Normal", "NORMAL", 3), ("AO", "AO", 1)):
        texture = bpy.data.images.new("Kapok Collar " + label, width=size, height=size, alpha=True, is_data=True, float_buffer=True)
        texture.colorspace_settings.name = "Non-Color"
        tex.image = texture
        print(f"Bake Kapok collar {label}, {len(high.data.polygons)} HD faces to {len(low.data.polygons)} target faces", flush=True)
        bpy.ops.object.bake(type=bake_type)
        pixels = np.empty(size * size * 4, dtype=np.float32)
        texture.pixels.foreach_get(pixels)
        data = pixels.reshape(size, size, 4)[:, :, :channels]
        filename = f"T_Kapok_CollarBake_{label}.png"
        png(output / filename, data)
        persisted = bpy.data.images.load(str((output / filename).resolve()))
        persisted.colorspace_settings.name = "Non-Color"
        persisted.use_fake_user = True
        maps[label] = {"file": filename, "min": float(data[coverage].min()), "max": float(data[coverage].max()),
                       "occupied_alpha": float((pixels.reshape(size, size, 4)[:, :, 3][coverage] > .5).mean())}
        bpy.data.images.remove(texture)

    bake_material = low.data.materials[0]
    tex.image = bpy.data.images["T_Kapok_CollarBake_Normal.png"]
    normal = nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "BakeUV"
    bake_material.node_tree.links.new(tex.outputs["Color"], normal.inputs["Color"])
    bake_material.node_tree.links.new(normal.outputs["Normal"], nodes.get("Principled BSDF").inputs["Normal"])
    high.hide_viewport = high.hide_render = True
    for scene in list(bpy.data.scenes):
        if scene != render_scene:
            bpy.data.scenes.remove(scene)
    for obj in list(bpy.data.objects):
        if obj not in (high, low):
            bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=False, do_recursive=True)
    evidence = {"input": source, "resolution": size, "uv_coverage": float(coverage.mean()), "tangent_space": "OpenGL",
                "cage_m": settings.cage_extrusion, "max_distance_m": settings.max_ray_distance, "margin_px": settings.margin,
                "receiver_faces": len(low.data.polygons), "sculpt_faces": len(high.data.polygons), "maps": maps}
    (output / "BakeAudit.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    save_source(study)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--study", type=Path, required=True)
    parser.add_argument("--size", type=int, default=1024)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    bake(args.output, args.study, args.size)
