"""Author GEO-081 in metres, bake the solid phase field and round-trip the game FBX.

blender -b --python-exit-code 1 --python build_geo081.py -- REPOSITORY [--render]
Use an isolated repository directory with copied profiles to test regeneration.
"""

import argparse
import json
import math
from pathlib import Path
import sys

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from build_geo077 import (
    CHARTS, SPLIT, Pebble, blend, camera, collection, copy_object, dump, export_fbx,
    flat_quad, light, mesh_object, noise, normalized, quartz_material, render_options,
    ruler, simple_material, smoothstep, soft_min, sphere, verify_fbx, write_png,
)


ATLAS = 2048
PHASE_BOUNDARY_MM = .18


class VeinedPebble(Pebble):
    def __init__(self, index, info, seed):
        self.vein_settings = info
        super().__init__(index, info, seed)
        # Keep the new reference seed and the helper's mesh parameterisation independent.
        import hashlib
        self.seed = int(hashlib.sha256(f"GEO-081:1.0:{seed}:{self.key}".encode()).hexdigest()[:7], 16)

    def outline(self, direction, sculpt=1):
        """Asymmetric rolled body and a gently irregular seating face."""
        nx, ny, nz = np.moveaxis(direction, -1, 0)
        phi = np.arctan2(ny, nx)
        asymmetry = [0.20, 1.88, 3.80][self.index]
        squash = [.89, .93, .93][self.index]
        x, y, z = np.moveaxis(np.sign(direction) * np.abs(direction) ** squash, -1, 0)
        modulation = 1 + .065 * np.cos(3 * phi + asymmetry) * (1 - nz * nz) + .056 * nx * nz
        xx = x * modulation + .114 * nz * ny + .039 * ny
        yy = y * (1 - .213 * nx) * modulation + .066 * nz + .072 * nx * nx
        zz = z * modulation + .118 * nx - .092 * ny + .035 * nx * ny
        bevel = soft_min(zz, .63 - .38 * nx + .33 * ny * ny, .23)
        cut = smoothstep(-.31, .75, nx) * smoothstep(.5, -.60, ny)
        zz += .71 * (bevel - zz) * cut
        for direction_xyz, radius, depth in (
            ((-.18, -.51, .84), .13, .057), ((-.66, .39, .60), .16, .044),
            ((.65, .56, .51), .17, .044), ((.58, -.74, .35), .15, .035),
        ):
            center = normalized(np.array(direction_xyz))
            pocket = np.exp(-np.sum((direction - center) ** 2, axis=-1) / (2 * radius**2))
            amplitude = depth * (.63 + .37 * sculpt)
            zz -= pocket * amplitude * nz
            yy -= pocket * amplitude * ny
        bedding = -.75 + .074 * xx - .042 * yy + .023 * np.sin(3.1 * yy + asymmetry)
        zz = -soft_min(-zz, -bedding, .105)
        return np.stack((xx, yy, zz), axis=-1)

    def sheet(self, y, z):
        """The two walls of the primary quartz sheet, before rounding the host."""
        settings = self.vein_settings
        z = z - .018
        phase = .72 * self.index
        a = 69 * y + 34 * z + phase
        b = 168 * y - 128 * z + .7 + phase
        c = 780 * y + 617 * z + phase
        center = (settings["slope_y"] * y + settings["slope_z"] * z
                  + .00440 * np.sin(a) + .00167 * np.sin(b) + .00019 * np.sin(c))
        dy = settings["slope_y"] + .3036 * np.cos(a) + .28056 * np.cos(b) + .1482 * np.cos(c)
        dz = settings["slope_z"] + .1496 * np.cos(a) - .21376 * np.cos(b) + .11723 * np.cos(c)
        projection = np.sqrt(1 + dy * dy + dz * dz)
        wave = np.sin(75 * y - 61 * z + phase - .4) * .78 + .22 * np.sin(220 * y + 112 * z + phase)
        opening = (settings["vein_base_mm"] + settings["vein_amplitude_mm"] * wave) * .001
        return center, opening, projection

    def branch_sheet(self, y, z, center):
        # The apophysis shares one root and tapers inside the clast.
        progress = (y + .14 * (z - .019) + .009) / .028
        run = np.clip(progress, 0, 1)
        offset = .0108 * run**.86 + .00055 * np.sin(run * math.pi + 119 * (z - .011)) * run
        thickness = .00133 * (1 - .84 * run)
        return center + offset, thickness, progress

    def signed_distance(self, p):
        x, y, z = np.moveaxis(p, -1, 0)
        center, width, projection = self.sheet(y, z)
        distance = np.abs(x - center) / projection - width * .5
        if self.vein_settings["branch"]:
            branch, opening, progress = self.branch_sheet(y, z, center)
            branch_distance = np.maximum(np.abs(x - branch) / projection - opening * .5,
                                         np.maximum(-progress, progress - 1) * .021)
            distance = np.minimum(distance, branch_distance)
        return distance


