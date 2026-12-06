"""Build the high-density Pinus uncinata master from EVORIA's mountain-pine guides."""

import argparse
from dataclasses import replace
import json
import math
from pathlib import Path
import sys
import time

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

from cembra_hd_bark import lifted_scales
from larch_growth import along_trunk, radial
from larch_production import locator
from larch_review import collection
from oak_geometry import Axis, UP, create_guides
from produce_cembra_hd import portion, preview_lighting, source_guides, wood_frame
from produce_larch_hd import as_quad_area, review_camera
from uncinata_hd_bark import PREFIX, SCARS, apply_relief, material
from uncinata_hd_crown import BRANCHING, COVER, SURFACE, drive, foliage


ASSET = "EVORIA_Pinus_Uncinata_HD"
DONOR = "TREE_MOUNTAIN_PINE_HERO_01"
SEED = 212946
GROWTH_GRAPH = DONOR + " · Living tree · Guide graph"


def shape_guides():
    guides = source_guides(GROWTH_GRAPH)
    leader = guides[0].axis
    fitted = []
    for guide in guides:
        axis = guide.axis
        controls = [list(p) for p in axis.guides]
        if axis.root and axis.order == 1:
            reinsertion = sum(int(n) for n in axis.name if n.isdigit()) % 3
            for i, point in enumerate(controls[1:], 1):
                radius = point[3]
                if i < 4:
                    point[2] = max(-radius * (.36 + .10*i), min(-.010, point[2]))
                elif i == 4 and reinsertion == 0:
                    point[2] = -.56 * radius
                else:
                    point[2] = min(point[2], -radius * 1.24 - .021)
        elif axis.root:
            seat, _, _ = fitted[guide.parent].axis.at(guide.seat)
            controls[0][:3] = seat
            for point in controls[1:]:
                point[2] = min(point[2], -1.02 * point[3] - .009)
        elif axis.order:
            for point in controls:
                z = min(point[2], leader.points[-1].z)
                centre, _ = along_trunk(leader, z)
                taper = min(1.0, max(0.0, (z - 6.17) / 3.7))
                spread = 1 + .098 * math.exp(-((z - 4.65) / 1.75)**2) - .29 * taper*taper*(3 - 2*taper)
                point[0] = centre.x + (point[0] - centre.x) * spread
                point[1] = centre.y + (point[1] - centre.y) * spread
        shaped = Axis.make(axis.name, axis.order, controls, root=axis.root, dead=axis.dead, phase=axis.phase)
        if shaped.dead:
            shaped = portion(shaped, 0, (.56, .64, .75, .68)[len(fitted) % 4], exit=.73)
        fitted.append(replace(guide, axis=shaped))
    return fitted


