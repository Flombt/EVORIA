"""Build the autonomous, all-procedural Model First master of Larix decidua."""

import argparse
import json
import math
from pathlib import Path
import random
import sys
import time

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / ".agents/skills/evoria-advanced-lighting-engineering/scripts"))

from blender_asset_preview import configure_preview, create_ground
from larch_growth import LarchMesh, along_trunk, crown_axes, fused_bole, radial, sweep
from larch_hd_bark import (SCARS, axis_coordinates, bark_material, bole_relief, coordinates, organ_material,
                           set_attribute, smooth, value_noise)
from larch_hd_crown import foliage
from larch_production import locator
from larch_review import collection
from oak_geometry import Axis, UP, create_guides
from produce_larch import load_profile


ASSET = "EVORIA_Larix_Decidua_HD"
CUT_INDEX = 12
WELD_VOXEL_M = 0.008


def axis_section(axis, name, fractions, factors):
    guides = []
    for fraction, factor in zip(fractions, factors, strict=True):
        point, _, radius = axis.at(fraction)
        guides.append((*point, radius * factor))
    return Axis.make(name, axis.order, guides, root=axis.root, phase=axis.phase)


def welded_collars(crown, cut_z):
    pieces = []
    fused = set()
    for axis in crown.boughs:
        if axis.radii[0] < 0.021 or max(p.z for p in axis.points) > cut_z - 0.075:
            continue
        pieces.append(axis)
        fused.add(axis.name)
    primary_count = len(fused)
    for axis, parent in crown.laterals:
        if (crown.boughs[parent].name in fused and axis.radii[0] >= 0.013
                and max(p.z for p in axis.points) < cut_z - 0.060):
            pieces.append(axis)
            fused.add(axis.name)
    for i, (z, theta, reach, radius) in enumerate(((2.32, 2.31, 0.32, 0.057), (3.17, 5.19, 0.44, 0.052))):
        point, width = along_trunk(crown.trunk, z)
        theta_vec = radial(theta)
        tip = point + theta_vec * (width + reach) + UP * (-0.08 + i * 0.16)
        pieces.append(Axis.make(f"OldStub_{i:02}", 1, (
            (*(point + theta_vec * (width * 0.52)), radius * 1.45),
            (*(point + theta_vec * (width + reach * 0.24) + UP * 0.044), radius),
            (*(tip - theta_vec * 0.043 + UP * 0.027), radius * 0.65),
            (*tip, radius * 0.47)), dead=True))
    return pieces, fused, primary_count


def orient_normals(mesh, *, clean_union=False):
    bm = bmesh.new()
    removed = 0
    try:
        bm.from_mesh(mesh)
        if clean_union:
            # The voxel remesh leaves isolated fragments where tips fall below its resolution.
            base = min(bm.verts, key=lambda vertex: vertex.co.z)
            base.tag = True
            pending = [base]
            while pending:
                vertex = pending.pop()
                for edge in vertex.link_edges:
                    neighbor = edge.other_vert(vertex)
                    if not neighbor.tag:
                        neighbor.tag = True
                        pending.append(neighbor)
            fragments = [vertex for vertex in bm.verts if not vertex.tag]
            removed = len(fragments)
            if removed > 0.005 * len(bm.verts):
                raise ValueError(f"Disconnected support would remove {removed:,} vertices")
            bmesh.ops.delete(bm, geom=fragments, context="VERTS")
            invalid = sum(not edge.is_manifold for edge in bm.edges)
            if invalid:
                raise ValueError(f"Fused wood has {invalid:,} non-manifold edges")
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        bm.to_mesh(mesh)
    finally:
        bm.free()
    mesh.update()
    return removed


def fine_continuation(axis, fused):
    if axis.name not in fused:
        return axis
    threshold = WELD_VOXEL_M * 2.45
    start = next((f / 30 for f in range(3, 29) if axis.at(f / 30)[2] <= threshold), 0.84)
    # Bury the small closing ring where the wood is still resolved by the union.
    start = max(0.10, start - 0.065)
    fractions = tuple(start + (1 - start) * t for t in (0.0, 0.15, 0.32, 0.56, 0.76, 1.0))
    return axis_section(axis, axis.name + "_FineTip", fractions, (0.48, 0.87, 0.99, 1.0, 1.0, 1.0))


