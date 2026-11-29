"""Transfer the Scots pine collar's sculpted relief to a uniquely unwrapped runtime sample."""

import argparse
import json
import math
from pathlib import Path
import sys

import bmesh
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bake_collar import collar_copy, scalars, uv_coverage
from oak_materials import image_pixels, png
from oak_review import select_cycles_device
from produce_oak import save


def triangulate(mesh):
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.triangulate(bm, faces=list(bm.faces))
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()


def capture_source(low, high):
    tree = BVHTree.FromPolygons([v.co for v in low.data.vertices], [p.vertices for p in low.data.polygons], all_triangles=True)
    close = np.asarray([tree.find_nearest(vertex.co)[0][:] for vertex in high.data.vertices], dtype=np.float32)
    return scalars(high, close)


def bake(output, size):
    original = Path(bpy.data.filepath).name
    if output.exists():
        raise FileExistsError(f"Choose a fresh bake folder: {output}")
    output.mkdir(parents=True)
    scene = bpy.data.scenes.new("Scots Pine Collar Bake")
    bpy.context.window.scene = scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 12
    select_cycles_device(scene)
    low = collar_copy(bpy.data.objects["Pine_Stem_LOD0"], "Collar Receiver", scene, -0.14, 2.52)
    high = collar_copy(bpy.data.objects["Pine_Collar_Sculpt"], "Collar Sculpt", scene, -0.37, 2.68)
    for obj in (low, high):
        obj.parent = None
        obj.modifiers.clear()
        obj.vertex_groups.clear()
        obj.data.materials.clear()
        mat = bpy.data.materials.new(obj.name + " Material")
        mat.use_nodes = True
        obj.data.materials.append(mat)
        triangulate(obj.data)
    relief_extent = capture_source(low, high)
    uv = low.data.uv_layers.new(name="BakeUV")
    low.data.uv_layers.active = uv
    uv.active_render = True
    bpy.context.view_layer.objects.active = low
    low.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(67), island_margin=0.014, correct_aspect=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    high.select_set(True)
    bake_settings = scene.render.bake
    bake_settings.use_selected_to_active = True
    bake_settings.cage_extrusion = 0.027
    bake_settings.max_ray_distance = 0.074
    bake_settings.margin = 12
    receiver = low.data.materials[0].node_tree.nodes
    texture = receiver.new("ShaderNodeTexImage")
    nodes = high.data.materials[0].node_tree.nodes
    links = high.data.materials[0].node_tree.links
    emitter = nodes.new("ShaderNodeEmission")
    attribute = nodes.new("ShaderNodeVertexColor")
    links.new(attribute.outputs["Color"], emitter.inputs["Color"])
    mask = uv_coverage(low.data, size)
    report = {"source": original, "units": "m", "resolution": size, "cage_extrusion_m": 0.027, "max_ray_distance_m": 0.074,
              "margin_px": 12, "uv_coverage": float(mask.mean()), "signed_relief_extent_m": relief_extent,
              "receiver_triangles": len(low.data.polygons), "source_triangles": len(high.data.polygons), "maps": {}}
    for name, bake_type, field in (("Normal", "NORMAL", None), ("AO", "AO", None),
                                   ("Height", "EMIT", "ReliefHeight"), ("Curvature", "EMIT", "SignedCurvature")):
        if field:
            attribute.layer_name = field
            links.new(emitter.outputs[0], nodes.get("Material Output").inputs["Surface"])
        image = bpy.data.images.new("Bake:" + name, width=size, height=size, alpha=True, float_buffer=True, is_data=True)
        image.colorspace_settings.name = "Non-Color"
        texture.image = image
        receiver.active = texture
        print(f"Scots Pine | bake {name}", flush=True)
        bpy.ops.object.bake(type=bake_type)
        data = image_pixels(image)[..., :3 if name == "Normal" else 1]
        path = output / f"T_PineCollarBake_{name}.png"
        png(path, data)
        final = bpy.data.images.load(str(path))
        final.colorspace_settings.name = "Non-Color"
        final.pack()
        final.use_fake_user = True
        report["maps"][name] = {"path": path.name, "min": float(data[mask].min()), "max": float(data[mask].max())}
        texture.image = final
        bpy.data.images.remove(image)
    (output / "BakeAudit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    texture.image = bpy.data.images["T_PineCollarBake_Normal.png"]
    links.new(nodes.get("Principled BSDF").outputs[0], nodes.get("Material Output").inputs["Surface"])
    high.hide_set(True)
    for other in list(bpy.data.scenes):
        if other != scene:
            bpy.data.scenes.remove(other)
    for obj in list(bpy.data.objects):
        if obj not in (low, high):
            bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=False, do_recursive=True)
    save(output / "ScotsPineCollar_Bake.blend")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--size", type=int, default=1024)
    arguments = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    bake(arguments.output.resolve(), arguments.size)
