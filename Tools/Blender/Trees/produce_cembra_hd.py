"""Build the dense Pinus cembra HD master from the existing EVORIA growth guides."""

import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path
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
from cembra_hd_bark import SCARS, PREFIX, bark_material, bole_relief, lifted_scales
from cembra_hd_crown import foliage, needle_material
from larch_growth import LarchMesh, along_trunk, radial, sweep
from larch_hd_bark import coordinates, curved_axis_coordinates, organ_material, set_attribute, smooth, value_noise
from larch_production import locator
from larch_review import collection
from oak_geometry import Axis, UP, apply, create_guides
from produce_larch_hd import analytic_world, as_quad_area, orient_normals, review_camera


ASSET = "EVORIA_Pinus_Cembra_HD"
DONOR = "TREE_SWISS_STONE_PINE_HERO_01"
GUIDE_TEXT = DONOR + " · Living tree · Guide graph"
VOXEL = .0067
SEED = 200762


@dataclass(frozen=True)
class Guide:
    axis: Axis
    parent: int | None
    seat: float
    family: int


def source_guides(guide_text=GUIDE_TEXT, *, root_reentries=None):
    raw = json.loads(bpy.data.texts[guide_text].as_string())
    if root_reentries is None:
        root_reentries = {"Root_02_Y1": .006, "Root_06_Y1": -.024} if guide_text == GUIDE_TEXT else {}
    guides = []
    for i, record in enumerate(raw):
        assert i == record["path"]
        controls = record["control_xyz_radius_m"]
        reentry = root_reentries.get(record["name"])
        if reentry is not None:
            controls[1][2] = reentry
        axis = Axis.make(record["name"], record["order"], controls,
                         root=record["root"], dead=record["dead"], phase=(i * .61803398875) % 1)
        guides.append(Guide(axis, record["parent"], record["seat"], record["family"]))
    return guides


def portion(axis, start, end, entrance=1.0, exit=1.0):
    intervals = min(90, max(5, math.ceil((end-start) * axis.lengths[-1] / .20)))
    guide = []
    for i in range(intervals + 1):
        t = i / intervals
        point, _, radius = axis.at(start + (end-start) * t)
        bias = 1 + (entrance-1) * (1-t)**5 + (exit-1) * t**8
        guide.append((*point, radius * bias))
    return Axis.make(axis.name, axis.order, guide, root=axis.root, dead=axis.dead, phase=axis.phase)


def refine_bark_viewing_height(mesh, band=(.065, 2.93), cuts=1):
    """Increase sampling where players can put the camera against the bark."""
    bm = bmesh.new()
    try:
        bm.from_mesh(mesh)
        region = [edge for edge in bm.edges if all(band[0] <= vert.co.z <= band[1] for vert in edge.verts)]
        bmesh.ops.subdivide_edges(bm, edges=region, cuts=cuts, use_grid_fill=True)
        bm.to_mesh(mesh)
    finally:
        bm.free()
    mesh.update()