def preview_scene(source, asset, body, guides, sprig, cone):
    scene, rig, fill, left, right = preview_lighting(source, asset, datum_radius=11.0, forward=(.59, -.80))
    scar_azimuth, scar_height, *_ = SCARS[0]
    facing = radial(scar_azimuth)
    side = UP.cross(facing)
    centre, radius = along_trunk(guides[0].axis, scar_height)
    estimate = centre + facing * radius
    tree = BVHTree.FromObject(body, bpy.context.evaluated_depsgraph_get())

    def surface_at(position):
        hit, _, _, _ = tree.ray_cast(position + facing * .26, -facing, .55)
        if hit is None:
            raise RuntimeError("The bark inspection ray missed the bole")
        return hit

    surface = surface_at(estimate)
    detail = surface_at(estimate - side * .067 + UP * .026)
    as_quad_area(fill, "Trunk fill", surface, facing * 1.28 + UP * .48, 4.80, 1.00)
    as_quad_area(left, "Raking light left", surface, facing * .20 - side * .78 + UP * .15, 15, .12, .53)
    as_quad_area(right, "Raking light right", surface, facing * .20 + side * .78 + UP * .15, 15, .12, .53)
    cameras = collection("Inspection cameras", rig)
    cameras["evoria_presentation_only"] = True
    front = Vector((.59, -.80, 0))
    arms = [g.axis for g in guides if g.axis.order == 1 and not g.axis.root and not g.axis.dead]
    bough = min(arms, key=lambda a: abs(a.points[0].z - 2.92) - .22 * a.points[-1].dot(front))
    joint, axis, _ = bough.at(.071)
    cross = axis.cross(UP).normalized()
    twig, twig_tangent = sprig
    twig_out = Vector((twig.x, twig.y, 0)).normalized()
    fruit, fruit_out, fruit_axis = cone
    views = (
        (1, "01 · Couronne entière", (11.8, -15.4, 6.27), (.34, .04, 5.13), 53, .01),
        (11, "02 · Couronne opposée", (-13.6, 14.0, 6.56), (.37, .04, 5.13), 54, .01),
        (16, "03 · Branches vues du sol", (4.8, -8.83, 1.67), (.41, .02, 5.55), 42, .01),
        (18, "04 · Cime en plongée", (8.5, 6.6, 13.5), (.50, .01, 7.07), 36, .01),
        (21, "05 · Collet et ancrage", (1.42, -2.80, .83), (.03, 0, .35), 43, .01),
        (31, "06 · Plaques et cicatrice", surface + facing * .359 + side * .097 + UP * .044, surface, 36, .004),
        (41, "07 · Géométrie des écailles", detail + facing * .066 - side * .022 + UP * .011, detail, 23, .0015),
        (51, "08 · Départ de branche", joint + cross * .52 + UP * .17 - axis * .095, joint + axis * .086, 38, .006),
        (61, "09 · Faisceaux par deux", twig + twig_out * .136 - UP * .020, twig - twig_tangent * .006, 43, .003),
        (71, "10 · Cône à crochets", fruit + fruit_out * .126 + fruit_axis * .095, fruit, 47, .003),
    )
    for frame, name, eye, aim, lens, clip in views:
        camera = review_camera(cameras, name, eye, aim, lens, clip)
        scene.timeline_markers.new(name, frame=frame).camera = camera
        if frame == 1:
            scene.camera = camera
    scene.frame_end = 80
    scene.frame_set(1)
    bpy.context.window.view_layer = scene.view_layers["Diffuse"]
    for area in bpy.context.window.screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
            area.spaces.active.region_3d.view_camera_zoom = 9


def document_placement(asset):
    subjects = set(asset.all_objects)
    graph = bpy.context.evaluated_depsgraph_get()
    low, high = [math.inf] * 3, [-math.inf] * 3
    for entry in graph.object_instances:
        if entry.is_instance:
            if entry.parent is None or entry.parent.original not in subjects:
                continue
            obj = entry.instance_object
        else:
            obj = entry.object
            if obj.original not in subjects or obj.name.startswith("Crown · Shoot sites"):
                continue
        if obj is None or obj.type != "MESH":
            continue
        for corner in obj.bound_box:
            co = entry.matrix_world @ Vector(corner)
            for axis, value in enumerate(co):
                low[axis], high[axis] = min(low[axis], value), max(high[axis], value)
    if not all(math.isfinite(value) for value in (*low, *high)):
        raise RuntimeError("Unable to measure the asset footprint")
    asset["above_ground_height_m"] = round(high[2], 3)
    asset["footprint_xy_m"] = tuple(round(high[i] - low[i], 3) for i in range(2))
    asset["root_depth_m"] = round(-low[2], 3)
    asset["nominal_dbh_m"] = .43


