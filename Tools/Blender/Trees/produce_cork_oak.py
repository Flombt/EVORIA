"""Block out, produce, review or re-export the Evoria cork oak in Blender."""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cork_oak_geometry import grow, scaffold, sweep
from oak_geometry import Axis, MeshData
from oak_review import base_material, camera_at, configure_scene, neutral_lighting, render_views
from produce_oak import collection, save


VIEWS = {
    "01-front": ((0, -31, 10.2), (0, 0, 7.25), 22.9),
    "02-profile": ((33, 0, 10.2), (0, 0, 7.25), 22.9),
    "03-rear": ((0, 31, 10.2), (0, 0, 7.25), 22.9),
    "04-crown": ((0, 0.015, 32), (0, 0, 7), 20.5),
    "05-portrait": ((14, -26.5, 6.2), (0, 0.2, 7.15), 51),
    "06-understory": ((3.4, -5.2, 1.70), (-0.58, 0.5, 6.0), 19),
    "07-collet": ((-2.8, -3.2, 1.2), (-0.45, -0.85, 0.35), 31),
    "08-cork-50cm": ((0.15, -0.98, 1.56), (-0.16, -0.35, 1.54), 52),
    "09-cork-20cm": ((0.06, -0.55, 1.62), (-0.05, -0.35, 1.64), 65),
    "10-branching-10m": ((5.6, -8.4, 2.5), (-0.85, 0.2, 5.1), 37),
    "11-collet-2m": ((0.9, -2.25, 0.68), (-0.43, -0.74, 0.29), 28),
    "12-foliage-recto": ((0.88, -1.17, 2.77), (0.56, -0.67, 2.46), 68),
    "13-foliage-verso": ((0.91, -1.12, 2.13), (0.51, -0.67, 2.45), 74),
    "14-cupules": ((0.83, -0.94, 2.38), (0.45, -0.51, 2.48), 100),
}


def stage(studio):
    review = collection("REVIEW")
    scene = configure_scene(review, studio)
    scene.name = "Cork oak · tree review"
    for name, spec in VIEWS.items():
        cam = camera_at(name, spec, review)
        if name == "04-crown":
            cam.data.type = "ORTHO"
            cam.data.ortho_scale = spec[2]
    scene.camera = scene.objects["05-portrait"]
    return scene, review


def ground(owner, material, station):
    data = MeshData()
    coords = sorted(set([i * 0.16 for i in range(-29, 30)] + [i * 1.45 for i in range(-43, 44) if abs(i) > 3] +
                        [i * 4.0 for i in range(-65, 66) if abs(i) > 15]))
    width = len(coords)
    for y in coords:
        for x in coords:
            data.vertices.append((x, y, terrain_height(x, y, station)))
    for j in range(width - 1):
        for i in range(width - 1):
            a = j * width + i
            face = (a, a + 1, a + width + 1, a + width)
            data.face(face,
                      [(data.vertices[k][0] * 0.42, data.vertices[k][1] * 0.42)
                       for k in face])
    return data.object("Review ground", [material], owner)


def terrain_height(x, y, station):
    if station == "plane":
        return 0.0
    ripple = 0.049 * math.sin(1.25 * x + 0.35 * y) * math.cos(1.1 * y - 0.21 * x)
    if station == "slope":
        return 0.29 * math.tanh(0.25 * x + 0.26 * y) + ripple
    backdrop = 10.0 * math.exp(-((x + 26) / 82) ** 2 - ((y - 86) / 32) ** 2)
    return ripple - 0.068 * math.exp(-((x + 0.36) / 0.99) ** 2 - ((y + 1.3) / 0.93) ** 2) + backdrop