def wood_frame(records, wood, bark, *, relief=bole_relief, prefix=PREFIX, seed=SEED,
               voxel=VOXEL, detail_band=(.065, 2.93), detail_cuts=1, continuations=None):
    thick = LarchMesh()
    targets = continuations or {"all": ("Wood · supple continuations and twig axes", wood)}
    fine = {key: LarchMesh() for key in targets}
    welded = {}
    covered = []
    ranges = {key: [] for key in targets}
    for i, record in enumerate(records):
        axis = record.axis
        threshold = .013 if axis.root or axis.order == 0 else .0156 if axis.order == 1 else .018
        end = 0.0
        if i == 0 or (welded.get(record.parent, 0.0) > record.seat and axis.radii[0] > threshold * 1.24):
            ordinary = max((distance for distance, radius in zip(axis.lengths, axis.radii, strict=True)
                            if radius >= threshold), default=0.0) / axis.lengths[-1]
            end = 1.0 if axis.dead else max(0.0, ordinary - .004)
            if axis.order >= 3 and not axis.root:
                end = 0.0
        if end > .085:
            piece = portion(axis, 0, end, exit=.68 if end < .993 else 1.0)
            sides = 94 if i == 0 else 31 if axis.root or axis.order == 1 else 18
            broken = min(.029, axis.radii[-1] * .96) if axis.dead else 0
            sweep(thick, piece, sides, .028 if i == 0 else .036, tip_fracture=broken)
            welded[i] = end
            if i:
                covered.append(piece)
        if end < .993:
            start = max(0.0, end - min(.22, .102 / axis.lengths[-1]))
            piece = portion(axis, start, 1, entrance=.72)
            key = "all" if "all" in targets else "root" if axis.root else axis.order
            mesh = fine[key]
            base = len(mesh.vertices)
            sweep(mesh, piece, 17 if i == 0 or axis.root or axis.order == 1 else 10 if axis.order == 2 else 7,
                  .042 if axis.order < 3 else .054)
            ranges[key].append((base, len(mesh.vertices), piece))
    body = thick.object("Bole · fused roots and mature branch collars", [bark], wood)
    source_mesh = body.data
    del thick
    bpy.context.view_layer.objects.active = body
    body.data.remesh_voxel_size = voxel
    body.data.use_remesh_fix_poles = True
    bpy.ops.object.voxel_remesh()
    if source_mesh != body.data and source_mesh.users == 0:
        bpy.data.meshes.remove(source_mesh)
    relax = body.modifiers.new("Relax welded grain seats", "SMOOTH")
    relax.factor, relax.iterations = .53, 5
    apply(body, relax)
    refine_bark_viewing_height(body.data, detail_band, detail_cuts)
    discarded = orient_normals(body.data, clean_union=True)
    smooth_faces = np.ones(len(body.data.polygons), dtype=np.bool_)
    body.data.polygons.foreach_set("use_smooth", smooth_faces)
    body["voxel_m"] = voxel
    body["close_bark_subdivision_band_m"] = detail_band
    body["fragment_vertices_removed"] = discarded
    for key, value in (("primary", 1), ("secondary", 2)):
        body[f"welded_{key}"] = sum(not piece.root and not piece.dead and piece.order == value for piece in covered)
    body["welded_root_axes"] = sum(piece.root for piece in covered)
    print(f"Connected wood · {len(body.data.vertices):,} vertices · {len(covered):,} axes joined · {discarded:,} specks removed",
          flush=True)
    group = relief(body, records[0].axis, covered, seed)
    for key, (name, owner) in targets.items():
        mesh = fine.pop(key)
        if ranges[key]:
            branchwork = mesh.object(name, [bark], owner)
            branch_relief(branchwork, ranges[key], group, prefix=prefix, seed=seed)
    return body


def branch_relief(obj, ranges, group, *, prefix=PREFIX, seed=SEED):
    mesh = obj.data
    xyz = coordinates(mesh)
    fibres = xyz.copy()
    age = np.empty(len(xyz), dtype=np.float32)
    fissure = age.copy()
    relief = age.copy()
    for i, (start, end, rail) in enumerate(ranges):
        places, radii = curved_axis_coordinates(xyz[start:end], rail)
        x, y, d = places.T
        phi = np.arctan2(y, x) * 9 / math.tau
        fret = value_noise(phi, d * 13.5, 9, seed + i)
        activity = min(.92 if rail.root else .72, rail.radii[0] * (8.1 if rail.root else 6.7))
        maturity = .13 + activity * (1 - smooth(.16, .91, d / rail.lengths[-1]))
        crest = (fret - .50) * maturity * np.minimum(.0090, radii * .119)
        fibres[start:end] = places + np.array(rail.points[0])
        age[start:end], fissure[start:end], relief[start:end] = maturity, (1 - smooth(.19, .58, fret)) * maturity, crest
    for key, values in (("age", age), ("fissure", fissure), ("primary_m", relief)):
        set_attribute(mesh, f"{prefix}_{key}", values)
    set_attribute(mesh, f"{prefix}_fibre_m", fibres, "FLOAT_VECTOR")
    obj.modifiers.new("Calibre-scaled branch grain", "NODES").node_group = group


def materials():
    bark = bark_material()
    twig = organ_material("Pinus cembra · Russet young bark", "534232", "937457", .71)
    bud = organ_material("Pinus cembra · Bud and first-year sheath", "66503c", "ac8a65", .68)
    older = needle_material("Pinus cembra · Established needles", "1a3b22", "386f42", "689745", "7f9c8b")
    new = needle_material("Pinus cembra · Current-year needles", "395e25", "5d9438", "96b94f", "a6ba7c")
    purple = organ_material("Pinus cembra · Developing violet cones", "423849", "89859d", .62)
    muted = organ_material("Pinus cembra · Blushed blue-grey cones", "484b5d", "8f929d", .65)
    brown = organ_material("Pinus cembra · Brown seed cones", "5a432f", "927657", .72)
    return bark, (twig, older, new, bud), (twig, purple, muted, brown)


