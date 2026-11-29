"""Bake the fused cork oak collar onto a decimated, uniquely unwrapped receiver."""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))

from bake_collar import collar_copy, uv_coverage
from oak_geometry import apply
from oak_materials import image_pixels, png
from produce_oak import save


def bake_collar(output, study, size):
    if output.exists() or study.exists():
        raise FileExistsError("Choose new bake and blend destinations.")
    output.mkdir(parents=True)
    runtime = bpy.data.objects["CorkOak_Bark_LOD0"]
    sculpt = bpy.data.objects["Cork fused trunk and roots"]
    source = bpy.data.filepath
    scene = bpy.data.scenes.new("Cork oak · selected-to-active")
    bpy.context.window.scene = scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 16
    low = collar_copy(runtime, "Cork oak collar receiver", scene, -0.12, 2.78)
    high = collar_copy(sculpt, "Cork oak collar high", scene, -0.27, 2.94)
    reduce = low.modifiers.new("Retopologised collar receiver", "DECIMATE")
    reduce.ratio = 0.14
    reduce.use_collapse_triangulate = True
    apply(low, reduce)
    for obj in (low, high):
        obj.data.materials.clear()
        material = bpy.data.materials.new(obj.name)
        material.use_nodes = True
        obj.data.materials.append(material)
    uv = low.data.uv_layers.new(name="BakeUV")
    low.data.uv_layers.active = uv
    uv.active_render = True
    low.select_set(True)
    bpy.context.view_layer.objects.active = low
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(77), island_margin=0.002, correct_aspect=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    high.select_set(True)
    bake = scene.render.bake
    bake.use_selected_to_active = True
    bake.normal_space = "TANGENT"
    bake.cage_extrusion = 0.067
    bake.max_ray_distance = 0.13
    bake.margin = 12
    mask = uv_coverage(low.data, size)
    coverage = float(mask.mean())
    if coverage < 0.08:
        raise ValueError(f"Insufficient packing coverage: {coverage:.3f}")
    surface = sum(face.area for face in low.data.loop_triangles)
    nodes = low.data.materials[0].node_tree.nodes
    target = nodes.new("ShaderNodeTexImage")
    report = {
        "source": Path(source).name, "resolution": size, "coverage": coverage, "area_m2": surface,
        "nominal_texels_per_m": math.sqrt(mask.sum() / surface), "receiver_faces": len(low.data.polygons),
        "source_faces": len(high.data.polygons), "extrusion_m": bake.cage_extrusion,
        "max_ray_distance_m": bake.max_ray_distance, "padding_px": bake.margin, "maps": {},
    }
    for kind, bake_type, channels in (("Normal", "NORMAL", 3), ("AO", "AO", 1)):
        name = f"T_CorkOak_CollarBake_{kind}.png"
        image = bpy.data.images.new(name, width=size, height=size, alpha=True, float_buffer=True, is_data=True)
        target.image = image
        nodes.active = target
        print(f"Bake Cork oak {kind} at {size} pixels", flush=True)
        bpy.ops.object.bake(type=bake_type)
        data = image_pixels(image)[:, :, :channels]
        if float(data[mask].std()) < 0.00001:
            raise ValueError(f"Empty collar map: {kind}")
        png(output / name, data)
        report["maps"][kind] = {"file": name, "min": float(data[mask].min()), "max": float(data[mask].max())}
        saved = bpy.data.images.load(str((output / name).resolve()), check_existing=False)
        saved.colorspace_settings.name = "Non-Color"
        saved.pack()
        saved.use_fake_user = True
        if kind == "Normal":
            normal = saved
    target.image = normal
    low.select_set(False)
    high.hide_render, high.hide_viewport = True, True
    for old in list(bpy.data.scenes):
        if old != scene:
            bpy.data.scenes.remove(old)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=False, do_recursive=True)
    (output / "BakeAudit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    save(study)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, required=True)
    cli.add_argument("--study", type=Path, required=True)
    cli.add_argument("--size", type=int, default=1024)
    args = cli.parse_args(sys.argv[sys.argv.index("--") + 1:])
    bake_collar(args.output.resolve(), args.study.resolve(), args.size)