def branches(crown, fused, collection, material, relief_group, seed):
    data = LarchMesh()
    runs = []
    primary = []
    for axis in crown.boughs:
        rail = fine_continuation(axis, fused)
        start = len(data.vertices)
        sweep(data, rail, 21 if rail.radii[0] > 0.037 else 13, 0.062)
        primary.append((start, len(data.vertices), rail))
    runs.extend(primary)
    for axis, _ in crown.laterals:
        rail = fine_continuation(axis, fused)
        start = len(data.vertices)
        sweep(data, rail, 10 if rail.radii[0] > 0.010 else 8, 0.047)
        runs.append((start, len(data.vertices), rail))
    obj = data.object("Branchwork · taper and axial grain", [material], collection)
    mesh = obj.data
    xyz = coordinates(mesh)
    fibres = xyz.copy()
    age = np.zeros(len(xyz), dtype=np.float32)
    fissure = age.copy()
    lift = age.copy()
    for i, (start, end, axis) in enumerate(runs):
        local = axis_coordinates(xyz[start:end], axis)
        a, b, distance = local.T
        angle = np.arctan2(b, a)
        fibres[start:end] = local + (i * 0.14, i * 0.06, axis.base.z + i * 0.052)
        faded = 1 - smooth(axis.lengths[-1] * 0.24, axis.lengths[-1] * 1.05, distance)
        strength = min(0.72, axis.radii[0] * 7.6) * faded
        age[start:end] = 0.12 + strength
        uneven = value_noise(angle * 10 / math.tau, distance / 0.078, 10, seed + i)
        fissure[start:end] = (1 - smooth(0.10, 0.57, uneven)) * strength * 0.76
        lift[start:end] = (uneven - 0.45) * strength * min(0.009, axis.radii[0] * 0.17)
    for name, field in (("larch_primary_m", lift), ("larch_age", age), ("larch_fissure", fissure)):
        set_attribute(mesh, name, field)
    set_attribute(mesh, "larch_fibre_m", fibres, "FLOAT_VECTOR")
    obj.modifiers.new("Age-scaled branch plates", "NODES").node_group = relief_group
    obj["primary_boughs"] = len(primary)
    obj["secondary_axes"] = len(crown.laterals)
    return obj