def preview_lighting(source, asset, *, datum_radius=16.0, forward=(.68, -.75)):
    scene = configure_preview(source, profile="PREVIEW_VEGETATION", collection=asset, forward=forward,
                              viewport_profile="QUALITY_PREVIEW", exposure=-.32)
    analytic_world(scene)
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.render.resolution_x = scene.render.resolution_y = 1440
    rig = bpy.data.collections["EVORIA_PREVIEW_LIGHTING"]
    diffuse = collection("Diffuse key", rig)
    for lamp in list(rig.objects):
        lamp.data.energy *= .71
        diffuse.objects.link(lamp)
        rig.objects.unlink(lamp)
    left = collection("Grazing left", rig)
    right = collection("Grazing right", rig)
    fill = collection("Macro fill", rig)
    if datum_radius is not None:
        datum = collection("Planting datum · preview only", rig)
        datum["evoria_presentation_only"] = True
        create_ground(datum, Vector(), datum_radius * .002, datum_radius)
        floor = bpy.data.objects["EVORIA Preview · Ground"].data.materials[0]
        floor.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.26, .255, .235, 1)
    default = scene.view_layers[0]
    default.name = "Diffuse"
    layers = (default, scene.view_layers.new("Bark · Grazing left"), scene.view_layers.new("Bark · Grazing right"))
    for layer, active in zip(layers, (diffuse, left, right), strict=True):
        branch = layer.layer_collection.children[rig.name]
        for item in (diffuse, left, right):
            branch.children[item.name].exclude = active != item
        for child in (bpy.data.collections["Source spray modules"], bpy.data.collections["Source axes and sockets"]):
            layer.layer_collection.children[child.name].exclude = True
    return scene, rig, fill, left, right


def preview_scene(source, asset, body, records, sprig, cone):
    scene, rig, fill, left, right = preview_lighting(source, asset)
    default = scene.view_layers["Diffuse"]
    leader = records[0].axis
    direction = radial(SCARS[0][0])
    tangent = UP.cross(direction)
    center, radius = along_trunk(leader, SCARS[0][1])
    approximate = center + direction * radius
    tree = BVHTree.FromObject(body, bpy.context.evaluated_depsgraph_get())
    def surface_at(position):
        hit, _, _, _ = tree.ray_cast(position + direction * .27, -direction, .50)
        return hit if hit is not None else position
    surface = surface_at(approximate)
    bark_macro = surface_at(approximate + tangent * .050 - UP * .027)
    as_quad_area(fill, "Trunk fill", surface, direction * 1.33 + UP * .44, 5.2, 1.1)
    as_quad_area(left, "Raking light left", surface, direction * .17 - tangent * .92 + UP * .17, 18.0, .13, .57)
    as_quad_area(right, "Raking light right", surface, direction * .17 + tangent * .92 + UP * .17, 18.0, .13, .57)
    cameras = collection("Inspection cameras", rig)
    cameras["evoria_presentation_only"] = True
    outer = Vector((.59, -.80, 0))
    bough = min((record.axis for record in records if record.axis.order == 1 and not record.axis.root and not record.axis.dead),
                key=lambda axis: abs(axis.points[0].z - 3.75) - .27 * axis.points[-1].dot(outer))
    joint, axis, _ = bough.at(.065)
    side = axis.cross(UP).normalized()
    twig, twig_tangent = sprig
    twig_out = Vector((twig.x, twig.y, 0)).normalized()
    cone_out = Vector((cone.x, cone.y, 0)).normalized()
    poses = (
        (1, "01 · Entire tree", (18.3, -23.5, 9.25), (.11, -.03, 7.72), 53, .01),
        (11, "02 · Opposite silhouette", (-21.2, 21.3, 10.1), (.15, 0, 7.70), 54, .01),
        (16, "03 · Crown from below", (8.1, -12.9, 2.2), (.42, 0, 8.29), 40, .01),
        (21, "04 · Root flare", (2.32, -3.50, 1.03), (0, 0, .42), 42, .01),
        (31, "05 · Bark and scar", surface + direction * .390 + tangent * .144 + UP * .067, surface, 40, .006),
        (41, "06 · Bark at six centimetres", bark_macro + direction * .059 + tangent * .024 + UP * .009,
         bark_macro, 24, .0015),
        (51, "07 · Structural branch junction", joint + side * .67 + UP * .22 - axis * .13, joint + axis * .12, 39, .008),
        (61, "08 · Five-needle fascicles", twig + twig_out * .38 + UP * .13, twig + twig_tangent * .018, 50, .004),
        (71, "09 · Closed cones and recent growth", cone + cone_out * .49 + UP * .17, cone, 52, .006),
    )
    for frame, name, eye, aim, lens, clip in poses:
        cam = review_camera(cameras, name, eye, aim, lens, clip)
        scene.timeline_markers.new(name, frame=frame).camera = cam
        if frame == 1:
            scene.camera = cam
    scene.frame_end = 80
    scene.frame_set(1)
    bpy.context.window.view_layer = default
    for area in bpy.context.window.screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
            area.spaces.active.region_3d.view_camera_zoom = 9