def author(output, density):
    start = time.perf_counter()
    if output.exists():
        raise FileExistsError(output)
    guides = shape_guides()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    source = bpy.context.scene
    source.name = "Pinus uncinata HD · Authoring"
    source.unit_settings.system = "METRIC"
    source.unit_settings.scale_length = 1.0
    asset = collection(ASSET)
    asset.asset_mark()
    asset.asset_data.description = (
        "Pin à crochets adulte de pinède alpine, couvert printanier et estival dense, "
        "aiguilles en paires et écorce procédurale grise."
    )
    wood = collection("01 · Bole, roots and woody axes", asset)
    crown = collection("02 · Rameaux et faisceaux", asset)
    cone_collection = collection("03 · Cônes asymétriques", asset)
    guide_collection = collection("Source axes and sockets")
    modules = collection("Source spray modules")
    controls = locator("Anchor_Ground · Z up", (0, 0, 0), asset)
    controls.empty_display_size = .21
    for name, maximum, hint in (
        (COVER, 1.0, "Couverture des rameaux par les faisceaux. À 1, toute la couronne est active."),
        (BRANCHING, 1.0, "Quantité de fins rameaux latéraux et de faisceaux portés."),
        (SURFACE, 1.5, "Intensité du grain, du bump et du déplacement fin de l’écorce."),
    ):
        controls[name] = 1.0
        controls.id_properties_ui(name).update(min=0.0, max=maximum, soft_min=0.0, soft_max=maximum,
                                               precision=2, description=hint)
    paths = collection("Anatomical guide curves", guide_collection)
    create_guides([guide.axis for guide in guides], paths)
    for guide in guides:
        if guide.axis.root and guide.axis.order == 1:
            locator(f"Anchor_{guide.axis.name}", guide.axis.at(.28)[0], guide_collection)
    guide_collection.hide_render = guide_collection.hide_viewport = True

    bark = material()
    bark_group = next(n for n in bark.node_tree.nodes if n.type == "GROUP")
    drive(bark_group.inputs["Fine surface relief"], controls, SURFACE)
    print(f"Guides · {len(guides):,} from {DONOR}", flush=True)
    bole = wood_frame(guides, wood, bark, relief=apply_relief, prefix=PREFIX, seed=SEED,
                     voxel=.0062, detail_band=(.055, 2.31), detail_cuts=2)
    chips = lifted_scales(bole, guides[0].axis, wood, bark, SEED, prefix=PREFIX, scar=SCARS[0],
                         width_range=(.016, .038), height_range=(.024, .061), spacing=.063, maximum=97)
    print(f"Bark · {chips['attached_scales']} attached layers", flush=True)
    fine = wood.objects["Wood · supple continuations and twig axes"]
    graph = bpy.context.evaluated_depsgraph_get()
    supports = tuple(BVHTree.FromObject(obj, graph) for obj in (bole, fine))
    stats, sprig, cone = foliage(guides, modules, crown, cone_collection, controls, supports, SEED, density)
    print(f"Crown · {stats}", flush=True)
    for obj in asset.all_objects:
        if obj != controls:
            obj.parent = controls
    for key, value in stats.items():
        asset[key] = value
    asset["evoria_asset_id"] = ASSET
    asset["evoria_parent_asset"] = DONOR
    asset["evoria_workflow"] = "MODEL_ONLY"
    asset["taxon"] = "Pinus uncinata Ramond ex DC. · Pinus mugo subsp. uncinata"
    asset["season"] = "Printemps et été · persistant"
    asset["ground_origin_m"] = (0., 0., 0.)
    asset["up_axis"] = "Z"
    asset["seed"] = SEED
    asset["build_density_multiplier"] = density
    asset["needles_per_fascicle"] = 2
    asset["station"] = "Pinède claire subalpine, adulte vigoureux en terrain pierreux drainant."
    asset["reference_campaign"] = "EVORIA-ALPES-500-v1 / 03_pinus_uncinata"
    notes = bpy.data.texts.new("README · Pinus uncinata HD")
    notes.write(f"""EVORIA · Arbre 03 · Pinus uncinata
Collection {ASSET}. Mètres, Z vertical, origine de plantation (0, 0, 0).
{stats['needles']:,} aiguilles en volume réparties dans {stats['fascicles']:,} faisceaux de deux.
{stats['sprays']:,} points de croissance, {stats['twig_axes']:,} rameaux instanciés et {stats['cone_count']} cônes.
Fût et racines principales soudés, {chips['attached_scales']} lèvres d’écorce attachées.
Dans l’Outliner, ouvrir les propriétés personnalisées de « Anchor_Ground · Z up ».
« Aiguilles » module la couverture. « Rameaux fins » change le nombre de pousses latérales et leur feuillage.
« Microrelief » règle le détail fin de l’écorce. Les valeurs d’auteur sont à 1.
Les vues d’inspection occupent les images 1, 11, 16, 18, 21, 31, 41, 51, 61 et 71.
La lumière et le plan de référence se trouvent dans EVORIA_PREVIEW.
Analyse botanique et fonctionnement dans docs/art/trees/uncinata-hd/.
""")
    preview_scene(source, asset, bole, guides, sprig, cone)
    document_placement(asset)
    if bpy.data.images or bpy.data.libraries:
        raise RuntimeError("The HD master must contain only local procedural materials")
    output.parent.mkdir(exist_ok=True, parents=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    print(json.dumps({**stats, "seconds": time.perf_counter() - start}, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--density", type=float, default=1.0)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if not math.isfinite(args.density) or args.density <= 0:
        parser.error("--density must be a positive finite multiplier")
    author(args.output.resolve(), args.density)


if __name__ == "__main__":
    main()
