"""Build the dense spring and summer master of Picea abies from the EVORIA spruce guides."""

import argparse
from collections import defaultdict
from dataclasses import replace
import json
import math
from pathlib import Path
import random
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
from larch_hd_bark import node
from larch_production import locator
from larch_review import collection
from oak_geometry import Axis, GOLDEN_ANGLE, MeshData, UP, frame, tube
from picea_hd_bark import PREFIX, SCARS, apply_relief, material
from picea_hd_crown import BRANCHING, COLOUR, COVER, EXTENSION, FLAKES, GRAIN, ROUGHNESS, SEED_CONTROL, SPRING, VOLUME, foliage
from pine_details import scale as cone_scale
from produce_cembra_hd import portion, preview_lighting, source_guides, wood_frame
from produce_larch_hd import as_quad_area, review_camera
from produce_uncinata_hd import document_placement
from uncinata_hd_crown import cone_skin, drive, insert_on_wood


ASSET = "EVORIA_Picea_Abies_HD"
DONOR = "TREE_NORWAY_SPRUCE_HERO_01"
GUIDE_TEXT = DONOR + " · Living tree · Guide graph"
SEED = 429137
POSE = Vector((.64, -.77, 0)).normalized()


def fit_guides():
    original = source_guides(GUIDE_TEXT)
    leader = original[0].axis
    fitted = []
    for guide in original:
        axis = guide.axis
        controls = [list(point) for point in axis.guides]
        for i, point in enumerate(controls):
            x, y, z, width = point
            point[3] = width * (1.14 if axis.order <= 1 or axis.root else 1.07)
            if axis.root:
                if axis.order == 1 and 0 < i < 4:
                    point[2] = max(-point[3]*(.34 + i*.12), min(.043 if i == 1 else -.012, z))
                elif i and axis.order > 1:
                    point[2] = min(z, -point[3] - .015)
                elif i >= 4:
                    point[2] = min(z, -point[3]*1.17 - .019)
                continue
            point[2] = z * 1.074
            if axis.order:
                centre, _ = along_trunk(leader, z)
                reach = math.hypot(x-centre.x, y-centre.y)
                band = math.exp(-((z - 9.0) / 8.6)**2)
                breath = 1.0 + (.11 + .045*math.sin(1.8*x + .25*z)) * band
                point[0] = centre.x + (x-centre.x) * breath
                point[1] = centre.y + (y-centre.y) * (breath - .022 * band)
                point[2] += (.14 * math.sin(.49*z + .62*x) - .16) * min(1.0, reach / 3.2) * band
        if guide.parent is not None and axis.root and axis.order > 1:
            p, _, _ = fitted[guide.parent].axis.at(guide.seat)
            controls[0][:3] = p
        shaped = Axis.make(axis.name, axis.order, controls, root=axis.root, dead=axis.dead, phase=axis.phase)
        if shaped.dead:
            shaped = portion(shaped, 0, (.39, .55, .63, .49)[len(fitted) % 4], exit=.73)
        fitted.append(replace(guide, axis=shaped))
    return fitted


def guide_objects(records, owner):
    orders = defaultdict(list)
    for guide in records:
        axis = guide.axis
        orders["Roots" if axis.root else f"Order {axis.order}"].append(axis)
    for order, axes in orders.items():
        name = f"Anatomical axes · {order}"
        data = bpy.data.curves.new(name, "CURVE")
        data.dimensions = "3D"
        obj = bpy.data.objects.new(name, data)
        owner.objects.link(obj)
        obj["axes"] = len(axes)
        for axis in axes:
            spline = data.splines.new("POLY")
            spline.points.add(len(axis.points)-1)
            for point, co, radius in zip(spline.points, axis.points, axis.radii, strict=True):
                point.co = (*co, 1)
                point.radius = radius
    for guide in records:
        if guide.axis.root and guide.axis.order == 1:
            locator(f"Anchor_{guide.axis.name}", guide.axis.at(.36)[0], owner)
    owner.hide_render = owner.hide_viewport = True