def build(output, density):
    start = time.perf_counter()
    guides = source_guides()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    source = bpy.context.scene
    source.name = "Pinus cembra HD · Authoring"
    source.unit_settings.system = "METRIC"
    source.unit_settings.scale_length = 1.
    asset = collection(ASSET)
    asset.asset_mark()
    asset.asset_data.description = "Adult Swiss stone pine with a full evergreen crown, true five-needle fascicles and procedural bark."
    wood = collection("01 · Bole, roots and woody axes", asset)
    crown = collection("02 · Living fascicles", asset)
    cones = collection("03 · Closed cones", asset)
    guide_collection = collection("Source axes and sockets")
    modules = collection("Source spray modules")
    anchor = locator("Anchor_Ground · Z up", (0, 0, 0), asset)
    anchor.empty_display_size = .23
    guide_paths = collection("Anatomical guide curves", guide_collection)
    create_guides([record.axis for record in guides], guide_paths)
    for record in guides:
        axis = record.axis
        if axis.root and axis.order == 1:
            locator(f"Anchor_{axis.name}", axis.at(.26)[0], guide_collection)
    for record in [g for g in guides if g.axis.order == 1 and not g.axis.dead and not g.axis.root][0:35:9]:
        locator(f"Anchor_{record.axis.name}", record.axis.at(.08)[0], guide_collection)
    guide_collection.hide_render = guide_collection.hide_viewport = True

    bark, crown_materials, cone_materials = materials()
    print(f"Guides · {len(guides):,} from {DONOR}", flush=True)
    body = wood_frame(guides, wood, bark)
    lips = lifted_scales(body, guides[0].axis, wood, bark, SEED)
    metrics, twig, cone = foliage(guides, modules, crown, cones, crown_materials, cone_materials, SEED, density)
    print(f"Crown · {metrics}", flush=True)
    for obj in asset.all_objects:
        if obj != anchor:
            obj.parent = anchor
    for key, value in metrics.items():
        asset[key] = value
    asset["evoria_asset_id"] = ASSET
    asset["evoria_parent_asset"] = DONOR
    asset["evoria_workflow"] = "MODEL_ONLY"
    asset["taxon"] = "Pinus cembra L."
    asset["season"] = "late spring / summer · evergreen"
    asset["ground_origin_m"] = (0., 0., 0.)
    asset["up_axis"] = "Z"
    asset["seed"] = SEED
    asset["nominal_leader_height_m"] = 15.0
    asset["nominal_dbh_m"] = .63
    asset["needles_per_fascicle"] = 5
    asset["density_multiplier"] = density
    asset["station"] = "Mélézin-arolière subalpine ouverte, sol drainé, collet au niveau du terrain"
    asset["reference_campaign"] = "EVORIA-ALPES-500-v1 / 02_pinus_cembra"
    notes = bpy.data.texts.new("README · Pinus cembra HD")
    notes.write(f"""EVORIA · Test 02 · Pinus cembra L.
Arolle adulte vigoureux, vert de fin de printemps et d’été. Collection {ASSET}.
Profil {DONOR}, graine {SEED}. Mètres, Z vertical, pivot de plantation (0, 0, 0).
{metrics['needles']} aiguilles en volume réparties dans {metrics['fascicles']} faisceaux de cinq.
{metrics['sprays']} pousses instanciées depuis {metrics['prototypes']} prototypes. {metrics['cone_count']} cônes fermés.
Fût et racines latérales soudés. {lips['attached_scales']} lèvres d’écorce en géométrie.
Les amplitudes du relief en mètres se règlent dans Geometry Nodes.
Dans l’aperçu, les images 31 et 41 rapprochent le fût. Les images 61 et 71 ciblent les organes.
Les deux rasantes partagent le cadrage et l’exposition. Les axes et modules sont dans la scène d’auteur.
Fiche botanique et observations dans docs/art/trees/cembra-hd/ANALYSE_REFERENCES.md.
""")
    preview_scene(source, asset, body, guides, twig, cone)
    if bpy.data.images or bpy.data.libraries:
        raise ValueError("Une dépendance externe subsiste dans le maître.")
    if output.exists():
        raise FileExistsError(output)
    output.parent.mkdir(exist_ok=True, parents=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    print(json.dumps({**metrics, "seconds": time.perf_counter() - start}, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--density", type=float, default=1.05)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.density <= 0 or not math.isfinite(args.density):
        parser.error("--density must be a positive finite multiplier")
    build(args.output.resolve(), args.density)


if __name__ == "__main__":
    main()
