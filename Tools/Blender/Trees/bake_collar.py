"""Bake the sculpt onto a uniquely unwrapped sample of the real runtime collar."""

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

from oak_geometry import apply
from oak_materials import image_pixels, png
from produce_oak import save


COLLARS = {
    "banyan": ("Banyan", "Banyan_FusedWood_LOD0", "Banyan_FusedWood_Sculpt", 0.042, 0.108, 0.030),
    "oak": ("Oak", "Oak_FusedWood_LOD0", "Oak_Wood_Sculpt", 0.065, 0.17, 0.10),
    "olive": ("Olive", "Olive_FusedWood_LOD0", "Olive_HighDefinitionWood", 0.038, 0.091, 0.035),
    "sycamore": ("Sycamore", "Maple_FusedWood_LOD0", "Maple_Bark_Sculpt_High", 0.045, 0.115, 0.040),
    "beech": ("Beech", "Beech_LOD0_FusedWood", "Beech_Bark_Sculpt_High", 0.038, 0.10, 0.01),
    "larch": ("Larch", "Larch_Wood_LOD0", "Larch HD fused bole and tapering branches", 0.024, 0.068, 0.024),
    "chestnut": ("Chestnut", "Chestnut_Trunk_LOD0", "Chestnut_Bark_Sculpt_High", 0.048, 0.119, 0.042),
    "baobab": ("Baobab", "Baobab_Wood_LOD0", "Baobab_Wood_Sculpt", 0.048, 0.12, 0.038),
    "mangrove": ("Mangrove", "MangroveWood_LOD0", "MangroveWood_Sculpt_High", 0.013, 0.034, 0.020),
}


def collar_copy(source, name, scene, min_height, max_height):
    item = source.copy()
    item.data = source.data.copy()
    item.name = name
    item.data.name = name
    scene.collection.objects.link(item)
    bm = bmesh.new()
    bm.from_mesh(item.data)
    outside = [v for v in bm.verts if not min_height <= v.co.z <= max_height]
    bmesh.ops.delete(bm, geom=outside, context="VERTS")
    bm.to_mesh(item.data)
    bm.free()
    item.data.update()
    item.hide_render = False
    item.hide_viewport = False
    for modifier in list(item.modifiers):
        if modifier.type == "ARMATURE":
            item.modifiers.remove(modifier)
    if item.parent is not None:
        rest_transform = source.matrix_world.copy()
        item.parent = None
        item.matrix_world = rest_transform
    return item


def scalars(high, original, height_span):
    mesh = high.data
    positions = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    normals = np.empty_like(positions)
    mesh.vertices.foreach_get("co", positions)
    mesh.vertices.foreach_get("normal", normals)
    positions, normals = positions.reshape(-1, 3), normals.reshape(-1, 3)
    displacement = np.sum((positions - original) * normals, axis=1)
    height = np.clip(0.5 + displacement / height_span, 0, 1)

    edge_array = np.empty(len(mesh.edges) * 2, dtype=np.int32)
    mesh.edges.foreach_get("vertices", edge_array)
    i, j = edge_array.reshape(-1, 2).T
    direction = positions[j] - positions[i]
    length = np.maximum(np.linalg.norm(direction, axis=1), 1.0e-6)
    bending = np.sum((normals[j] - normals[i]) * direction, axis=1) / length**2
    accumulated = np.zeros(len(mesh.vertices), dtype=np.float32)
    edges = np.zeros_like(accumulated)
    for indices in (i, j):
        np.add.at(accumulated, indices, bending)
        np.add.at(edges, indices, 1.0)
    curvature = np.clip(0.5 + accumulated / np.maximum(edges, 1.0) / 46.0, 0, 1)
    for label, scalar in [("ReliefHeight", height), ("SignedCurvature", curvature)]:
        attr = mesh.color_attributes.new(name=label, type="FLOAT_COLOR", domain="POINT")
        attr.data.foreach_set("color", np.stack((scalar, scalar, scalar, np.ones_like(scalar)), axis=1).astype(np.float32).ravel())
    return float(displacement.min()), float(displacement.max())


