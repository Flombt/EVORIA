"""Transfer the sculpted black alder collar to a uniquely unwrapped game receiver."""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bake_collar import collar_copy, scalars, uv_coverage
from oak_geometry import apply
from oak_materials import image_pixels, png
from oak_review import select_cycles_device
from produce_black_alder import save


def bake_collar(output, size):
    output.mkdir(parents=True, exist_ok=False)
    scene = bpy.data.scenes.new("Black Alder Collar Baking")
    bpy.context.window.scene = scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 18
    select_cycles_device(scene)
    low = collar_copy(bpy.data.objects["Alder_Surface_LOD0"], "Alder Runtime Collar", scene, -0.13, 2.18)
    high = collar_copy(bpy.data.objects["Alder_Sculpt_High"], "Alder Sculpted Collar", scene, -0.24, 2.38)
    low.modifiers.clear()
    apply(high, next(modifier for modifier in high.modifiers if modifier.type == "SUBSURF"))
    original = np.empty(len(high.data.vertices) * 3, dtype=np.float32)
    high.data.vertices.foreach_get("co", original)
    apply(high, next(modifier for modifier in high.modifiers if modifier.type == "DISPLACE"))
    relief_range = scalars(high, original.reshape(-1, 3))

    for obj, label in ((low, "Baking target"), (high, "Sculpt source")):
        obj.data.materials.clear()
        material = bpy.data.materials.new(label)
        material.use_nodes = True
        obj.data.materials.append(material)
    layout = low.data.uv_layers.new(name="BakeUV", do_init=False)
    low.data.uv_layers.active = layout
    layout.active_render = True
    bpy.ops.object.select_all(action="DESELECT")
    low.select_set(True)
    bpy.context.view_layer.objects.active = low
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.012, correct_aspect=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    high.select_set(True)

    settings = scene.render.bake
    settings.use_selected_to_active = True
    settings.cage_extrusion = 0.024
    settings.max_ray_distance = 0.070
    settings.margin = 12
    settings.normal_space = "TANGENT"
    coverage = uv_coverage(low.data, size)
    if coverage.mean() < 0.09:
        raise ValueError(f"Unexpectedly sparse collar UVs: {coverage.mean():.3f}")
    report = {"size_px": size, "engine": scene.cycles.device, "uv_coverage": float(coverage.mean()),
              "selected_to_active": True, "cage_m": settings.cage_extrusion, "ray_distance_m": settings.max_ray_distance,
              "margin_px": settings.margin, "displacement_range_m": relief_range,
              "sculpt_faces": len(high.data.polygons), "receiver_faces": len(low.data.polygons), "maps": {}}
    target_nodes = low.data.materials[0].node_tree.nodes
    target = target_nodes.new("ShaderNodeTexImage")
    source = high.data.materials[0].node_tree
    vertex = source.nodes.new("ShaderNodeVertexColor")
    electric = source.nodes.new("ShaderNodeEmission")
    source.links.new(vertex.outputs["Color"], electric.inputs["Color"])
    for label, kind, channel in (("Normal", "NORMAL", None), ("AO", "AO", None),
                                 ("Height", "EMIT", "ReliefHeight"), ("Curvature", "EMIT", "SignedCurvature")):
        if channel is not None:
            vertex.layer_name = channel
            source.links.new(electric.outputs[0], source.nodes["Material Output"].inputs["Surface"])
        raster = bpy.data.images.new(label, width=size, height=size, alpha=True, float_buffer=True, is_data=True)
        target.image = raster
        target_nodes.active = target
        print(f"Baking {label} · {report['sculpt_faces']:,} sculpt faces onto {report['receiver_faces']:,} receiver faces", flush=True)
        bpy.ops.object.bake(type=kind)
        channels = 3 if label == "Normal" else 1
        color = image_pixels(raster)[:, :, :channels]
        output_file = output / f"T_BlackAlder_Collar_{label}.png"
        png(output_file, color)
        texture = bpy.data.images.load(str(output_file))
        texture.colorspace_settings.name = "Non-Color"
        texture.pack()
        texture.use_fake_user = True
        measured = color[coverage]
        report["maps"][label] = {"file": output_file.name, "minimum": measured.min(axis=0).tolist(),
                                  "maximum": measured.max(axis=0).tolist(),
                                  "mean": measured.mean(axis=0).tolist()}
        bpy.data.images.remove(raster)
    (output / "BakeAudit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    target.image = bpy.data.images["T_BlackAlder_Collar_Normal.png"]
    source.links.new(source.nodes["Principled BSDF"].outputs[0], source.nodes["Material Output"].inputs["Surface"])
    low.data.materials[0].node_tree.links.new(target.outputs["Color"], target_nodes.new("ShaderNodeNormalMap").inputs["Color"])
    normal = next(node for node in target_nodes if node.type == "NORMAL_MAP")
    low.data.materials[0].node_tree.links.new(normal.outputs["Normal"], target_nodes["Principled BSDF"].inputs["Normal"])
    high.hide_viewport = high.hide_render = True
    for old in list(bpy.data.scenes):
        if old != scene:
            bpy.data.scenes.remove(old)
    for obj in list(bpy.data.objects):
        if obj not in (low, high):
            bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=False, do_recursive=True)
    save(output / "BlackAlderCollar_Bake.blend")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--size", type=int, default=1024)
    options = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    bake_collar(options.output.resolve(), options.size)


if __name__ == "__main__":
    main()