def blockout(profile, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene, review = stage(True)
    neutral_lighting(scene)
    clay = base_material("Wood · neutral clay", (0.32, 0.28, 0.235))
    crown = base_material("Crown volume · neutral clay", (0.48, 0.43, 0.36))
    soil = base_material("Ground", (0.14, 0.13, 0.12))
    ground(review, soil, "plane")
    main, roots = scaffold(profile)
    levels, _ = grow(profile, main)
    shapes = collection("BLOCKOUT")
    lines = MeshData()
    for axis in [*main, *roots, *levels[2]]:
        sweep(lines, axis, 22 if axis.order < 2 else 8)
    lines.object("Primary and secondary axes", [clay], shapes)

    # Groups of tertiary branches define the mass before individual leaves are built.
    clouds = MeshData()
    for i, axis in enumerate(levels[3]):
        pos, direction, _ = axis.at(0.76)
        reach = axis.lengths[-1] * 0.55 + 0.25
        rz = reach * (0.55 + 0.19 * abs(direction.z))
        index = len(clouds.vertices)
        clouds.vertices.append(pos + Vector((0, 0, -rz)))
        for lat in range(1, 5):
            p = -math.pi / 2 + lat * math.pi / 5
            for j in range(9):
                theta = math.tau * j / 9 + i * 0.31
                r = reach * math.cos(p) * (0.94 + 0.08 * math.sin(3 * theta + i))
                clouds.vertices.append(pos + Vector((r * math.cos(theta), 0.83 * r * math.sin(theta), rz * math.sin(p))))
        clouds.vertices.append(pos + Vector((0, 0, rz)))
        uv = ((0, 0), (1, 0), (1, 1), (0, 1))
        for j in range(9):
            nxt = (j + 1) % 9
            clouds.face((index, index + nxt + 1, index + j + 1), uv[:3])
            for k in range(3):
                row = index + 1 + k * 9
                clouds.face((row + j, row + nxt, row + 9 + nxt, row + 9 + j), uv)
            clouds.face((index + 37, index + 28 + j, index + 28 + nxt), uv[:3])
    clouds.object("Projected crown envelopes", [crown], shapes)
    ruler = MeshData()
    sweep(ruler, Axis.make("EyeHeight", 0, [(1.7, -0.3, 0, 0.031), (1.7, -0.3, 1.70, 0.031)]), 12)
    ruler.object("1.70 m reference", [soil], shapes)
    save(args.output)
    render_views(scene, [scene.objects[name] for name in args.views], args.renders,
                 args.width, args.height, args.samples)


def audit_objects(objects):
    report = {}
    for obj in objects:
        mesh = obj.data
        mesh.calc_loop_triangles()
        report[obj.name] = {
            "vertices": len(mesh.vertices),
            "triangles": len(mesh.loop_triangles),
            "near_zero_area": sum(t.area < 1e-12 for t in mesh.loop_triangles),
            "uv": [layer.name for layer in mesh.uv_layers],
            "wind": "Wind" in mesh.color_attributes,
            "wind_groups": len(obj.vertex_groups),
            "materials": [slot.name for slot in mesh.materials],
        }
    return report


def render(scene, args):
    if args.neutral:
        neutral_lighting(scene)
    if args.wet:
        mat = bpy.data.materials["CorkBark"]
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        bsdf.inputs["Coat Weight"].default_value = 0.21
        bsdf.inputs["Coat Roughness"].default_value = 0.39
        tone = mat.node_tree.nodes.new("ShaderNodeMixRGB")
        tone.blend_type = "MULTIPLY"
        tone.inputs[0].default_value = 1
        tone.inputs[2].default_value = (0.66, 0.62, 0.55, 1)
        original = bsdf.inputs["Base Color"].links[0].from_socket
        mat.node_tree.links.new(original, tone.inputs[1])
        mat.node_tree.links.new(tone.outputs[0], bsdf.inputs["Base Color"])
    if args.station != "rocky":
        soil = scene.objects["Review ground"]
        for vertex in soil.data.vertices:
            vertex.co.z = terrain_height(vertex.co.x, vertex.co.y, args.station)
        for name in ("Rocky ground debris", "Rocky ground litter"):
            if name in scene.objects:
                scene.objects[name].hide_render = True
    if args.lod != 0:
        for i in range(3):
            bpy.data.collections[f"LOD{i}"].hide_render = i != args.lod
    render_views(scene, [scene.objects[name] for name in args.views], args.renders,
                 args.width, args.height, args.samples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=Path(__file__).with_name("cork_oak_hero.json"))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--views", nargs="+", default=["05-portrait", "07-collet", "08-cork-50cm"])
    parser.add_argument("--blockout", action="store_true")
    parser.add_argument("--render-only", action="store_true")
    parser.add_argument("--export-only", action="store_true")
    parser.add_argument("--neutral", action="store_true")
    parser.add_argument("--wet", action="store_true")
    parser.add_argument("--station", choices=("plane", "slope", "rocky"), default="rocky")
    parser.add_argument("--lod", type=int, choices=range(3), default=0)
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=960)
    parser.add_argument("--samples", type=int, default=25)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if args.blockout:
        if not args.output or not args.renders or args.output.exists():
            parser.error("Blockout requires a new --output and a --renders directory.")
        blockout(json.loads(args.profile.read_text(encoding="utf-8")), args)
    elif args.render_only:
        if not bpy.data.filepath or not args.renders:
            parser.error("Open a cork oak .blend and specify --renders.")
        render(bpy.context.scene, args)
    elif args.export_only:
        if not bpy.data.filepath or not args.assets:
            parser.error("Open a cork oak .blend and specify a new --assets directory.")
        from cork_oak_production import export_tree

        export_tree(args.assets)
    else:
        if not args.output or not args.assets or args.output.exists() or args.assets.exists():
            parser.error("Production requires new --output and --assets paths.")
        from cork_oak_production import production

        scene = production(json.loads(args.profile.read_text(encoding="utf-8")), args)
        if args.renders:
            render(scene, args)


if __name__ == "__main__":
    main()