def uv_coverage(mesh, size):
    mesh.calc_loop_triangles()
    uvs = mesh.uv_layers["BakeUV"].data
    surface = np.zeros((size, size), dtype=bool)
    for triangle in mesh.loop_triangles:
        a, b, c = np.array([uvs[i].uv[:] for i in triangle.loops]) * size
        left, bottom = np.floor(np.minimum(np.minimum(a, b), c)).astype(int).clip(0, size - 1)
        right, top = np.ceil(np.maximum(np.maximum(a, b), c)).astype(int).clip(0, size - 1)
        x, y = np.meshgrid(np.arange(left, right + 1) + 0.5, np.arange(bottom, top + 1) + 0.5)
        ab, ac = b - a, c - a
        determinant = ab[0] * ac[1] - ab[1] * ac[0]
        if abs(determinant) < 1.0e-13:
            continue
        s = ((x - a[0]) * ac[1] - (y - a[1]) * ac[0]) / determinant
        t = (ab[0] * (y - a[1]) - ab[1] * (x - a[0])) / determinant
        surface[bottom:top + 1, left:right + 1] |= (s >= 0) & (t >= 0) & (s + t <= 1)
    return surface


def generate(source, output, study, size, tree):
    label, runtime_name, sculpt_name, extrusion, ray_distance, height_span = COLLARS[tree]
    runtime, sculpt = bpy.data.objects[runtime_name], bpy.data.objects[sculpt_name]
    output = output.resolve()
    if output.exists() or study.exists():
        raise FileExistsError("Choose new paths for the bake output and its editable study.")
    output.mkdir(parents=True)
    scene = bpy.data.scenes.new(f"{label} Collar Baking")
    bpy.context.window.scene = scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 18
    scene.cycles.device = "CPU"
    if tree == "larch":
        bpy.context.preferences.addons["cycles"].preferences.compute_device_type = "NONE"
        scene.cycles.use_denoising = False
    low = collar_copy(runtime, "Collar_Runtime_SourceUV", scene, -0.12, 2.78)
    high = collar_copy(sculpt, "Collar_High", scene, -0.27, 2.94)
    if tree == "olive":
        # Dense folds split the default projection into tiny islands. Keep the
        # collar envelope while simplifying the dedicated bake receiver.
        reduction = low.modifiers.new("Retopologize the olive bake receiver", "DECIMATE")
        reduction.ratio = 0.24
        reduction.use_collapse_triangulate = True
        apply(low, reduction)
    if tree == "larch":
        # The larch sculpt already contains the displacement. The height channel records
        # its signed deviation from the actual game surface, not from a subdivision cage.
        target = BVHTree.FromPolygons([v.co for v in runtime.data.vertices], [tuple(p.vertices) for p in runtime.data.polygons])
        original = np.asarray([target.find_nearest(v.co)[0] for v in high.data.vertices], dtype=np.float32)
    else:
        subdivision = next(mod for mod in high.modifiers if mod.type == "SUBSURF")
        apply(high, subdivision)
        original = np.empty((len(high.data.vertices), 3), dtype=np.float32)
        high.data.vertices.foreach_get("co", original.ravel())
        apply(high, next(mod for mod in high.modifiers if mod.type == "DISPLACE"))
    relief_range = scalars(high, original, height_span)

    for obj, material_name in [(low, "Bake Receiver"), (high, "Sculpt Source")]:
        obj.data.materials.clear()
        material = bpy.data.materials.new(material_name)
        material.use_nodes = True
        obj.data.materials.append(material)

    uv = low.data.uv_layers.new(name="BakeUV")
    low.data.uv_layers.active = uv
    uv.active_render = True
    low.select_set(True)
    bpy.context.view_layer.objects.active = low
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    angle, padding = {"larch": (72, 0.008), "olive": (80, 0.004)}.get(tree, (63, 0.013))
    bpy.ops.uv.smart_project(angle_limit=math.radians(angle), island_margin=padding, correct_aspect=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    high.select_set(True)
    bake = scene.render.bake
    bake.use_selected_to_active = True
    bake.normal_space = "TANGENT"
    bake.cage_extrusion = extrusion
    bake.max_ray_distance = ray_distance
    bake.margin = 4 if tree == "olive" else 12

    target_nodes = low.data.materials[0].node_tree.nodes
    texture_node = target_nodes.new("ShaderNodeTexImage")
    nodes = high.data.materials[0].node_tree.nodes
    links = high.data.materials[0].node_tree.links
    emitter = nodes.new("ShaderNodeEmission")
    attribute = nodes.new("ShaderNodeVertexColor")
    links.new(attribute.outputs["Color"], emitter.inputs["Color"])
    mask = uv_coverage(low.data, size)
    coverage = float(mask.mean())
    if coverage < 0.06:
        raise ValueError(f"Unexpected BakeUV coverage: {coverage:.3f}")
    surface_area = sum(triangle.area for triangle in low.data.loop_triangles)
    report = {"source": str(source), "size": size, "uv_coverage": coverage, "relief_range_m": relief_range,
              "height_span_m": height_span, "sample_area_m2": surface_area,
              "mean_texels_per_m": math.sqrt(mask.sum() / surface_area),
              "cage_extrusion_m": extrusion, "max_ray_distance_m": ray_distance, "margin_px": bake.margin,
              "high_faces": len(high.data.polygons), "receiver_faces": len(low.data.polygons), "maps": {}}
    file_prefix = f"T_{label}_CollarBake_"
    for map_label, bake_type, channel in [("Normal", "NORMAL", None), ("AO", "AO", None),
                                      ("Height", "EMIT", "ReliefHeight"), ("Curvature", "EMIT", "SignedCurvature")]:
        if channel is not None:
            attribute.layer_name = channel
            links.new(emitter.outputs[0], nodes.get("Material Output").inputs["Surface"])
        image = bpy.data.images.new("Collar_" + map_label, width=size, height=size, alpha=True, float_buffer=True, is_data=True)
        image.colorspace_settings.name = "Non-Color"
        texture_node.image = image
        target_nodes.active = texture_node
        print(f"Bake {map_label} from {len(high.data.polygons)} sculpted faces to {len(low.data.polygons)} triangles", flush=True)
        bpy.ops.object.bake(type=bake_type)
        pixels = image_pixels(image)
        destination = output / f"{file_prefix}{map_label}.png"
        data = pixels[:, :, :3 if map_label == "Normal" else 1]
        png(destination, data)
        image = bpy.data.images.load(str(destination))
        image.colorspace_settings.name = "Non-Color"
        image.pack()
        image.use_fake_user = True
        report["maps"][map_label] = {"file": destination.name, "min": float(data[mask].min()), "max": float(data[mask].max())}

    (output / "BakeAudit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    texture_node.image = bpy.data.images[file_prefix + "Normal.png"]
    links.new(nodes.get("Principled BSDF").outputs[0], nodes.get("Material Output").inputs["Surface"])
    high.hide_viewport = True
    high.hide_render = True
    for other in list(bpy.data.scenes):
        if other != scene:
            bpy.data.scenes.remove(other)
    for item in list(bpy.data.objects):
        if item not in (low, high):
            bpy.data.objects.remove(item, do_unlink=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=False, do_recursive=True)
    save(study)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--study", type=Path, required=True)
    parser.add_argument("--size", type=int, default=1024)
    parser.add_argument("--tree", choices=COLLARS, default="oak")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    generate(Path(bpy.data.filepath).name, args.output, args.study, args.size, args.tree)


if __name__ == "__main__":
    main()