def flakes(bole, crown, target, material, seed):
    """Project occasional attached bark lips onto the evaluated bole."""
    rng = random.Random(seed + 711)
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    tree = BVHTree.FromObject(bole, graph)
    surface_mesh = bole.evaluated_get(graph).data
    mesh = LarchMesh()
    centers = []
    field_names = ("larch_fibre_m", "larch_age", "larch_fissure", "larch_inner")
    fields = [surface_mesh.attributes[name].data for name in field_names]
    samples = [[] for _ in fields]
    count = 0
    side_count, levels = 6, 8
    proposals = [(SCARS[0][1] + z, SCARS[0][0] + a) for z, a in (
        (-0.10, -0.27), (0.12, -0.17), (-0.045, 0.25), (0.06, 0.39))]
    proposals.extend((rng.uniform(0.29, 6.66), rng.uniform(0.0, math.tau)) for _ in range(265))
    for height, azimuth in proposals:
        p, radius = along_trunk(crown.trunk, height)
        forward = radial(azimuth)
        start = p + forward * radius
        if any((start - other).length < 0.126 for other in centers):
            continue
        shoulder, normal, _, _ = tree.ray_cast(p + forward * (radius + 0.35), -forward, 0.59)
        if shoulder is None or normal.dot(forward) < 0.40:
            continue
        broad = rng.uniform(0.019, 0.058)
        tall = rng.uniform(0.031, 0.122)
        lift = rng.uniform(0.0016, 0.0068)
        drift = rng.uniform(-0.31, 0.31)
        teeth = rng.uniform(0.003, 0.010)
        phase = rng.random() * math.tau
        top, bottom, seats = [], [], []
        for j in range(levels):
            t = j / (levels - 1)
            width = broad * (0.19 + 0.81 * math.sin(math.pi * (0.04 + t * 0.88)) ** 0.79)
            for i in range(side_count):
                s = i / (side_count - 1) - 0.5
                lobes = 0.56 * math.sin(7.5 * s + phase) + 0.44 * math.sin(17.2 * s - 2.2 * phase)
                z = height + (t - 0.5) * tall + (lobes * 0.0058 - 0.012 * abs(s)) * t**1.5
                center, r = along_trunk(crown.trunk, z)
                d = (s + drift * (t - 0.5)) * width + teeth * math.sin(phase + 8.1 * t + 2.1 * s)
                direction = radial(azimuth + d / max(0.09, r))
                hit, surface, index, _ = tree.ray_cast(center + direction * (r + 0.31), -direction, 0.52)
                if hit is None or direction.dot(surface) < 0.32:
                    break
                edge = lift * (t**2.5) * (0.67 + 0.27 * math.cos(s * 4.7 + phase) + 0.06 * lobes)
                # The upper root of each lip crosses the bark; the distal tip is raised.
                offset = -0.0011 * (1 - t) + 0.00072 + edge
                top.append(hit + surface * offset)
                bottom.append(hit + surface * (offset - 0.0008 - 0.0012 * (1 - t)))
                polygon = surface_mesh.polygons[index]
                seats.append(min(polygon.vertices, key=lambda k: (surface_mesh.vertices[k].co - hit).length_squared))
            if len(top) != (j + 1) * side_count:
                break
        if len(top) != levels * side_count:
            continue
        base = len(mesh.vertices)
        centers.append(start)
        count += 1
        for vertex in (*top, *bottom):
            mesh.point(vertex)
        samples[0].extend(tuple(fields[0][index].vector) for index in (*seats, *seats))
        for sample, field in zip(samples[1:], fields[1:], strict=True):
            sample.extend(field[index].value for index in (*seats, *seats))
        half = len(top)
        uv = ((0, 0), (1, 0), (1, 1), (0, 1))
        for j in range(levels - 1):
            for i in range(side_count - 1):
                a = base + j * side_count + i
                face = (a, a + 1, a + side_count + 1, a + side_count)
                mesh.face(face, uv)
                mesh.face(tuple(n + half for n in reversed(face)), uv)
        perimeter = (
            list(range(side_count))
            + [j * side_count + side_count - 1 for j in range(1, levels)]
            + list(range(half - 2, half - side_count - 1, -1))
            + [j * side_count for j in range(levels - 2, 0, -1)]
        )
        for first, last in zip(perimeter, perimeter[1:] + perimeter[:1]):
            a, b = base + first, base + last
            mesh.face((b, a, a + half, b + half), uv)
        if count == 72:
            break
    if not mesh.faces:
        raise ValueError("No bark lip found a stable surface")
    obj = mesh.object("Bark lips · attached and undercut", [material], target)
    orient_normals(obj.data)
    for i, (name, sample) in enumerate(zip(field_names, samples, strict=True)):
        set_attribute(obj.data, name, sample, "FLOAT_VECTOR" if i == 0 else "FLOAT")
    obj["lips"] = count
    return obj


def as_quad_area(collection, name, aim, offset, power, size, size_y=None):
    data = bpy.data.lights.new(name, "AREA")
    data.shape = "RECTANGLE"
    data.size, data.size_y = size, size_y or size
    data.energy = power
    data.use_shadow = True
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.location = Vector(aim) + Vector(offset)
    obj.rotation_euler = (Vector(aim) - obj.location).to_track_quat("-Z", "Y").to_euler()
    obj["evoria_presentation_only"] = True


def review_camera(collection, name, eye, aim, lens, clip_start=0.01):
    data = bpy.data.cameras.new(name)
    data.lens, data.clip_start, data.clip_end = lens, clip_start, 240
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.location = eye
    obj.rotation_euler = (Vector(aim) - obj.location).to_track_quat("-Z", "Y").to_euler()
    obj["evoria_presentation_only"] = True
    return obj