def cone_body(mesh, base, direction, length, colour, rng):
    right, up = frame(direction)
    radius = length * rng.uniform(.121, .155)
    bend = right * rng.uniform(-.015, .015)
    stations = (0., .09, .25, .48, .68, .87, .96, 1.)
    guide = [(*(base + direction*length*t + bend*t*t),
              max(.00065, .79*radius * math.sin(math.pi*t)**.40 * (1.15-.32*t))) for t in stations]
    tube(mesh, Axis.make("Seed cone · central rachis", 4, guide), 9, material=colour)
    count = rng.randint(71, 96)
    phase = rng.random() * math.tau
    for i in range(count):
        t = .051 + .934 * (i + rng.uniform(.15, .87)) / count
        theta = phase + i * GOLDEN_ANGLE
        normal = right*math.cos(theta) + up*math.sin(theta)
        girth = max(.13, math.sin(math.pi*t)**.42 * (1.14 - .26*t))
        depth = radius * girth
        seat = base + direction*(t * length * .938) + bend*t*t + normal*depth
        cone_scale(mesh, seat, direction, normal, .135*depth, .74*depth, (.232-.076*t)*length*girth,
                   colour, root_depth=depth*.34)
    return count


def organs(records, receiver, supports, seed):
    rng = random.Random(seed + 6163)
    stems = bpy.data.materials["Picea abies · Ochre twig and woody sterigmata"]
    immature = cone_skin("Picea abies · Green pistillate cone", "394a30", "7c8752", .66)
    bronzed = cone_skin("Picea abies · Bronzed green cone scales", "514336", "8b7b52", .69)
    materials = (stems, immature, bronzed)
    candidates = [
        guide for guide in records if guide.axis.order == 2 and not guide.axis.root
        and 15.8 < guide.axis.points[-1].z < 28.1 and guide.axis.lengths[-1] > .52
    ]
    rng.shuffle(candidates)
    mesh, detail = MeshData(), MeshData()
    sizes, scale_count = [], 0
    study = None
    witness = min(candidates, key=lambda g: abs(g.axis.points[-1].z - 16.3) -
                  .53*POSE.dot(g.axis.points[-1]))
    for guide in (witness, *(g for g in candidates if g is not witness)):
        if len(sizes) >= 41:
            break
        p, tangent, radius = guide.axis.at(rng.uniform(.78, .974))
        seat = insert_on_wood(p, supports, .0005, required=False)
        if seat is None:
            continue
        down = (-UP + tangent*rng.uniform(-.14, .28)).normalized()
        start = seat + down * (.011 + .69*radius)
        peduncle = Axis.make("Cone peduncle", 4, ((*seat, .0021), (*start, .00145)))
        length = rng.uniform(.108, .153)
        colour = 1 if rng.random() < .83 or guide is witness else 2
        state = rng.getstate()
        tube(mesh, peduncle, 6)
        scale_count += cone_body(mesh, start, down, length, colour, rng)
        if study is None:
            tube(detail, peduncle, 6)
            sample_rng = random.Random()
            sample_rng.setstate(state)
            cone_body(detail, start, down, length, colour, sample_rng)
            study = detail, seat, down, length, materials
        sizes.append(length)
    if not sizes:
        raise RuntimeError("No cone was seated on the spruce crown")
    obj = mesh.object("Reproduction · Pendulous seed cones", materials, receiver)
    obj["cone_count"], obj["cone_scale_count"] = len(sizes), scale_count
    obj["cone_length_range_m"] = (min(sizes), max(sizes))
    return obj, study


def flake_control(obj, controls):
    group = bpy.data.node_groups.new("EVORIA · Lifted outer bark layers", "GeometryNodeTree")
    group.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    group.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    source = node(group, "NodeGroupInput", (-270, 120))
    toggle = node(group, "GeometryNodeSwitch", (0, 130), "Keep explicit undercuts during inspection")
    toggle.input_type = "GEOMETRY"
    toggle.inputs["Switch"].default_value = True
    drive(toggle.inputs["Switch"], controls, FLAKES)
    out = node(group, "NodeGroupOutput", (260, 120))
    group.links.new(source.outputs[0], toggle.inputs["True"])
    group.links.new(toggle.outputs[0], out.inputs[0])
    obj.modifiers.new("Visible flaking layers", "NODES").node_group = group


