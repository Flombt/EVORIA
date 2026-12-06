"""Build the procedural high-density European sycamore master for EVORIA."""

import argparse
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
from produce_cembra_hd import Guide, preview_lighting, wood_frame
from produce_larch_hd import as_quad_area, review_camera
from produce_uncinata_hd import document_placement
from sycamore_growth import grow
from sycamore_hd_bark import PREFIX, SCARS, material, relief
from sycamore_hd_crown import BRANCHING, COVER, SURFACE, YOUNG, crown, drive


ASSET = "EVORIA_Acer_Pseudoplatanus_HD"
DONOR = "TREE_SYCAMORE_MAPLE_HERO_01"
SEED = 729061


def fraction_on(axis, point):
    closest, centre = math.inf, 0.0
    for i, (a, b) in enumerate(zip(axis.points, axis.points[1:])):
        line = b-a
        t = min(1., max(0., (point-a).dot(line)/line.length_squared))
        distance = (point-a-line*t).length_squared
        if distance < closest:
            closest = distance
            centre = axis.lengths[i] + t*line.length
    return centre/axis.lengths[-1]


def growth_guides():
    profile = json.loads((HERE / "sycamore_hero.json").read_text(encoding="utf-8"))
    primaries, roots, ranks = grow(profile, "Flat")
    guides, names = [], {}
    for old in [primaries[0], *roots, *primaries[1:], *(a for level in ranks.values() for a in level)]:
        controls = []
        for x, y, z, radius in old.guides:
            if old.root:
                # Exposed departures return into the substrate at their original reach.
                controls.append((x*.97, y*.97, z*.88, radius))
            else:
                spread = 1.13 + .063*math.exp(-((z-13.0)/5.2)**2)
                taper = .71 if old.order == 0 and z < 0 else 1.0
                controls.append((x*spread, y*spread, z*.877, radius*taper))
        axis = Axis.make(old.name, old.order, controls, root=old.root, phase=old.phase)
        if not axis.order:
            parent, seat, family = None, 0.0, 0
        else:
            key = "Root_Ravine" if axis.name == "Root_RavineFork" else (
                "Leader" if axis.order <= 1 else axis.name.rsplit(".", 1)[0])
            parent = names[key]
            seat = fraction_on(guides[parent].axis, axis.points[0])
            family = len(guides) if axis.order == 1 else guides[parent].family
        names[axis.name] = len(guides)
        guides.append(Guide(axis, parent, seat, family))
    return guides


def organize_guides(paths):
    groups = tuple(collection(name, paths) for name in (
        "01 · Leader", "02 · Root architecture", "03 · Scaffold branches", "04 · Ramifications"))
    for obj in list(paths.objects):
        if obj.name == "Guide_Leader":
            owner = groups[0]
        elif obj.name.startswith("Guide_Root_"):
            owner = groups[1]
        elif "." in obj.name:
            owner = groups[3]
        else:
            owner = groups[2]
        owner.objects.link(obj)
        paths.objects.unlink(obj)