def analytic_world(preview):
    world = preview.world
    tree = world.node_tree
    images = [item.image for item in tree.nodes if item.type == "TEX_ENVIRONMENT" and item.image]
    tree.nodes.clear()
    light = tree.nodes.new("ShaderNodeBackground")
    light.inputs["Color"].default_value = (0.39, 0.41, 0.45, 1.0)
    light.inputs["Strength"].default_value = 0.41
    light.location = (-260, 20)
    end = tree.nodes.new("ShaderNodeOutputWorld")
    tree.links.new(light.outputs[0], end.inputs[0])
    world.name = "EVORIA Preview · analytic sky"
    del preview["evoria_preview_hdri"]
    for image in images:
        bpy.data.images.remove(image)


def preview_scene(source, asset, crown):
    view = configure_preview(source, profile="PREVIEW_VEGETATION", collection=asset, forward=(1, 0.58),
                             viewport_profile="QUALITY_PREVIEW", exposure=-0.36)
    analytic_world(view)
    view.view_settings.look = "AgX - Medium High Contrast"
    view.render.resolution_x = view.render.resolution_y = 1440
    rig = bpy.data.collections["EVORIA_PREVIEW_LIGHTING"]
    diffuse = collection("Diffuse key", rig)
    for light in list(rig.objects):
        if light.type == "LIGHT":
            light.data.energy *= 0.62
            diffuse.objects.link(light)
            rig.objects.unlink(light)
    grazing_left = collection("Grazing left", rig)
    grazing_right = collection("Grazing right", rig)
    fill = collection("Macro fill", rig)
    scar_z = SCARS[0][1]
    core, width = along_trunk(crown.trunk, scar_z)
    normal = radial(SCARS[0][0])
    side = UP.cross(normal)
    surface = core + normal * width
    as_quad_area(fill, "Bole diffuse softbox", surface, normal * 1.24 + UP * 0.37, 6.0, 1.01)
    as_quad_area(grazing_left, "Grazing key left", surface, normal * 0.22 - side * 0.92 + UP * 0.16, 20.0, 0.12, 0.63)
    as_quad_area(grazing_right, "Grazing key right", surface, normal * 0.22 + side * 0.92 + UP * 0.16, 20.0, 0.12, 0.63)
    datum = collection("Planting datum · preview only", rig)
    datum["evoria_presentation_only"] = True
    create_ground(datum, Vector((0, 0, 0)), 0.036, 18.0)
    floor = bpy.data.objects["EVORIA Preview · Ground"].data.materials[0]
    floor.name = "EVORIA Preview · matte planting datum"
    floor.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.28, 0.27, 0.25, 1)
    main = view.view_layers[0]
    main.name = "Diffuse"
    views = (main, view.view_layers.new("Bark · Grazing left"), view.view_layers.new("Bark · Grazing right"))
    for layer, active in zip(views, (diffuse, grazing_left, grazing_right), strict=True):
        branch = layer.layer_collection.children[rig.name]
        for light in (diffuse, grazing_left, grazing_right):
            branch.children[light.name].exclude = light != active

    cameras = collection("Inspection cameras", rig)
    cameras["evoria_presentation_only"] = True
    twig, heading, _ = crown.close_shoot.axis.at(0.76)
    front = -UP.cross(heading).normalized()
    bough = crown.boughs[6]
    attach = bough.at(0.09)[0]
    bough_view = (bough.points[-1] - bough.points[0]).normalized()
    flank = bough_view.cross(UP).normalized()
    settings = (
        (1, "01 · Entire tree", (29, -41, 16.3), (0.0, 0, 14.1), 53, 0.01),
        (11, "02 · Reverse and crown", (-36, 34, 18.6), (0.12, 0, 14.1), 48, 0.01),
        (21, "03 · Root flare", (2.20, -3.50, 0.97), (0, 0, 0.53), 39, 0.01),
        (31, "04 · Bole and old scar", surface + normal * 0.41 + side * 0.16 + UP * 0.079, surface, 42, 0.008),
        (41, "05 · Bark macro", surface + normal * 0.151 - side * 0.041 + UP * 0.031,
         surface + UP * 0.017, 31, 0.002),
        (51, "06 · Branch junction", attach + flank * 0.70 + UP * 0.24 - bough_view * 0.16,
         attach + bough_view * 0.13, 42, 0.008),
        (61, "07 · Short and long shoots", twig + front * 0.125 + UP * 0.085, twig + heading * 0.012, 43, 0.004),
        (71, "08 · Needles from below", twig - front * 0.135 - UP * 0.083, twig + heading * 0.013, 43, 0.004),
    )
    for n, name, eye, aim, lens, clip in settings:
        cam = review_camera(cameras, name, eye, aim, lens, clip)
        marker = view.timeline_markers.new(name, frame=n)
        marker.camera = cam
        if n == 1:
            view.camera = cam
    view.frame_end = 80
    view.frame_set(1)
    bpy.context.window.view_layer = main
    for area in bpy.context.window.screen.areas:
        if area.type == "VIEW_3D":
            space = area.spaces.active
            space.overlay.show_overlays = False
            space.region_3d.view_perspective = "CAMERA"
            space.region_3d.view_camera_zoom = 5
    return view