def inspection(source, asset, body, records, samples, cone, bay):
    scene, rig, fill, left, right = preview_lighting(source, asset, datum_radius=None, forward=(POSE.x, POSE.y))
    neutral = rig.children["Diffuse key"]
    backlight = collection("Canopy backlight", rig)
    macro = collection("Organ lights", rig)
    cameras = collection("Inspection cameras", rig)
    spruce = collection("Shoot study", rig)
    cone_room = collection("Cone study", rig)
    for obj in (samples.wood, samples.needles, samples.spring_wood, samples.spring_needles):
        witness = obj.copy()
        witness.name = "Study · " + obj.name
        spruce.objects.link(witness)
        witness.hide_render = False
    mesh, root, down, length, surfaces = cone
    for i, point in enumerate(mesh.vertices):
        mesh.vertices[i] = point - root
    cone_witness = mesh.object("Study · Pendulous seed cone", surfaces, cone_room)
    cone_witness["evoria_presentation_only"] = True
    for name in ("Canopy · Backlight", "Shoot · Diffuse", "Cone · Diffuse"):
        scene.view_layers.new(name)
    assignments = {
        "Diffuse": (neutral, fill), "Bark · Grazing left": (left, fill),
        "Bark · Grazing right": (right, fill), "Canopy · Backlight": (backlight,),
        "Shoot · Diffuse": (spruce, macro), "Cone · Diffuse": (cone_room, macro),
    }
    for layer in scene.view_layers:
        root_collection = layer.layer_collection.children
        root_collection[bay.name].exclude = True
        root_collection[asset.name].exclude = layer.name.startswith(("Shoot ·", "Cone ·"))
        for part in (neutral, fill, left, right, backlight, macro, spruce, cone_room):
            root_collection[rig.name].children[part.name].exclude = part not in assignments[layer.name]
    outward = radial(SCARS[0][0])
    side = UP.cross(outward)
    height = SCARS[0][1]
    centre, width = along_trunk(records[0].axis, height)
    bvh = BVHTree.FromObject(body, bpy.context.evaluated_depsgraph_get())
    guess = centre + outward*(width + .36)
    aim, _, _, _ = bvh.ray_cast(guess, -outward, .60)
    near, _, _, _ = bvh.ray_cast(guess + side*.10 + UP*.13, -outward, .60)
    if aim is None or near is None:
        raise RuntimeError("The bark inspection cameras missed the trunk")
    as_quad_area(fill, "Bark ambient key", aim, outward*.79 + UP*.36, 5.3, .92)
    as_quad_area(left, "Raking bark from the left", aim, outward*.17 - side*.76 + UP*.15, 13.5, .15, .56)
    as_quad_area(right, "Raking bark from the right", aim, outward*.19 + side*.78 + UP*.21, 14.0, .17, .59)
    under_aim = Vector((.25, .14, 14.4))
    as_quad_area(backlight, "Diffuse return underneath", under_aim, (7,-10,-8), 590, 9.6)
    as_quad_area(backlight, "Backlight through the crown", under_aim, (-8,6,16), 4580, 8.2, 6.0)
    as_quad_area(macro, "Neutral organ key", (.10,0,-.045), (.26,-.32,.42), 8.5, .48)
    as_quad_area(macro, "Neutral organ fill", (.05,.05,-.03), (-.18,.29,-.25), 3.1, .41)
    primary = [g.axis for g in records if g.axis.order == 1 and not g.axis.root and not g.axis.dead
               and 3.1 < g.axis.points[0].z < 5.4 and g.axis.radii[0] > .062]
    limb = max(primary, key=lambda a: POSE.dot(a.points[-1] - a.points[0]))
    joint, tangent, _ = limb.at(.067)
    across = tangent.cross(UP).normalized()
    cone_aim = down * length * .59
    views = (
        (1, "01 · Couronne entière", (37,-45,15.2), (.15,.0,14.7), 52, .015),
        (11, "02 · Couronne latérale", (46,37,15.6), (.15,.0,14.7), 52, .015),
        (21, "03 · Couronne opposée", (-37,45,15.2), (.15,.0,14.7), 52, .015),
        (31, "04 · Autre côté", (-45,-37,15.6), (.15,.0,14.7), 52, .015),
        (41, "05 · Sous les rameaux", (5.0,-9.6,1.59), (.05,.1,12.3), 28, .01),
        (51, "06 · Couronne en plongée", (14.2,16.9,42.0), (.3,.2,15.5), 36, .012),
        (61, "07 · Collet et racines", (1.73,-3.22,1.33), (0,.05,.36), 43, .010),
        (71, "08 · Écailles et ancienne insertion", aim+outward*.348+side*.124+UP*.04, aim, 37, .003),
        (81, "09 · Écailles en géométrie", near+outward*.116-side*.037+UP*.008, near, 26, .0015),
        (91, "10 · Emplanture principale", joint+1.18*across+UP*.26-tangent*.18, joint+.14*tangent, 38, .006),
        (101, "11 · Rameaux et cohortes", (.22,-.56,.30), (.22,0,-.058), 44, .002),
        (111, "12 · Aiguilles et coussinets", (.25,-.11,.05), (.25,0,-.006), 48, .001),
        (121, "13 · Cône pendant", cone_aim + Vector((.091,-.239,.045)), cone_aim, 54, .002),
    )
    for frame_number, label, eye, aim, lens, clip in views:
        camera = review_camera(cameras, label, eye, aim, lens, clip)
        if frame_number < 40:
            camera.data.type = "ORTHO"
            camera.data.ortho_scale = 35.8
        scene.timeline_markers.new(label, frame=frame_number).camera = camera
        if frame_number == 1:
            scene.camera = camera
    scene.frame_end = 127
    scene.frame_set(1)
    bpy.context.window.view_layer = scene.view_layers["Diffuse"]
    for area in bpy.context.window.screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
            area.spaces.active.region_3d.view_camera_zoom = 8