def crystal_cells(positions, seed):
    """Jittered mineral domains in metres, with cell-to-cell colour."""
    deform = np.stack([noise(positions, 172, seed + s) - .5 for s in (3, 26, 61)], axis=-1)
    irregular = np.stack([noise(positions, 590, seed + s) - .5 for s in (17, 47, 74)], axis=-1)
    xyz = (positions + deform * .0031 + irregular * .00068) / .00326
    cell = np.floor(xyz)
    first, second = np.full(xyz.shape[:-1], 9.), np.full(xyz.shape[:-1], 10.)
    grain = np.zeros_like(first)
    variation = np.zeros_like(first)
    directions = np.array([43.47, 131.82, 71.18])
    for ix in (-1, 0, 1):
        for iy in (-1, 0, 1):
            for iz in (-1, 0, 1):
                key = (cell + [ix, iy, iz]) @ directions + (seed % 307) * .529
                offsets = np.stack([np.mod(np.sin(key * a + b) * 43758.5453, 1)
                                    for a, b in ((1.03, .4), (.97, 3.8), (1.11, 5.2))], axis=-1)
                delta = (cell + [ix, iy, iz] + .17 + .66 * offsets) - xyz
                distance = np.sum(delta**2, axis=-1)
                replaces = distance < first
                second = np.where(replaces, first, np.minimum(second, distance))
                first = np.minimum(first, distance)
                grain = np.where(replaces, np.mod(np.sin(key * .911 + .61) * 19341.91, 1), grain)
                variation = np.where(replaces, offsets[..., 1], variation)
    return grain, variation, second - first