def metadata(owner, scene, profile, metrics, trunk, lips):
    owner["evoria_asset_id"] = ASSET
    owner["evoria_parent_asset"] = profile["id"]
    owner["taxon"] = profile["taxon"]
    owner["author_seed"] = profile["seed"]
    owner["source_quality"] = "MODEL_ONLY · HD"
    owner["season"] = "summer"
    owner["reference_campaign"] = "EVORIA-ALPES-500-v1"
    owner["up_axis"] = "Z"
    owner["ground_origin_m"] = (0.0, 0.0, 0.0)
    owner["nominal_height_m"], owner["nominal_dbh_m"] = profile["height_m"], profile["dbh_m"]
    owner["station"] = "Alpine montane, light exposure, drained substrate"
    owner["turf_placement"] = "Root flare at planting Z=0, anchoring axes continue below ground"
    owner["crown_sprays"], owner["needle_count"] = metrics["sprays"], metrics["needles"]
    owner["organ_prototypes"] = metrics["prototypes"]
    scene["evoria_preview_profile"] = "PREVIEW_VEGETATION"
    notes = bpy.data.texts.new("README · Larix HD")
    notes.write(f"""EVORIA — Test 01 · Larix decidua
Source éditable, un individu adulte en été. Échelle 1 unité = 1 m.
Pivot de plantation (0, 0, 0), Z vertical. Employer la collection {ASSET} pour l’assemblage.
Le profil historique {profile['id']} et la graine {profile['seed']} commandent les axes.
Les axes, attaches et modules restent accessibles dans la scène source.
Fût et collet soudés localement. Les raccords de charpentières âgées appartiennent au volume.
Le modificateur Bark relief porte les fissures et les plaques par des distances signées en mètres.
Les détails secondaires associent déplacement géométrique et grain de surface.
Le groupe EVORIA · Larix bark layers pilote les fibres fines.
{lips['lips']} lèvres d’écorce géométriques. {metrics['sprays']} pousses 3D instanciées.
{metrics['needles']} aiguilles en géométrie sur {metrics['prototypes']} prototypes. {metrics['cones']} cônes mûrs.
Ouverture dans EVORIA_PREVIEW.
Les marqueurs des images 1, 11, 21, 31, 41, 51, 61 et 71 changent le cadrage d’inspection.
Les couches de vue Diffuse, Bark · Grazing left et Bark · Grazing right partagent l’exposition.
Références : docs/art/trees/larix-hd/ANALYSE_REFERENCES.md.
""")
    notes.write("\nMesures de construction\n")
    notes.write(json.dumps({**metrics, "bark_displacement_m": (trunk["relief_min_m"], trunk["relief_max_m"])},
                           indent=2, ensure_ascii=False))
    notes.write("\n")