def control_panel(controls, seed):
    for name, value, low, high, hint in (
        (COVER, 1.0, 0.0, 1.0, "Couverture des rameaux par les aiguilles implantées sur leurs coussinets."),
        (BRANCHING, 1.0, 0.0, 1.0, "Quantité de petites ramifications avec leurs propres aiguilles."),
        (VOLUME, 1.0, .26, 1.3, "Ouverture des rameaux autour de leur support, en gardant fixes leurs attaches."),
        (EXTENSION, .64, 0.0, 1.0, "Allongement des pousses de l’année au-delà de leur point d’insertion."),
        (SPRING, .80, 0.0, 1.0, "Part des pousses terminales portant les couleurs fraîches du printemps."),
        (COLOUR, 1.0, 0.0, 1.5, "Intensité de la variation procédurale du pigment dans chaque cohorte."),
        (ROUGHNESS, .43, .24, .81, "Rugosité de la cuticule des aiguilles."),
        (GRAIN, 1.0, 0.0, 1.5, "Grain fin et relief matériel de l’écorce."),
        (SEED_CONTROL, seed, 0, 2147483647, "Distribution des rotations locales des pousses, sans déplacer leurs attaches."),
    ):
        controls[name] = value
        controls.id_properties_ui(name).update(min=low, max=high, description=hint)
    controls[FLAKES] = True
    controls.id_properties_ui(FLAKES).update(description="Affiche les écailles physiques partiellement soulevées.")