def surface_fields(pebble, positions, antialias_m):
    grain, variation, edge = crystal_cells(positions, pebble.seed)
    seed = pebble.seed % 10000
    small = noise(positions, 1910, seed + 4)
    broad = noise(positions, 106, seed + 53)
    weather = noise(positions * [1, 1.75, .86], 246, seed + 8)
    micro_intergrowth = noise(positions * [1.32, .91, 1.21], 780, seed + 38)
    glints = noise(positions * [1.87, .87, 2.14], 610, seed + 82)
    mica = (grain < .191) * smoothstep(.34, .70, glints) * smoothstep(.014, .135, edge)
    smoky = ((grain >= .147) & (grain < .455)) | ((edge < .088) & (small > .63))
    feldspar = .58 * variation + .42 * micro_intergrowth
    color_host = blend([.285, .266, .226], [.501, .474, .417], feldspar)
    color_host = blend(color_host, [.156, .160, .158], smoky * (.37 + .31 * micro_intergrowth))
    color_host = blend(color_host, [.050, .047, .043], mica * (.94 - .17 * broad))
    color_host = blend(color_host, [.351, .316, .258], .28 * smoothstep(.41, .80, weather))
    mix_edges = (1 - smoothstep(.016, .172, edge)) * .39
    mottling = blend([.229, .216, .193], [.407, .374, .320], broad)
    color_host = blend(color_host, mottling, mix_edges)
    color_host *= (.77 + .26 * small + .17 * micro_intergrowth + .11 * broad)[..., None]

    distance = pebble.signed_distance(positions)
    transition = np.maximum(PHASE_BOUNDARY_MM * .001, antialias_m)
    phase = smoothstep(transition * .5, -transition * .5, distance)
    rind = (1 - smoothstep(.00024, .00120, distance)) * smoothstep(.35, .68, weather)
    color_host = blend(color_host, [.289, .211, .143], rind * .36)
    clouds = noise(positions * [.71, 1.25, 1], 540, seed + 70)
    quartz = blend([.589, .546, .465], [.810, .796, .727], .27 + .65 * clouds)
    quartz *= (.954 + .083 * small)[..., None]
    inclusions = smoothstep(.56, .82, noise(positions * [1.12, .91, 1.60], 1250, seed + 19))
    quartz = blend(quartz, [.381, .347, .290], inclusions * (.12 + .25 * rind))
    rough_host = .713 + .093 * weather - .05 * mica + .028 * edge
    rough_quartz = .583 + .069 * clouds + .040 * small
    # Only the microtexture changes phase. The rolled profile shares a single surface.
    host_height = (.05 * (variation - .5) + .075 * (small - .5)
                   + .046 * (smoothstep(.012, .29, edge) - .5)) * .001
    quartz_height = (.062 * (clouds - .5) + .055 * (small - .5)) * .001
    height = host_height + (quartz_height - host_height) * phase
    ao = .98 - .13 * (1 - smoothstep(.013, .26, edge)) * (1 - phase)
    return (blend(color_host, quartz, phase), rough_host + (rough_quartz - rough_host) * phase,
            height, ao, phase)


def chart_sample(pebble, lower, u, v, radius):
    angle = 2 * np.arctan(np.hypot(u, v) / radius
                          * math.tan((math.pi - SPLIT if lower else SPLIT) * .5))
    theta = math.pi - angle if lower else angle
    phi = np.arctan2(-v if lower else v, u)
    return pebble.point(sphere(theta, phi))