def build(output):
    started = time.perf_counter()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    source = bpy.context.scene
    source.name = "Larix HD · Authoring"
    source.unit_settings.system = "METRIC"
    source.unit_settings.scale_length = 1.0
    profile = load_profile(HERE / "larch_hero.json")
    crown = crown_axes(profile)
    print(f"Growth · {len(crown.boughs)} boughs, {len(crown.laterals)} branches, {len(crown.shoots)} spray sites",
          flush=True)
    asset = collection(ASSET)
    asset.asset_mark()
    wood = collection("01 · Bole, roots and branches", asset)
    canopy = collection("02 · True needle geometry", asset)
    organs = collection("03 · Persistent cones", asset)
    guides = collection("Source guides and sockets")
    modules = collection("Source spray modules")
    pivot = locator("Anchor_Ground · Z up", (0, 0, 0), asset)
    pivot.empty_display_size = 0.25
    pivot["role"] = "Ground origin in metres"
    growth = collection("Growth axes", guides)
    create_guides([crown.trunk, *crown.roots, *crown.boughs, *(axis for axis, _ in crown.laterals)], growth)
    growth.hide_viewport = growth.hide_render = True
    for i, root in enumerate(crown.roots):
        locator(f"Anchor_Root_{i:02}", root.at(0.36)[0], guides)
    for i in (0, 6, 16, 29):
        locator(f"Anchor_Branch_{i:02}", crown.boughs[i].at(0.053)[0], guides)
    guides.hide_render = guides.hide_viewport = True

    bark = bark_material()
    twig = organ_material("Larix · Young twig and spur", "533824", "956f4e", 0.72)
    needles = organ_material("Larix · Summer needles", "31591c", "82b050", 0.49, translucent=0.31)
    cone_mat = organ_material("Larix · Mature cone scales", "453022", "8d6a4b", 0.73)
    collar_axes, fused, primary_welds = welded_collars(crown, crown.trunk.guides[CUT_INDEX][2])
    data = fused_bole(crown, wood, bark, WELD_VOXEL_M, None, 94, 0.025,
                      cut_index=CUT_INDEX, collars=collar_axes, bole_sides=80, transfer_uv=False)
    bole = data.object("Bole · fused roots and mature collars", [bark], wood)
    del data
    removed = orient_normals(bole.data, clean_union=True)
    bole["welded_collars"] = primary_welds
    bole["welded_laterals"] = len(fused) - primary_welds
    bole["voxel_m"] = WELD_VOXEL_M
    bole["fragment_vertices_removed"] = removed
    print(f"Fused envelope · {len(bole.data.vertices):,} vertices before relief, {removed:,} discarded as fragments",
          flush=True)
    bole_relief(bole, crown, collar_axes, profile["seed"])
    print(f"Bole · {len(bole.data.vertices):,} vertices, {primary_welds} mature collars, "
          f"{len(fused) - primary_welds} secondary junctions", flush=True)
    branchwork = branches(crown, fused, wood, bark, bole.modifiers[0].node_group, profile["seed"])
    lips = flakes(bole, crown, wood, bark, profile["seed"])
    metrics = foliage(crown, modules, canopy, wood, organs, (needles, twig, cone_mat), profile["seed"])
    print(f"Canopy · {metrics}", flush=True)
    for obj in [*asset.all_objects]:
        if obj != pivot:
            obj.parent = pivot
    for obj in modules.objects:
        obj.hide_set(True)
        obj.hide_render = True
    metadata(asset, source, profile, metrics, bole, lips)
    preview_scene(source, asset, crown)
    if bpy.data.images:
        raise ValueError(f"Unexpected image datablocks: {list(bpy.data.images.keys())}")
    output.parent.mkdir(exist_ok=True, parents=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    result = {**metrics, "bole_vertices": len(bole.data.vertices), "branch_vertices": len(branchwork.data.vertices),
              "collars": primary_welds, "welded_laterals": len(fused) - primary_welds,
              "lips": lips["lips"], "seconds": time.perf_counter() - started}
    print(json.dumps(result), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    build(args.output.resolve())


if __name__ == "__main__":
    main()