def inspection(source, asset, body, guides, bank, templates):
    scene, rig, fill, left, right = preview_lighting(source, asset, datum_radius=None, forward=(.63, -.78))
    neutral = rig.children["Diffuse key"]
    backlight = collection("Canopy backlight", rig)
    sample_light = collection("Organ studies diffuse", rig)
    sample_transmit = collection("Organ studies transmitted", rig)
    blade_room = collection("Leaf study views", rig)
    twig_room = collection("Petiole study views", rig)
    cameras = collection("Inspection cameras", rig)
    for item in (blade_room, twig_room, cameras):
        item["evoria_presentation_only"] = True
    sample = bank.objects["Maple Lamina 06 · Sun deep sinuses"].copy()
    sample.name = "Study · Median sycamore lamina"
    blade_room.objects.link(sample)
    sample.hide_render = False
    sample["evoria_presentation_only"] = True
    sprig = templates[5].copy()
    sprig.name = "Study · Opposite petioles and shoots"
    twig_room.objects.link(sprig)
    sprig.hide_render = False
    sprig["evoria_presentation_only"] = True
    for name in ("Canopy · Backlight", "Leaf · Diffuse", "Leaf · Transmitted", "Twig · Diffuse"):
        scene.view_layers.new(name)
    settings = {
        "Diffuse": (neutral, fill), "Bark · Grazing left": (left, fill), "Bark · Grazing right": (right, fill),
        "Canopy · Backlight": (backlight,), "Leaf · Diffuse": (blade_room, sample_light),
        "Leaf · Transmitted": (blade_room, sample_transmit), "Twig · Diffuse": (twig_room, sample_light),
    }
    for layer in scene.view_layers:
        root = layer.layer_collection.children
        root["Source leaf library"].exclude = True
        root["Source axes and sockets"].exclude = True
        root["Source spray modules"].exclude = True
        root[asset.name].exclude = layer.name.startswith(("Leaf ·", "Twig ·"))
        for c in (neutral, fill, left, right, backlight, sample_light, sample_transmit, blade_room, twig_room):
            root[rig.name].children[c.name].exclude = c not in settings[layer.name]
    azimuth, height, *_ = SCARS[0]
    outward = radial(azimuth)
    side = UP.cross(outward)
    centre, width = along_trunk(guides[0].axis, height)
    rough = centre+outward*width
    bv = BVHTree.FromObject(body, bpy.context.evaluated_depsgraph_get())
    surface, _, _, _ = bv.ray_cast(rough+outward*.36, -outward, .60)
    dip, _, _, _ = bv.ray_cast(rough+outward*.36-side*.125+UP*.11, -outward, .65)
    if surface is None or dip is None:
        raise RuntimeError("The camera missed the bark patch")
    as_quad_area(fill, "Bark ambient fill", surface, outward*1.1 + UP*.58, 4.65, 1.12)
    as_quad_area(left, "Raking from left", surface, outward*.21-side*.87+UP*.23, 16, .15,.58)
    as_quad_area(right, "Raking from right", surface, outward*.19+side*.84+UP*.21, 17, .15,.58)
    as_quad_area(backlight, "Transmitted canopy light", (.5,.3,12), (-3,7,17), 3250, 7.3, 5.7)
    as_quad_area(backlight, "Under-canopy fill", (.5,.3,8.5), (3,-9,-5), 260, 8.3)
    as_quad_area(sample_light, "Diffuse organ key", (.12,.05,0), (.36,-.18,.38), 8.0, .48)
    as_quad_area(sample_light, "Diffuse organ return", (.08,.05,0), (-.18,.32,-.29), 2.7, .43)
    as_quad_area(sample_transmit, "Light through lamina", (0,.08,0), (-.015,.035,.23), 6.0, .16)
    as_quad_area(sample_transmit, "Dim front fill", (0,.08,0), (.10,-.18,-.34), .9, .45)
    family = next(g.axis for g in guides if g.axis.name == "EastFan")
    joint, tangent, _ = family.at(.077)
    branch_side = tangent.cross(UP).normalized()
    views = (
        (1, "01 · Couronne entière", (27,-32,13.3), (.15,.35,11.3), 53, .012),
        (11, "02 · Couronne latérale", (34,26,14.4), (.40,.35,11.3), 53, .012),
        (21, "03 · Couronne opposée", (-29,32,14.0), (.4,.6,11.3), 53, .012),
        (31, "04 · Autre côté", (-32,-28,12.8), (.35,.50,11.4), 53, .012),
        (41, "05 · Sous la canopée", (5.0,-9.6,1.55), (.45,.25,13.2), 28, .010),
        (51, "06 · Couronne en plongée", (16,20,36.4), (.55,.60,13.5), 39, .014),
        (61, "07 · Collet et racines", (3.4,-5.7,1.62), (0,.06,.37), 49, .010),
        (71, "08 · Écailles et ancienne insertion", surface+outward*.359+side*.123+UP*.052, surface, 36, .004),
        (81, "09 · Écailles en géométrie", dip+outward*.067-side*.021+UP*.007, dip, 23, .0015),
        (91, "10 · Emplanture et branches", joint+branch_side*1.98+UP*.26-tangent*.39,
         joint+tangent*.18, 38, .006),
        (101, "11 · Rameau et pétioles opposés", (.25,-.61,.71), (.25,0,.045), 44, .002),
        (111, "12 · Recto et nervation", (0,.068,.36), (0,.068,0), 52, .002),
        (116, "13 · Nervures à huit centimètres", (0,.087,.078), (0,.087,0), 37, .001),
        (121, "14 · Verso et lumière transmise", (0,.068,-.36), (0,.068,0), 52, .002),
    )
    for frame, name, eye, aim, lens, clip in views:
        cam = review_camera(cameras, name, eye, aim, lens, clip)
        if frame in {111,116,121}:
            cam.rotation_euler = (0, math.pi if frame == 121 else 0, 0)
        scene.timeline_markers.new(name, frame=frame).camera = cam
        if frame == 1:
            scene.camera = cam
    scene.frame_end = 128
    scene.frame_set(1)
    bpy.context.window.view_layer = scene.view_layers["Diffuse"]
    for area in bpy.context.window.screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
            area.spaces.active.region_3d.view_camera_zoom = 8