def bake(pebbles, masters, runtime):
    base = np.full((ATLAS, ATLAS, 3), .315, dtype=np.float32)
    normal = np.empty_like(base)
    normal[:] = (.5, .5, 1)
    rough = np.full(base.shape[:2], .73, dtype=np.float32)
    height = np.zeros_like(rough)
    ao = np.full_like(rough, .98)
    phase = np.zeros_like(rough)
    for pebble in pebbles:
        for lower, (cx, cy, radius) in enumerate(CHARTS):
            cx, cy = ((cx + pebble.index % 2) / 2, (cy + pebble.index // 2) / 2)
            radius *= .5
            padding = 22 / ATLAS
            area = tuple(slice(math.floor((coord - radius - padding) * ATLAS),
                               math.ceil((coord + radius + padding) * ATLAS)) for coord in (cy, cx))
            yy, xx = np.mgrid[area[0], area[1]]
            u, v = (xx + .5) / ATLAS - cx, (yy + .5) / ATLAS - cy
            keep = np.hypot(u, v) <= radius + padding
            p = chart_sample(pebble, lower, u, v, radius)
            step_u = np.gradient(p, axis=1)
            step_v = np.gradient(p, axis=0)
            footprint = np.maximum(np.linalg.norm(step_u, axis=-1), np.linalg.norm(step_v, axis=-1))
            c, r, h, a, band = surface_fields(pebble, p, footprint * 1.25)
            t = normalized(step_u)
            n = normalized(np.cross(step_u, step_v))
            b = normalized(np.cross(n, t))
            h_v, h_u = np.gradient(h)
            slope_u = -h_u / np.maximum(1e-8, np.linalg.norm(step_u, axis=-1))
            slope_v = -(h_v + slope_u * np.sum(step_v * t, axis=-1)) / np.maximum(1e-8, np.sum(step_v * b, axis=-1))
            turb = normalized(np.stack((slope_u, slope_v, np.ones_like(h_u)), axis=-1))
            base[area][keep], rough[area][keep], height[area][keep] = c[keep], r[keep], h[keep]
            ao[area][keep], phase[area][keep], normal[area][keep] = a[keep], band[keep], .5 + .5 * turb[keep]
        print(f"GEO-081 atlas {pebble.key}", flush=True)

    for name, image, is_srgb, depth in (
        ("BaseColor", base, True, 8), ("Normal", normal, False, 8), ("Roughness", rough, False, 8),
        ("AO", ao, False, 8), ("MicroHeight", .5 + height / .00036, False, 16), ("VeinPhase", phase, False, 8),
    ):
        write_png(masters / f"Clasts_{name}.png", image, srgb=is_srgb, depth=depth)
    write_png(runtime / "T_GEO081_VeinedClasts_BaseColor.png", base, srgb=True)
    write_png(runtime / "T_GEO081_VeinedClasts_Normal.png", normal)
    packed = np.stack((np.zeros_like(ao), ao, np.zeros_like(ao), 1 - rough), axis=-1)
    write_png(runtime / "T_GEO081_VeinedClasts_Mask.png", packed)
    return phase


def sheet_mesh(pebble, col, fill, *, branch=False):
    """A closed, editable tool volume. Faces follow the same walls as the atlas."""
    columns, rows = (25, 49) if branch else (85, 68)
    z = np.linspace(-.016, .055, rows)
    if branch:
        u, z = np.meshgrid(np.linspace(0, 1, columns), z)
        y = -.009 - .14 * (z - .019) + u * .028
    else:
        y, z = np.meshgrid(np.linspace(-.041, .041, columns), z)
    center, thickness, factor = pebble.sheet(y, z)
    if branch:
        center, thickness, _ = pebble.branch_sheet(y, z, center)
    half = .5 * thickness * factor
    vertices = np.concatenate([np.stack((center - half, y, z), axis=-1).reshape(-1, 3),
                               np.stack((center + half, y, z), axis=-1).reshape(-1, 3)])
    layer = rows * columns
    faces = []
    for row in range(rows - 1):
        for column in range(columns - 1):
            a = row * columns + column
            quad = (a, a + 1, a + 1 + columns, a + columns)
            faces.append(tuple(reversed(quad)))
            faces.append(tuple(i + layer for i in quad))
    border = list(range(columns))
    border += [i * columns + columns - 1 for i in range(1, rows)]
    border += [layer - 1 - i for i in range(1, columns)]
    border += [i * columns for i in range(rows - 2, 0, -1)]
    for a, b in zip(border, border[1:] + border[:1]):
        faces.append((a, b, b + layer, a + layer))
    suffix = "Apophysis" if branch else "MainSheet"
    return mesh_object(f"{pebble.key}_{suffix}_BeforeAbrasion", vertices.tolist(), faces, col, fill, smooth=False)


def cut_polygon(vertices, faces, axis, depth):
    points = []
    for face in vertices[faces]:
        for a, b in zip(face, np.roll(face, -1, axis=0)):
            if (a[axis] > depth) != (b[axis] > depth):
                points.append(a + (b - a) * (depth - a[axis]) / (b[axis] - a[axis]))
    coordinates = [i for i in range(3) if i != axis]
    poly = np.unique(np.round(np.array(points)[:, coordinates], 9), axis=0)
    offset = poly - poly.mean(axis=0)
    return poly[np.argsort(np.arctan2(offset[:, 1], offset[:, 0]))]


def interiors(u, v, poly):
    covered = np.zeros(u.shape, dtype=bool)
    for a, b in zip(poly, np.roll(poly, -1, axis=0)):
        if a[1] == b[1]:
            continue
        cross = a[0] + (b[0] - a[0]) * (v - a[1]) / (b[1] - a[1])
        covered ^= ((a[1] > v) != (b[1] > v)) & (u < cross)
    return covered


def section_views(pebble, vertices, faces, evidence, col):
    summaries = []
    for key, axis, depth, bounds in (
        ("Z16mm", 2, .016, [-.046, .046, -.033, .033]),
        ("Y0mm", 1, 0., [-.046, .046, -.006, .042]),
        ("Y8mm", 1, .008, [-.046, .046, -.006, .042]),
    ):
        poly = cut_polygon(vertices, faces, axis, depth)
        nx, ny = 920, round(920 * (bounds[3] - bounds[2]) / (bounds[1] - bounds[0]))
        x, w = np.meshgrid(np.linspace(bounds[0], bounds[1], nx), np.linspace(bounds[2], bounds[3], ny))
        cut = np.full_like(x, depth)
        sample = np.stack((x, w, cut) if axis == 2 else (x, cut, w), axis=-1)
        mask = interiors(x, w, poly)
        pixels = np.ones_like(sample)
        pixels[mask] = surface_fields(pebble, sample[mask], .00013)[0]
        if pebble.index == 0 and key == "Z16mm":
            host = (np.abs(x) < .043) & (np.abs(w) < .030)
            comparison = np.ones_like(sample)
            comparison[host] = surface_fields(pebble, sample[host], .00013)[0]
            write_png(evidence / "Section_Oblique_Unabraded.png", comparison, srgb=True)
        path = evidence / f"Section_{pebble.key}_{key}.png"
        write_png(path, pixels, srgb=True)
        coords = np.insert(poly, axis, depth, axis=1)
        uv = ((poly[:, 0] - bounds[0]) / (bounds[1] - bounds[0]),
              (poly[:, 1] - bounds[2]) / (bounds[3] - bounds[2]))
        mat = simple_material(f"{pebble.key} {key} internal section", (.6,.54,.43), .8)
        tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(str(path), check_existing=True)
        mat.node_tree.links.new(tex.outputs["Color"], mat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"])
        obj = mesh_object(f"{pebble.key}_Section_{key}", coords.tolist(),
                          [tuple(range(len(poly)))], col, mat, [np.stack(uv, axis=-1)], smooth=False)
        obj["plane_in_object_m"] = depth
        summaries.append({
            "part": pebble.key, "image": path.name, "axis": "z" if axis == 2 else "y",
            "depth_m": depth, "bounds_m": bounds, "pixels": [nx, ny],
            "quartz_foreground_fraction": float(np.mean(pebble.signed_distance(sample[mask]) < 0)),
        })
    return summaries


def bilinear(im, uv):
    point = np.asarray(uv) * im.shape[0] - .5
    i, j = np.floor(point).astype(int)
    a, b = point - [i, j]
    return float((1-a)*(1-b)*im[j,i] + a*(1-b)*im[j,i+1] + (1-a)*b*im[j+1,i] + a*b*im[j+1,i+1])


def audit_volume(pebble, high, atlas_phase):
    vertices, faces, _ = high
    widths = []
    for z in np.linspace(.005, pebble.mm[2]*.001 - .006, 7):
        poly = cut_polygon(vertices, faces, 2, float(z))
        for y in np.linspace(-.017, .017, 13):
            center, width, factor = pebble.sheet(y, z)
            half_x = width * factor / 2
            probe = np.array([center-half_x, center+half_x])
            if np.all(interiors(probe, np.full_like(probe, y), poly)):
                widths.append(float((probe[1] - probe[0]) * 1000 / factor))
    if not widths or min(widths) < 2 or max(widths) > 6:
        raise ValueError(f"{pebble.key} width {min(widths, default=0)} to {max(widths, default=0)}")
    angles = np.linspace(0, math.tau, 1440, endpoint=False)
    sample = pebble.point(sphere(np.full_like(angles, SPLIT), angles))
    top = np.array([bilinear(atlas_phase, pebble.uv(SPLIT, a, False)) for a in angles])
    bottom = np.array([bilinear(atlas_phase, pebble.uv(SPLIT, a, True)) for a in angles])
    full_bands = (pebble.signed_distance(sample) < -.00045)
    if np.count_nonzero(full_bands) < 10 or np.quantile(np.abs(top[full_bands] - bottom[full_bands]), .95) > .16:
        raise ValueError(f"{pebble.key}: seam agreement failed")
    return {
        "variant": pebble.key, "normal_width_min_mm": min(widths), "normal_width_max_mm": max(widths),
        "normal_width_samples": len(widths), "uv_seam_samples": len(angles),
        "seam_core_atlas_samples": int(np.count_nonzero(full_bands)),
        "seam_core_difference_p95": float(np.quantile(np.abs(top[full_bands] - bottom[full_bands]), .95)),
        "seam_class_agreement_fraction": float(np.mean((top > .5) == (bottom > .5))),
    }


def setup_studio(high, low, dry):
    scene = bpy.data.scenes.new("GEO-081 White Studio")
    bpy.context.window.scene = scene
    render_options(scene)
    scene.cycles.samples = 32
    scene.render.resolution_x, scene.render.resolution_y = 1500, 1000
    stage = collection(scene, "STUDIO")
    ruler_collection = collection(scene, "STUDIO_SCALE")
    matte = simple_material("White matte plate", (.93,.93,.93), .94)
    ink = simple_material("Millimetre ruler", (.022,.024,.024), .9)
    plate = flat_quad("White matte plate", stage, (0,0,-.00015), (3,3), matte)
    ruler(ruler_collection, -.039, -.035, matte, ink)
    grip = bpy.data.objects.new("Inspection azimuth", None)
    stage.objects.link(grip)
    hero = copy_object(high[0], "Studio specimen", stage, (0,0,0))
    hero.parent = grip
    variants = [copy_object(o, "Studio " + o.name, stage, (dx, 0, 0))
                for o, dx in zip(high, (-.103, 0, .103))]
    for obj, turn in zip(variants, (.05, -.13, .19)):
        obj.rotation_euler.z = turn
        obj.hide_render = True
        obj.hide_set(True)
    wire = copy_object(low, "Studio game wire", stage, (0,0,0))
    wire.parent = grip
    clay = simple_material("Neutral gray clay", (.27,.27,.27), .88)
    clay.use_fake_user = True
    topo = simple_material("Triangulated LOD0", (.42,.42,.42), .84)
    shader = topo.node_tree.nodes.get("Principled BSDF")
    edges = topo.node_tree.nodes.new("ShaderNodeWireframe")
    edges.use_pixel_size = True
    edges.inputs["Size"].default_value = 1.15
    mix = topo.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (.42,.42,.42,1)
    mix.inputs[2].default_value = (.046,.051,.056,1)
    topo.node_tree.links.new(edges.outputs[0], mix.inputs[0])
    topo.node_tree.links.new(mix.outputs[0], shader.inputs["Base Color"])
    wire.material_slots[0].link = "OBJECT"
    wire.material_slots[0].material = topo
    wire.hide_render = True
    wire.hide_set(True)
    ruler_collection.hide_render = True
    for obj in ruler_collection.objects:
        obj.hide_set(True)
    hero.material_slots[0].link = "OBJECT"
    key = light(stage, "Diffuse key", (-.24,-.18,.40), 1.03, .46, (0,0,.01))
    fill = light(stage, "Diffuse fill", (.25,.16,.29), .328, .41, (0,0,.01))
    skimmer = light(stage, "Raking key", (-.30,-.10,.066), .493, .141, (0,0,.015))
    skimmer.hide_render = True
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = .73
    cameras = {
        "oblique": camera(stage, "Diffuse three quarter", (.115,-.25,.185), (0,0,.014), .136),
        "top": camera(stage, "XY with ruler", (0,-.010,.42), (0,-.01,0), .120),
        "front": camera(stage, "XZ profile", (0,-.4,.022), (0,0,.020), .111),
        "side": camera(stage, "YZ profile", (.42,0,.022), (0,0,.019), .101),
        "support": camera(stage, "Underside inspection", (.04,-.11,-.27), (0,0,.014), .117),
        "macro": camera(stage, "Metric vein closeup", (.086,-.27,.254), (0,-.006,.010), .117),
        "variants": camera(stage, "Equal magnification", (.02,-.52,.38), (0,0,.014), .323),
    }
    scene.camera = cameras["oblique"]

    def configure(view, yaw=0, mode="dry", ruler_on=False, grazing=False):
        scene.camera = cameras[view]
        grip.rotation_euler.z = math.radians(yaw)
        wire.hide_render = mode != "wire"
        hero.hide_render = mode == "wire" or view == "variants"
        for variant in variants:
            variant.hide_render = view != "variants"
        hero.material_slots[0].material = clay if mode == "clay" else dry
        dry.node_tree.nodes["Wetness (laboratory 0–1)"].outputs[0].default_value = float(mode == "wet")
        ruler_collection.hide_render = not ruler_on
        plate.hide_render = view == "support"
        key.hide_render, fill.hide_render, skimmer.hide_render = grazing, grazing, not grazing
        scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = .58 if grazing else .73

    configure("oblique")
    return scene, configure, cameras


def render_proofs(studio, configure, cameras, evidence):
    bpy.context.window.scene = studio
    try:
        cycles = bpy.context.preferences.addons["cycles"].preferences
        cycles.compute_device_type = "OPTIX"
        cycles.refresh_devices()
        for device in cycles.devices:
            device.use = device.type == "OPTIX"
        if any(device.use for device in cycles.devices):
            studio.cycles.device = "GPU"
    except (AttributeError, RuntimeError, TypeError):
        pass
    cases = [
        ("01_Studio_Dry", "oblique", {}),
        ("02_Profile_Top", "top", {"ruler_on": True}),
        ("03_Profile_Front", "front", {}),
        ("04_Profile_Side", "side", {}),
        ("05_Support", "support", {}),
        ("06_Macro_Ruler", "macro", {"ruler_on": True, "yaw": 17}),
        ("07_Clay", "oblique", {"mode": "clay"}),
        ("08_Wireframe", "oblique", {"mode": "wire"}),
        ("09_Variants", "variants", {}),
        ("10_Studio_Wet", "oblique", {"mode": "wet"}),
        ("11_Raking_Dry", "oblique", {"grazing": True}),
        ("12_Raking_Wet", "oblique", {"grazing": True, "mode": "wet"}),
    ]
    cases += [(f"Orbit_{a:03}", "oblique", {"yaw": a}) for a in range(45, 360, 45)]
    metadata = {}
    for filename, view, args in cases:
        full = not filename.startswith("Orbit")
        studio.render.resolution_percentage = 100 if full else 58
        configure(view, **args)
        studio.render.filepath = str(evidence / (filename + ".png"))
        bpy.ops.render.render(write_still=True)
        cam = cameras[view]
        factor = studio.render.resolution_percentage / 100
        metadata[filename] = {
            "camera": cam.name, "position_m": list(cam.location), "rotation_rad": list(cam.rotation_euler),
            "ortho_width_m": cam.data.ortho_scale, "resolution": [int(factor*1500), int(factor*1000)],
            "exposure_ev": 0, "transform": "Standard", "notes": args,
        }
    dump(evidence / "StudioCameras.json", metadata)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--blend-output", type=Path, help="Chemin de travail du fichier Blender")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    root = args.root
    source = root / "ArtSource/Geology/GEO-081"
    output = args.blend_output
    if output is None:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from evoria_asset_output import rebuild_output
        output = rebuild_output("Rocks", root, source / "GEO081_QuartzVeinedPebble.blend")
    elif output.exists():
        parser.error("--blend-output doit désigner un fichier neuf.")
    game = root / "Assets/_Project/Environment/Geology/RiverStones/GEO081"
    proofs = root / "docs/art/geology/GEO-081"
    control = json.loads((source / "ProductionSettings.json").read_text(encoding="utf-8"))
    pebbles = [VeinedPebble(i, info, control["seed"]) for i, info in enumerate(control["variants"])]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    author = bpy.context.scene
    author.name = "GEO-081 Metric Source"
    author.unit_settings.system = "METRIC"
    author.unit_settings.length_unit = "MILLIMETERS"
    sculpt = collection(author, "GEO_EDITS")
    construction = collection(author, "GEO_VEIN_BEFORE_ABRASION")
    inside = collection(author, "GEO_VEIN_CLIPPED")
    section_col = collection(author, "GEO_SECTIONS")
    game_col = collection(author, "GEO_EXPORT")
    phase = bake(pebbles, source / "Bakes", game / "Textures")
    dry = quartz_material("GEO-081 Granite and milky quartz", source / "Bakes", 0)
    dry.diffuse_color = (.38,.35,.30,1)
    fill = simple_material("Vein volume quartz", (.78,.73,.60), .62)
    hi_meshes, export, audits, sections = [], [], [], []
    for pebble in pebbles:
        high = pebble.mesh(104, (44,24), 1)
        hero = mesh_object(f"GEO081_{pebble.key}_Sculpt", high[0].tolist(), high[1].tolist(),
                           sculpt, dry, high[2])
        hero["axes_abc_mm"] = pebble.mm.tolist()
        hero["host"] = "GEO-001"
        hero["vein"] = "GEO-059"
        hi_meshes.append(hero)
        for lod in control["lod"]:
            mesh = pebble.mesh(lod["segments"], lod["rings"], .65)
            obj = mesh_object(f"GEO081_{pebble.key}_LOD{lod['level']}", mesh[0].tolist(), mesh[1].tolist(),
                              game_col, dry, mesh[2])
            export.append(obj)
        sheet = sheet_mesh(pebble, construction, fill)
        clipped = copy_object(sheet, f"{pebble.key}_Quartz_Inside_Worn_Host", inside, (0,0,0))
        if pebble.vein_settings["branch"]:
            branch = sheet_mesh(pebble, construction, fill, branch=True)
            merge = clipped.modifiers.new("Join short branch to main sheet", "BOOLEAN")
            merge.operation, merge.object = "UNION", branch
        trim = clipped.modifiers.new("Clip in rolled host", "BOOLEAN")
        trim.operation, trim.object = "INTERSECT", hero
        audits.append(audit_volume(pebble, high, phase))
        if pebble.index < 2:
            sections.extend(section_views(pebble, high[0], high[1], proofs / "Sections", section_col))

    bpy.context.view_layer.update()
    name = "SM_GEO081_QuartzVeinedPebbles.fbx"
    target = game / "Models" / name
    inventory = verify_fbx(target, export_fbx(target, export), author)
    # Evaluate all three boolean cuts while they are still visible.
    bpy.context.view_layer.update()
    volume_checks = []
    for obj in inside.objects:
        evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        count = len(evaluated.data.polygons)
        if count < 10:
            raise ValueError(f"Empty clipped quartz volume {obj.name}")
        volume_checks.append({"object":obj.name,"clipped_faces":count})
    dump(source / "VeinAudit.json", {
        "phase_antialias_min_mm": PHASE_BOUNDARY_MM, "audits": audits, "sections": sections,
        "evaluated_quartz_volumes": volume_checks,
        "phase_script": "shared x(y,z) sheet and same distance field for atlas and sections",
    })
    dump(source / "ExportInventory.json", {
        "blender":bpy.app.version_string, "preset":"1 metre; -Z forward and Y up; tangents; selected meshes",
        "source":name, "meshes":inventory,
    })
    for obj in export:
        obj.hide_set(True)
    for col in (inside, construction, section_col):
        col.hide_render = True
        col.hide_viewport = True
    for index, obj in enumerate(hi_meshes):
        obj.location = (.108 * index, 0, 0)
        # The matching editable tool and section meshes retain the object datum.
        variant_name = pebbles[index].key
        for col in (inside, construction, section_col):
            for tool in col.objects:
                if tool.name.startswith(variant_name + "_"):
                    tool.location.x = obj.location.x

    stage, configure, cameras = setup_studio(hi_meshes, export[0], dry)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"
                area.spaces.active.clip_start = .001
    bpy.data.orphans_purge(do_recursive=True)
    bpy.ops.file.pack_all()
    bpy.context.preferences.filepaths.save_version = 0
    output.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    if args.render:
        render_proofs(stage, configure, cameras, proofs / "Studio")


if __name__ == "__main__":
    main()