def build(output, density, seed):
    if output.exists():
        raise FileExistsError(output)
    start = time.perf_counter()
    records = fit_guides()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    source = bpy.context.scene
    source.name = "Picea abies HD · Authoring"
    source.unit_settings.system = "METRIC"
    source.unit_settings.scale_length = 1.0
    asset = collection(ASSET)
    asset.asset_mark()
    asset.asset_data.description = "Épicéa commun adulte à couronne dense, pousses de printemps et écorce écailleuse en relief."
    trunk = collection("01 · Bole and welded collars", asset)
    roots = collection("02 · Root extensions", asset)
    primary = collection("03 · Primary branches", asset)
    secondary = collection("04 · Secondary branches", asset)
    twigs = collection("05 · Established twig wood", asset)
    needles = collection("06 · Established needles", asset)
    youth = collection("07 · Current-year shoots", asset)
    details = collection("08 · Bark scales and cones", asset)
    guides = collection("Source axes and sockets")
    modules = collection("Source spray modules")
    controls = locator("Anchor_Ground · Z up", (0,0,0), asset)
    controls.empty_display_size = .41
    control_panel(controls, seed)
    guide_objects(records, guides)
    bark = material()
    layers = next(n for n in bark.node_tree.nodes if n.type == "GROUP")
    drive(layers.inputs["Fine surface relief"], controls, GRAIN)
    continuations = {
        0: ("Wood · Terminal leader", trunk), "root": ("Wood · Tapered roots", roots),
        1: ("Wood · Primary continuations", primary), 2: ("Wood · Secondary axes", secondary),
        3: ("Wood · Tertiary ramules", twigs),
    }
    print(f"Guides · {len(records):,} from {DONOR}", flush=True)
    bole = wood_frame(records, trunk, bark, relief=apply_relief, prefix=PREFIX, seed=seed, voxel=.0092,
                      detail_band=(.065,2.52), detail_cuts=2, continuations=continuations)
    scales = lifted_scales(bole, records[0].axis, details, bark, seed, prefix=PREFIX, scar=SCARS[0],
                          width_range=(.012,.052), height_range=(.016,.057), spacing=.033, maximum=570,
                          lift_range=(.0011,.0039), candidates=870)
    flake_control(scales, controls)
    graph = bpy.context.evaluated_depsgraph_get()
    supporting_objects = (bole, *(bpy.data.objects[name] for name, _ in continuations.values() if name in bpy.data.objects))
    supports = tuple(BVHTree.FromObject(obj, graph) for obj in supporting_objects)
    counts, templates = foliage(records, modules, twigs, needles, youth, controls, supports, seed, density)
    cones, isolated = organs(records, details, supports, seed)
    del supports
    print(f"Crown · {counts}", flush=True)
    for obj in asset.all_objects:
        if obj != controls:
            obj.parent = controls
    for name, value in counts.items():
        asset[name] = value
    asset["evoria_asset_id"] = ASSET
    asset["evoria_parent_asset"] = DONOR
    asset["evoria_workflow"] = "MODEL_ONLY"
    asset["taxon"] = "Picea abies (L.) H. Karst."
    asset["season"] = "Printemps avancé à début d’été"
    asset["station"] = "Lisière montagnarde fraîche et drainée, en pleine lumière."
    asset["seed"] = seed
    asset["authored_crown_density"] = density
    asset["ground_origin_m"] = (0.,0.,0.)
    asset["up_axis"] = "Z"
    asset["reference_campaign"] = "EVORIA-ALPES-500-v1 / 05_picea_abies"
    notes = bpy.data.texts.new("README · Picea abies HD")
    notes.write(f"""EVORIA · Arbre 05 · Picea abies (L.) H. Karst.
Collection {ASSET}. Mètres, Z vertical, origine de plantation (0, 0, 0).
{counts['needles']:,} aiguilles isolées réparties sur {counts['shoot_sites']:,} modules instanciés.
{counts['spring_needles']:,} aiguilles printanières au réglage auteur et {counts['prototypes']} prototypes de rameaux.
{scales['attached_scales']} lèvres d’écorce et {cones['cone_count']} cônes pendants.
Sélectionner Anchor_Ground · Z up et ouvrir Propriétés de l’objet > Propriétés personnalisées.
Proportion printanière à zéro donne une couronne estivale. La commande de longueur conserve les attaches.
Le fût et ses emplantures soudées portent l’attribut wood_region. Valeurs −1 pour les racines,
0 pour le fût et 1 ou 2 pour les zones de branche. Les continuations et les guides sont séparés par ordre.
EVORIA_PREVIEW propose les faces 1, 11, 21, 31, la vue inférieure à 41 et la plongée à 51.
Choisir Bark · Grazing left ou right à l’image 71 et le mode Solide à 81. Le détail du rameau requiert
Shoot · Diffuse à 101 et 111. Le cône isolé se vérifie dans Cone · Diffuse à 121.
Références et documentation dans docs/art/trees/picea-hd.
""")
    inspection(source, asset, bole, records, templates[5], isolated, modules)
    print("Inspection scene and cameras configured", flush=True)
    document_placement(asset)
    _, dbh_radius = along_trunk(records[0].axis, 1.30)
    asset["nominal_dbh_m"] = round(2 * dbh_radius, 3)
    if bpy.data.images or bpy.data.libraries:
        raise RuntimeError("The master must contain local procedural materials")
    output.parent.mkdir(exist_ok=True, parents=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    print(json.dumps({**counts, "seconds": time.perf_counter()-start}, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--density", type=float, default=1.14)
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.density <= 0 or not math.isfinite(args.density):
        parser.error("--density must be positive and finite")
    build(args.out, args.density, args.seed)


if __name__ == "__main__":
    main()