def build(output, density):
    if output.exists():
        raise FileExistsError(output)
    start = time.perf_counter()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    source = bpy.context.scene
    source.name = "Acer pseudoplatanus HD · Authoring"
    source.unit_settings.system = "METRIC"
    source.unit_settings.scale_length = 1.0
    asset = collection(ASSET)
    asset.asset_mark()
    asset.asset_data.description = "Érable sycomore adulte en début d’été, canopée dense et écorce exfoliée procédurale."
    wood = collection("01 · Bole, roots and scaffold", asset)
    canopy = collection("02 · Opposite shoots and leaves", asset)
    source_axes = collection("Source axes and sockets")
    modules = collection("Source spray modules")
    bank = collection("Source leaf library")
    controls = locator("Anchor_Ground · Z up", (0,0,0), asset)
    controls.empty_display_size = .32
    for name, value, maximum, hint in (
        (COVER, 1.0, 1.0, "Couverture des rameaux par les paires et leurs pétioles."),
        (BRANCHING, 1.0, 1.0, "Rameaux supplémentaires, avec leurs propres feuilles."),
        (YOUNG, .34, 1.0, "Proportion des jeunes variantes de limbe en plus des cohortes exposées et ombragées."),
        (SURFACE, 1.0, 1.5, "Intensité du grain et du déplacement fin de l’écorce."),
    ):
        controls[name] = value
        controls.id_properties_ui(name).update(min=0., max=maximum, soft_min=0., soft_max=maximum, description=hint)
    guides = growth_guides()
    paths = collection("Anatomical guide curves", source_axes)
    create_guides([g.axis for g in guides], paths)
    organize_guides(paths)
    for g in guides:
        if g.axis.root:
            locator(f"Anchor_{g.axis.name}", g.axis.at(.36)[0], source_axes)
    source_axes.hide_render = source_axes.hide_viewport = True
    bark = material()
    bark_layers = next(n for n in bark.node_tree.nodes if n.type == "GROUP")
    drive(bark_layers.inputs["Fine surface relief"], controls, SURFACE)
    print(f"Guides · {len(guides):,} from {DONOR}", flush=True)
    bole = wood_frame(guides, wood, bark, relief=relief, prefix=PREFIX, seed=SEED,
                     voxel=.0086, detail_band=(.035,2.52), detail_cuts=2)
    scales = lifted_scales(bole, guides[0].axis, wood, bark, SEED, prefix=PREFIX, scar=SCARS[0],
                          width_range=(.033,.099), height_range=(.032,.105), spacing=.107, maximum=97)
    branchwork = wood.objects["Wood · supple continuations and twig axes"]
    graph = bpy.context.evaluated_depsgraph_get()
    supports = tuple(BVHTree.FromObject(o, graph) for o in (bole, branchwork))
    stats, templates = crown(guides, bank, modules, canopy, controls, supports, SEED, density)
    print(f"Crown · {stats}", flush=True)
    for obj in asset.all_objects:
        if obj != controls:
            obj.parent = controls
    for name, value in stats.items():
        asset[name] = value
    asset["evoria_asset_id"] = ASSET
    asset["evoria_parent_asset"] = DONOR
    asset["evoria_workflow"] = "MODEL_ONLY"
    asset["taxon"] = "Acer pseudoplatanus L."
    asset["season"] = "Fin de printemps et début d’été · feuillage développé"
    asset["station"] = "Lisière de forêt de montagne fraîche, sol drainé, collet au niveau du terrain."
    asset["seed"] = SEED
    asset["ground_origin_m"] = (0.,0.,0.)
    asset["up_axis"] = "Z"
    asset["reference_campaign"] = "EVORIA-ALPES-500-v1 / 04_acer_pseudoplatanus"
    notes = bpy.data.texts.new("README · Acer pseudoplatanus HD")
    notes.write(f"""EVORIA · Arbre 04 · Acer pseudoplatanus L.
Collection {ASSET}. Mètres, Z vertical, origine de plantation (0, 0, 0).
{stats['leaves']:,} feuilles réparties en paires sur {stats['shoot_sites']:,} pousses instanciées.
{stats['leaf_variants']} limbes géométriques, {stats['annual_axes']:,} jeunes axes, {scales['attached_scales']} lèvres d’écorce.
Sélectionner Anchor_Ground · Z up pour Couverture, Rameaux fins, Jeunes feuilles et Microrelief.
Dans EVORIA_PREVIEW, choisir les images 1, 11, 21 et 31 pour comparer les faces.
La vue 41 regarde sous la canopée avec Diffuse et Canopy · Backlight. La vue 51 est en plongée.
Utiliser les calques des rasantes à l’image 71. À 101, 111–116 et 121 utiliser les calques Twig · Diffuse,
Leaf · Diffuse et Leaf · Transmitted. Les témoins utilisent les mêmes organes que la canopée.
Fiches et méthodes dans docs/art/trees/sycamore-hd/.
""")
    inspection(source, asset, bole, guides, bank, templates)
    document_placement(asset)
    asset["nominal_dbh_m"] = .95
    if bpy.data.images or bpy.data.libraries:
        raise RuntimeError("The master must contain local procedural materials")
    output.parent.mkdir(exist_ok=True, parents=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    print(json.dumps({**stats, "seconds": time.perf_counter()-start}, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--density", type=float, default=1.0)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.density <= 0 or not math.isfinite(args.density):
        parser.error("--density must be a positive finite multiplier")
    build(args.output.resolve(), args.density)


if __name__ == "__main__":
    main()
