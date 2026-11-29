"""Review the same tree axes with local root-foot adaptations on three substrates."""

import json

import bpy
from mathutils import Vector

from banyan_architecture import scaffold
from banyan_habitats import trunk_bvh
from banyan_production import collection, inspect_footings
from banyan_review import camera, create_review, render, review_material
from banyan_rig import Rig
from banyan_wood import collar_source


def terrain_cases(profile, args):
    args.renders.mkdir(parents=True, exist_ok=True)
    all_sites = []
    for site in ("level", "slope", "laterite"):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        nodes = scaffold(profile, site)
        levels = {1: [n for n in nodes.values() if n.kind in ("stem", "limb")]}
        levels.update({i: [] for i in range(2, 6)})
        main, set_ = collection("ROOT_MODULES"), collection("REVIEW")
        rig = Rig(profile, nodes, levels)
        bark = review_material("Wood clay", (.45, .36, .27))
        wood, _, _ = collar_source(nodes, rig, {"bark": bark}, main, voxel=.046, transfer=False)
        scene = create_review(set_, site, blockout=False)
        scene.render.engine = 'BLENDER_WORKBENCH'
        scene.display.shading.color_type = 'MATERIAL'
        scene.display.shading.show_shadows = True
        scene.display.shading.show_cavity = True
        soil = scene.objects[f"Review_{site}"]
        soil.data.materials[0].diffuse_color = (.30, .14, .065, 1) if site == 'laterite' else (.31, .265, .19, 1)
        check = inspect_footings(nodes, site)
        fused = trunk_bvh(wood)
        ground_bvh = trunk_bvh(soil)
        for label, contact in check["pillar_contacts"].items():
            p = nodes[label].axis.points[-1]
            at, _, _, _ = ground_bvh.ray_cast(p + Vector((0, 0, 1.5)), Vector((0, 0, -1)), 3.)
            if at is None or at.z - p.z < .34:
                raise ValueError(f"{site} missing actual ground contact at {label}")
            contact["mesh_burial_m"] = at.z - p.z
            near, _, _, distance = fused.find_nearest(p + Vector((0, 0, .64)))
            if near is None or distance > .65:
                raise ValueError(f"{site} missing the fused prop at {label}")
        all_sites.append(check)
        camera(set_, f"placement-{site}", ((8.6, -13.1, 2.13), (0, 0, 3.2), 32, False))
        render(args.renders, [f"placement-{site}"], args.width, args.height, args.samples, "daylight")
    (args.renders / "SiteContacts.json").write_text(json.dumps(all_sites, indent=2) + "\n", encoding="utf-8")
