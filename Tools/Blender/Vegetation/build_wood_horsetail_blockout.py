"""Build, inspect and render EVORIA's editable Equisetum sylvaticum study."""

import argparse
import hashlib
import json
import math
import random
import sys
from itertools import product
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Quaternion, Vector


ASSET = "FLORA_WOOD_HORSETAIL_BLOCKOUT_01"
TAXON = "flora-equisetum-sylvaticum"
SEED = 423008
WETNESS = 0.72
DRYNESS = 0.16
FOREST = "01 Sterile colony"
FERTILE = "02 Fertile axis"
WHORL = "03 Diagnostic whorl"
BRANCH = "04 Diagnostic branch"
SOIL = "05 Rhizome section"
GROUND_MAPS = Path(__file__).resolve().parents[3] / "Assets/_Project/Environment/Trees/Textures"
REVIEW_WHORL = 7
UP = Vector((0, 0, 1))


def random_for(label):
    key = hashlib.sha256(f"{SEED}/{label}".encode()).digest()[:8]
    return random.Random(int.from_bytes(key, "big"))


def collection(parent, name):
    group = bpy.data.collections.new(name)
    parent.children.link(group)
    return group


def obj(group, name, data=None, parent=None, location=(0, 0, 0)):
    item = bpy.data.objects.new(name, data)
    group.objects.link(item)
    item.parent = parent
    item.location = location
    return item


def empty(group, name, parent=None, location=(0, 0, 0), size=0.0035):
    item = obj(group, name, parent=parent, location=location)
    item.empty_display_type = "PLAIN_AXES"
    item.empty_display_size = size
    return item


def mesh(group, name, vertices, faces, materials=(), parent=None, location=(0, 0, 0)):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.update()
    for material in materials:
        data.materials.append(material)
    return obj(group, name, data, parent, location)


def orient(item, tangent):
    item.rotation_mode = "QUATERNION"
    item.rotation_quaternion = UP.rotation_difference(tangent.normalized())


def linear(hex_code):
    rgb = [int(hex_code[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x+0.055)/1.055)**2.4 for x in rgb)


def surface(name, bright, dark, control=None, roughness=(0.6, 0.34), scale=185, specular=0.32):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*linear(bright), 1)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Roughness"].default_value = roughness[0]
    bsdf.inputs["Specular IOR Level"].default_value = specular
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 2.0
    coord = nodes.new("ShaderNodeTexCoord")
    links.new(coord.outputs["Object"], noise.inputs["Vector"])
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.15
    ramp.color_ramp.elements[0].color = (*linear(dark), 1)
    ramp.color_ramp.elements[1].position = 0.85
    ramp.color_ramp.elements[1].color = (*linear(bright), 1)
    links.new(noise.outputs["Fac"], ramp.inputs[0])
    links.new(ramp.outputs[0], bsdf.inputs["Base Color"])
    if control is None:
        return mat

    wet = nodes.new("ShaderNodeValue")
    wet.name = "Surface wetness"
    wet.label = "Forest control 0 to 1"
    wet.outputs[0].default_value = WETNESS
    driver = wet.outputs[0].driver_add("default_value").driver
    driver.type = "AVERAGE"
    variable = driver.variables.new()
    variable.name = "wetness"
    variable.type = "SINGLE_PROP"
    variable.targets[0].id = control
    variable.targets[0].data_path = '["wetness"]'

    response = nodes.new("ShaderNodeMapRange")
    response.name = "Wet roughness"
    response.inputs["To Min"].default_value = roughness[0]
    response.inputs["To Max"].default_value = roughness[1]
    links.new(wet.outputs[0], response.inputs["Value"])
    links.new(response.outputs[0], bsdf.inputs["Roughness"])
    tint = nodes.new("ShaderNodeMixRGB")
    tint.blend_type = "MULTIPLY"
    tint.inputs[2].default_value = (0.76, 0.81, 0.79, 1)
    links.new(wet.outputs[0], tint.inputs[0])
    links.new(ramp.outputs[0], tint.inputs[1])
    links.new(tint.outputs[0], bsdf.inputs["Base Color"])
    return mat


def materials(control):
    palette = {
        "stem": ("768a34", "485b22"),
        "early": ("ac8052", "78533a"),
        "prim": ("7f9a38", "52712e"),
        "prim_alt": ("90a344", "5c7934"),
        "sec": ("8da84a", "5d7e33"),
        "sec_alt": ("829f46", "4b6f2a"),
        "sheath": ("8a8547", "665638"),
        "paper": ("ba945f", "8b654b"),
        "lobe": ("85634a", "4d3123"),
        "paper_lobe": ("9b6b4e", "603b29"),
        "cone": ("987258", "584331"),
        "cone_edge": ("b58a64", "745134"),
        "spent": ("765b45", "3a2b21"),
        "rhizome": ("644832", "39291f"),
        "root": ("9a6f4d", "60442f"),
    }
    result = {
        key: surface(f"Botany / {key}", *pair, control=control,
                     roughness=(0.57, 0.27) if key in {"stem", "prim", "prim_alt", "sec", "sec_alt"}
                     else (0.72, 0.44))
        for key, pair in palette.items()
    }
    result["peat"] = surface("Stage / organic soil", "94714e", "674630", control, (0.91, 0.66), 52, 0.22)
    result["humus"] = surface("Stage / humus layer", "6b4e34", "382c21", control, (0.92, 0.73), 68, 0.21)
    result["ground"] = surface("Stage / Mud Forest", "5e4733", "2a231b", control, (0.96, 0.58), 38, 0.22)
    forest_ground_maps(result["ground"])
    return result


def forest_ground_maps(mat):
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    tint = next(node for node in nodes if node.type == "MIX_RGB")
    uv = nodes.new("ShaderNodeTexCoord")
    image = nodes.new("ShaderNodeTexImage")
    image.image = bpy.data.images.load(str(GROUND_MAPS / "T_Lab_Ground_BaseColor.jpg"), check_existing=True)
    image.image.pack()
    links.new(uv.outputs["UV"], image.inputs["Vector"])
    links.new(image.outputs["Color"], tint.inputs[1])
    normal = nodes.new("ShaderNodeTexImage")
    normal.image = bpy.data.images.load(str(GROUND_MAPS / "T_Lab_Ground_Normal.png"), check_existing=True)
    normal.image.colorspace_settings.name = "Non-Color"
    normal.image.pack()
    normal_map = nodes.new("ShaderNodeNormalMap")
    normal_map.inputs["Strength"].default_value = 0.56
    links.new(uv.outputs["UV"], normal.inputs["Vector"])
    links.new(normal.outputs["Color"], normal_map.inputs["Color"])
    links.new(normal_map.outputs[0], bsdf.inputs["Normal"])


def line_data(name, material, radius, profile=None):
    data = bpy.data.curves.new(name, "CURVE")
    data.dimensions = "3D"
    data.twist_mode = "MINIMUM"
    data.resolution_u = 10
    data.bevel_depth = radius
    data.bevel_resolution = 2
    if profile is not None:
        data.bevel_mode = "OBJECT"
        data.bevel_object = profile
    data.use_fill_caps = True
    data.materials.append(material)
    return data


def tangent(points, idx):
    return (points[min(idx+1, len(points)-1)] - points[max(0, idx-1)]).normalized()


def spline(data, points, radii):
    samples = [Vector(p) for p in points]
    curve = data.splines.new("BEZIER")
    curve.bezier_points.add(len(samples)-1)
    for idx, (handle, point, radius) in enumerate(zip(curve.bezier_points, samples, radii)):
        direction = tangent(samples, idx)
        before = (point - samples[max(0, idx-1)]).length
        after = (samples[min(len(samples)-1, idx+1)] - point).length
        handle.handle_left_type = handle.handle_right_type = "FREE"
        handle.co = point
        handle.handle_left = point - direction * ((before or after)/3)
        handle.handle_right = point + direction * ((after or before)/3)
        handle.radius = radius
    return curve


def line(group, name, points, radii, material, radius, parent=None, location=(0, 0, 0), profile=None):
    data = line_data(name, material, radius, profile)
    spline(data, points, radii)
    return obj(group, name, data, parent, location)


def hook(curve, control, point_index):
    modifier = curve.modifiers.new(control.name, "HOOK")
    modifier.object = control
    modifier.vertex_indices_set([point_index * 3 + j for j in range(3)])
    modifier.matrix_inverse = control.matrix_basis.inverted() @ curve.matrix_basis
    modifier.falloff_type = "NONE"
    return modifier


def rib_profile(group, name, radius, ribs):
    data = bpy.data.curves.new(name, "CURVE")
    data.dimensions = "2D"
    data.fill_mode = "NONE"
    contour = data.splines.new("POLY")
    sides = ribs * 4
    contour.points.add(sides-1)
    for idx, point in enumerate(contour.points):
        theta = idx * math.tau / sides
        r = radius * (0.935 + 0.065 * math.cos(theta * ribs))
        point.co = (r * math.cos(theta), r * math.sin(theta), 0, 1)
    contour.use_cyclic_u = True
    item = obj(group, name, data)
    item.hide_render = True
    item.hide_viewport = True
    return item


def sheath(group, name, node, radius, length, lobes, phase, base, tip):
    verts, faces = [], []
    sides = lobes * 12
    for band, (height, flare) in enumerate(((0, 0.92), (0.28, 1.19), (0.59, 1.3),
                                            (1.0, 1.39), (0.97, 1.27), (0.48, 1.02), (0.05, 0.92))):
        for k in range(sides):
            a = phase + math.tau * k / sides
            waviness = 0.057 * math.cos(lobes * (a-phase))
            lobe = ((1 + math.cos(lobes * (a-phase))) / 2) ** 0.85
            z = length * (height - (1-lobe)*0.38) if band in {3, 4} else length * height
            r = radius * (flare + waviness)
            verts.append((r * math.cos(a), r * math.sin(a), z))
    for band in range(6):
        for k in range(sides):
            nxt = (k+1) % sides
            first = band*sides
            faces.append((first+k, first+nxt, first+sides+nxt, first+sides+k))
    item = mesh(group, name, verts, faces, (base, tip), node)
    item["lobe_count"] = lobes
    for poly in item.data.polygons:
        poly.material_index = int(poly.index//sides in {2, 3, 4})
        poly.use_smooth = True
    return item


def cone(group, name, node, length, breadth, palette, spent):
    main = palette["spent" if spent else "cone"]
    cap = palette["cone" if spent else "cone_edge"]
    r = breadth/2
    outline = (0.38, 0.68, 0.88, 1, 0.98, 0.91, 0.75, 0.51, 0.17)
    core = line(group, f"{name} Core", [(0, 0, length*i/(len(outline)-1)) for i in range(len(outline))],
                [value*0.86 for value in outline], main, r, node)
    core["organ"] = "strobilus"
    core["length_m"] = length
    verts, faces = [], []
    rows, radial_count = 12, 11
    for row in range(rows):
        t = (row+0.44)/rows
        level = t * (len(outline)-1)
        idx = int(level)
        frac = level - idx
        radius = r * ((1-frac)*outline[idx] + frac*outline[idx+1])
        for k in range(radial_count):
            azimuth = math.tau * (k+row*0.5) / radial_count
            radial = Vector((math.cos(azimuth), math.sin(azimuth), 0))
            around = Vector((-radial.y, radial.x, 0))
            center = radial*radius + UP*(t*length)
            start = len(verts)
            for shell in (0.0, -r*0.15):
                for index in range(6):
                    angle = math.tau*index/6 + math.pi/6
                    edge = around*math.cos(angle)*radius*0.32 + UP*math.sin(angle)*length/rows*0.64
                    verts.append(center + radial*shell + edge)
            faces.append(tuple(start+j for j in range(6)))
            for index in range(6):
                nxt = (index+1)%6
                faces.append((start+index, start+index+6, start+nxt+6, start+nxt))
    shields = mesh(group, f"{name} Shields", verts, faces, (main, cap), node)
    for poly in shields.data.polygons:
        poly.material_index = int(poly.index % 7 == 0)
    return core


def branch(whorl, key, node, azimuth, length, rise, fall, palette, branch_index):
    rng = random_for(key)
    group = collection(whorl, f"{key} / Branch subtree")
    ray = empty(group, f"{key} / Ray", node, size=0.0023)
    ray.rotation_mode = "QUATERNION"
    ray.rotation_quaternion = Quaternion(UP, azimuth)
    up_in_ray = (node.rotation_quaternion @ ray.rotation_quaternion).inverted() @ UP
    start = Vector((0.0007, 0, 0.001))
    spread = rng.uniform(-0.18, 0.18)
    fractions = (0.0, 0.25, 0.46, 0.66, 0.82, 1.0)
    points = [start + Vector((length*t, length*spread*t*t, length*(rise*t-(rise+fall)*t*t*t)))
              for t in fractions]
    mat = palette["prim" if branch_index % 3 else "prim_alt"]
    radius = max(0.00037, min(0.00083, 0.00032 + length*0.0033))
    rail = line(group, f"{key} / Primary", points, (1.0, 0.86, 0.68, 0.50, 0.33, 0.08), mat, radius, ray)
    rail["organ"] = "primary_branch"
    rail["primary_radius_m"] = radius
    rail["nominal_reach_m"] = length
    if length < 0.032:
        return rail

    for index, t in enumerate(fractions[1:-1], start=1):
        if index == 4 and length < 0.076:
            continue
        y = Vector((-tangent(points, index).y, tangent(points, index).x, 0)).normalized()
        forward = tangent(points, index)
        joint = empty(group, f"{key}.{index} / Secondary socket", ray, points[index], size=0.00135)
        hook(rail, joint, index)
        collar = line(group, f"{key}.{index} / Branch sheath", [forward*s for s in (-0.00018, 0.00045, 0.0013)],
                      (0.97, 1.26, 0.30), palette["sheath"], radius*(1.05-t*0.67), joint)
        collar["organ"] = "branch_sheath"

        spray = line_data(f"{key}.{index} / Secondary curves", palette["sec" if (branch_index+index) % 3
                                                                        else "sec_alt"], radius*0.57)
        drops = []
        for side in (-1, 1):
            size = length * (0.30 - 0.15*t) * rng.uniform(0.68, 1.25)
            heading = (forward*(0.59 + 0.27*t) + y*(side*rng.uniform(0.52, 0.93))).normalized()
            down = rng.uniform(0.24, 0.90)
            rise_rate = 0.18 - heading.dot(up_in_ray)
            points_secondary = [heading*(size*u) + up_in_ray*size*(rise_rate*u - (0.18+down)*u*u)
                                for u in (0, 0.31, 0.63, 1)]
            spline(spray, points_secondary, (1.0, 0.76, 0.48, 0.10))
            drops.append(-points_secondary[-1].dot(up_in_ray))
            if length > 0.102 and index in {1, 2} and side == (-1 if branch_index%3 else 1):
                foot = points_secondary[1]
                direction = (heading*0.68 + y*(-side)*0.56).normalized()
                sprig = [foot+size*v*(direction-up_in_ray*direction.dot(up_in_ray)) - up_in_ray*size*0.61*v*v
                         for v in (0, 0.34, 0.63)]
                spline(spray, sprig, (0.63, 0.42, 0.06))
        sprays = obj(group, f"{key}.{index} / Secondary curves", spray, joint)
        sprays["organ"] = "secondary_cluster"
        sprays["secondary_count"] = len(drops)
        sprays["measured_tip_drop_m"] = drops
    return rail


def make_axis(group, label, pivot, height, width, lean, palette, profile, fertile=None):
    rng = random_for("F01" if fertile else label)
    growth = (0, 0.061, 0.133, 0.215, 0.309, 0.417, 0.524, 0.626, 0.721, 0.807, 0.878, 0.935, 0.974, 1)
    if fertile:
        growth = (0, 0.127, 0.271, 0.435, 0.60, 0.752, 0.873, 0.951, 1)
    points = [Vector((lean[0]*t*t+rng.uniform(-0.003, 0.003)*t, lean[1]*t*t+rng.uniform(-0.004, 0.004)*t,
                      height*t)) for t in growth]
    radii = [1.0 - 0.42*t for t in growth]
    if not fertile:
        radii[-2:] = [0.34, 0.07]
    axis = line(group, f"{label} / Master axis", points, [width/0.004*r for r in radii],
                palette["early" if fertile == "early" else "stem"], 0.002, pivot, profile=profile)
    axis["organ"] = "master_axis"
    axis["diameter_at_ground_m"] = width
    axis["taxon_id"] = TAXON
    axis["stable_id"] = label
    stem_nodes = []
    for index, (t, point) in enumerate(zip(growth, points)):
        node_group = collection(group, f"{label} / Node {index:02d}")
        node = empty(node_group, f"{label}.N{index:02d} / Joint", pivot, point)
        orient(node, tangent(points, index))
        node["organ"] = "stem_node"
        node["t"] = t
        hook(axis, node, index)
        stem_nodes.append((node_group, node))
        radius = width/2*radii[index]
        if 0 < index < len(growth)-1:
            lobe_count = rng.choice((3, 4, 4, 5))
            base, top = ("paper", "paper_lobe") if fertile == "early" else ("sheath", "lobe")
            sheath(node_group, f"{label}.N{index:02d} / Fused leaf sheath", node, radius,
                   radius*rng.uniform(3.4, 4.6), lobe_count, rng.uniform(0, math.tau), palette[base], palette[top])

        reach = 0
        if fertile == "late" and 2 <= index <= 6:
            reach = (0.060, 0.098, 0.102, 0.083, 0.046)[index-2]
        if not fertile and 2 <= index <= 12:
            reach = (0.29, 0.57, 0.82, 0.96, 1.0, 0.95, 0.84, 0.68, 0.50, 0.32, 0.16)[index-2]
            reach *= (0.164 * (height/0.463)**0.79)
        if reach:
            branches = rng.randint(9, 12) if reach > 0.068 else rng.randint(6, 9)
            if label == "S01" and index == REVIEW_WHORL:
                branches = 11
            spin = rng.uniform(0, math.tau)
            for ray in range(branches):
                direction = spin + math.tau*(ray+rng.uniform(-0.18, 0.18))/branches
                ray_reach = reach*rng.uniform(0.76, 1.18) * (1 + 0.12*math.sin(direction+index*0.43))
                branch(node_group, f"{label}.N{index:02d}.R{ray+1:02d}", node, direction, ray_reach,
                       rng.uniform(0.27, 0.54), rng.uniform(0.10, 0.38), palette, ray)
            node["primary_branch_count"] = branches
    if fertile:
        apex = stem_nodes[-1][1]
        cone(stem_nodes[-1][0], f"{label} / Apical strobilus", apex,
             0.024 if fertile == "early" else 0.011, 0.009 if fertile == "early" else 0.0050,
             palette, spent=fertile == "late")
    return axis, stem_nodes


def rhizome(group, group_root, sockets, palette):
    rng = random_for("F01 rhizome" if len(sockets) == 1 else group.name)
    sites = [Vector((pivot.location.x, pivot.location.y, -depth)) for pivot, depth in sockets]
    first = sites[0]
    main_pts = [first + Vector((-0.088, -0.018, -0.008)), first]
    for site in sites[1:]:
        midpoint = (main_pts[-1]+site)/2 + Vector((0.012, 0.017, -0.017))
        main_pts.extend((midpoint, site))
    main_pts.append(sites[-1] + Vector((0.074, 0.046, -0.024)))
    main = line(group, f"{group.name} / Creeping rhizome", main_pts, [0.84] + [1]*(len(main_pts)-2) + [0.37],
                palette["rhizome"], 0.0031, group_root)
    main["organ"] = "rhizome"
    roots = line_data(f"{group.name} / Absorbing roots", palette["root"], 0.00063)
    for index, point in enumerate(main_pts[1:-1]):
        sleeve_dir = tangent(main_pts, index+1)
        collar = line(group, f"{group.name} / Rhizome node {index+1:02d}",
                      [point+sleeve_dir*s for s in (-0.0021, -0.0005, 0.0015, 0.0029)],
                      (0.82, 1, 0.98, 0.68), palette["rhizome"], 0.00374, group_root)
        collar["organ"] = "rhizome_node"
        if index % 2 == 0:
            target = point + Vector((rng.uniform(-0.075, 0.06), rng.uniform(0.046, 0.091), -0.033))
            lateral = line(group, f"{group.name} / Rhizome lateral {index+1:02d}",
                           [point, point.lerp(target, 0.46)+Vector((0.008, 0, -0.005)), target],
                           (0.94, 0.75, 0.19), palette["rhizome"], 0.0025, group_root)
            lateral["organ"] = "rhizome_lateral"
        for _ in range(rng.randint(3, 6)):
            end = point + Vector((rng.uniform(-0.049, 0.044), rng.uniform(-0.030, 0.042), -rng.uniform(0.022, 0.086)))
            mid = point.lerp(end, 0.34) + Vector((rng.uniform(-0.008, 0.008), -0.003, 0))
            spline(roots, (point, mid, mid.lerp(end, 0.54), end), (1.0, 0.77, 0.43, 0.07))
    root_object = obj(group, f"{group.name} / Absorbing roots", roots, group_root)
    root_object["organ"] = "roots"
    for index, ((pivot, depth), site) in enumerate(zip(sockets, sites), start=1):
        bridge = line(group, f"{group.name} / Subsoil connection {index:02d}",
                      ((0, 0, -depth), (-0.003, 0.006, -depth*0.74), (0.001, 0.002, -depth*0.31), (0, 0, 0)),
                      (1.0, 0.95, 0.85, 0.72), palette["rhizome"], 0.00295, pivot)
        bridge["organ"] = "emergence"
        bridge["Rhizome junction in support coordinates"] = tuple(site)
    return main


def configure_scene(scene, name, ambient, background):
    scene.name = name
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.unit_settings.length_unit = "METERS"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 40
    scene.cycles.use_denoising = True
    scene.cycles.adaptive_threshold = 0.024
    scene.cycles.max_bounces = 5
    scene.cycles.seed = SEED
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.film_transparent = False
    scene.view_settings.view_transform = "AgX"
    scene["taxon"] = TAXON
    scene["seed"] = SEED
    world = bpy.data.worlds.new(f"{name} / World")
    world.use_nodes = True
    nodes, links = world.node_tree.nodes, world.node_tree.links
    lighting = nodes.get("Background")
    lighting.inputs["Color"].default_value = (*linear(ambient), 1)
    lighting.inputs["Strength"].default_value = 0.33
    camera_bg = nodes.new("ShaderNodeBackground")
    camera_bg.inputs["Color"].default_value = (*linear(background), 1)
    camera_bg.inputs["Strength"].default_value = 1.38
    ray = nodes.new("ShaderNodeLightPath")
    mix = nodes.new("ShaderNodeMixShader")
    links.new(ray.outputs["Is Camera Ray"], mix.inputs[0])
    links.new(lighting.outputs[0], mix.inputs[1])
    links.new(camera_bg.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], nodes.get("World Output").inputs[0])
    scene.world = world


def camera(group, name, position, target, size, ortho=None):
    optics = bpy.data.cameras.new(name)
    optics.clip_start = 0.002
    optics.clip_end = 20
    optics.lens = 53
    if ortho is not None:
        optics.type = "ORTHO"
        optics.ortho_scale = ortho
    item = obj(group, name, optics, location=position)
    item.rotation_euler = (Vector(target)-item.location).to_track_quat("-Z", "Y").to_euler()
    item["resolution"] = size
    item["target_m"] = target
    return item


def set_camera(scene, cam):
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = cam["resolution"]
    scene.render.resolution_percentage = 100


def area(group, name, position, target, power, size, color):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = power
    data.shape = "DISK"
    data.size = size
    data.color = color
    light = obj(group, name, data, location=position)
    light.rotation_euler = (Vector(target)-light.location).to_track_quat("-Z", "Y").to_euler()


def studio(group, subject, reach=1.0):
    target = Vector(subject)
    for name, offset, energy, size, tint in (
        ("Cool canopy", (-0.47, -0.54, 0.66), 8.6, 0.62, (0.94, 0.97, 1.0)),
        ("Warm rim", (0.39, 0.51, 0.43), 4.2, 0.54, (1.0, 0.93, 0.78)),
        ("Front bounce", (0.44, -0.48, 0.12), 2.5, 0.5, (1.0, 0.97, 0.90)),
    ):
        area(group, f"{group.name} / {name}", target + reach*Vector(offset), target, energy*reach**2, size*reach, tint)


def flat_ground(group, name, material, radius, elevation, repeat=None):
    item = mesh(group, name, [(-radius,-radius,elevation), (radius,-radius,elevation),
                             (radius,radius,elevation), (-radius,radius,elevation)], [(0,1,2,3)], (material,))
    if repeat is not None:
        uv = item.data.uv_layers.new(name="Ground Maps")
        for loop, coord in zip(uv.data, ((0,0), (repeat,0), (repeat,repeat), (0,repeat))):
            loop.uv = coord
    return item


def soil_section(group, palette):
    # The recessed profile preserves the Z=0 datum in the horizontal projection.
    front, back = 0.32, 0.55
    levels = (0, -0.014, -0.030, -0.226)
    columns = 24
    verts, faces = [], []
    for level, z in enumerate(levels):
        for k in range(columns+1):
            x = -0.79 + 1.50*k/columns
            delta = 0.004*math.sin(37*x+level) + 0.002*math.cos(121*x)
            verts.append((x, front, z+delta if level in {1, 2} else z))
    count = columns+1
    for band in range(len(levels)-1):
        for k in range(columns):
            i = band*count + k
            faces.append((i+count, i+count+1, i+1, i))
    back_left, back_right = len(verts), len(verts)+1
    verts.extend(((-0.79,back,0), (0.71,back,0)))
    faces.append(tuple(range(count))+(back_right,back_left))
    slab = mesh(group, "Stage / Recessed soil at Z=0", verts, faces, (palette["peat"], palette["humus"]))
    for poly in slab.data.polygons:
        poly.material_index = int(poly.index < columns or poly.index == len(faces)-1)
    return slab


def leaf_litter(group, control):
    rng = random_for("leaf-litter review prop")
    mats = [surface(f"Stage / Litter {i+1}", light, dark, control, (0.78, 0.41), 750)
            for i, (light, dark) in enumerate((("8b5b36", "423127"), ("654730", "30261b"), ("785c39", "503b26")))]
    verts, faces, mat_indices = [], [], []
    for index in range(64):
        x, y = rng.uniform(-0.95, 0.92), rng.uniform(-0.81, 0.70)
        size, breadth = rng.uniform(0.023, 0.071), rng.uniform(0.008, 0.021)
        direction = rng.uniform(0, math.tau)
        a = Vector((math.cos(direction), math.sin(direction), 0))
        b = Vector((-a.y, a.x, 0))
        origin = Vector((x,y,0.0017))
        side_curl = rng.uniform(-0.011, 0.011)
        start = len(verts)
        for t, spread in ((0, 0.02), (0.20, 0.71), (0.45, 1), (0.70, 0.82), (0.87, 0.45), (1, 0.02)):
            center = origin + a*size*(t-0.5) + b*side_curl*t*t
            ridge = 0.0035*math.sin(t*math.pi)
            for j in (-1,0,1):
                z = ridge if j == 0 else rng.uniform(-0.001, 0.004)*spread
                verts.append(center + b*spread*breadth*j + UP*z)
        for k in range(5):
            for j in range(2):
                u = start + k*3 + j
                faces.append((u, u+3, u+4, u+1))
                mat_indices.append(index % len(mats))
    item = mesh(group, "Stage / Leaf litter", verts, faces, mats)
    for poly, index in zip(item.data.polygons, mat_indices):
        poly.material_index = index


def ruler(group, cam, length, label, x=0.075, y=0.09):
    width = cam.data.ortho_scale
    w, h = cam["resolution"]
    height = width * h/w
    left, base = width*(x-0.5), height*(y-0.5)
    position = (left, base, -0.035)
    mat = bpy.data.materials.get("Station / Scale ink")
    if mat is None:
        mat = bpy.data.materials.new("Station / Scale ink")
        mat.use_nodes = True
        nodes, links = mat.node_tree.nodes, mat.node_tree.links
        emit = nodes.new("ShaderNodeEmission")
        emit.inputs[0].default_value = (*linear("374735"), 1)
        links.new(emit.outputs[0], nodes.get("Material Output").inputs[0])
    weight = width*0.002
    tick = width*0.009
    verts, faces = [], []
    for x0, x1, y0, y1 in ((0,length,-weight/2,weight/2),(-weight/2,weight/2,-tick/2,tick/2),
                         (length-weight/2,length+weight/2,-tick/2,tick/2)):
        start = len(verts)
        verts.extend(((x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)))
        faces.append(tuple(start+j for j in range(4)))
    item = mesh(group, f"{cam.name} / Metric scale", verts, faces, (mat,), cam, position)
    item["scale_m"] = length
    item["camera"] = cam.name
    text = bpy.data.curves.new(f"{cam.name} / Scale label", "FONT")
    text.body = label
    text.size = width*0.016
    text.materials.append(mat)
    obj(group, text.name, text, cam, (left, base+tick*0.73, -0.034))


def build(destination):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    main = bpy.context.scene
    configure_scene(main, FOREST, "a6b3a1", "333e32")
    stages = bpy.data.scenes.new(FERTILE)
    whorl = bpy.data.scenes.new(WHORL)
    detail = bpy.data.scenes.new(BRANCH)
    section = bpy.data.scenes.new(SOIL)
    for scene in (stages, whorl, detail, section):
        configure_scene(scene, scene.name, "c9cec1", "f4f0e5")

    controls = collection(main.collection, "Review settings")
    for scene in (stages, whorl, detail, section):
        scene.collection.children.link(controls)
    wet = empty(controls, "Forest moisture", location=(0,0,-0.28), size=0.012)
    wet["wetness"] = WETNESS
    wet.id_properties_ui("wetness").update(min=0, max=1, description="Normalised shader input, not relative humidity")
    wet["preset"] = "Stable forest cover"
    wet["dry_comparison"] = DRYNESS
    palette = materials(wet)
    profile = rib_profile(controls, "Stem section / 14 ribs", radius=0.002, ribs=14)

    colony = collection(main.collection, "Sterile colony / Four shoots")
    colony["stage"] = "sterile mature"
    colony["taxon"] = TAXON
    support = empty(colony, "Forest soil / Colony pivot", size=0.022)
    support["ground_plane_z_m"] = 0.0
    support["support"] = "forest soil"
    sockets = []
    for label, point, height, width, lean, depth in (
        ("S02", (-0.215, 0.070, 0), 0.355, 0.00325, (-0.037, 0.019), 0.097),
        ("S01", (0.0, 0.0, 0), 0.463, 0.00417, (0.016, -0.017), 0.104),
        ("S03", (0.205, 0.108, 0), 0.403, 0.00375, (0.047, 0.035), 0.114),
        ("S04", (0.165, -0.165, 0), 0.266, 0.0028, (0.032, -0.035), 0.132),
    ):
        shoot = collection(colony, f"{label} / Sterile shoot")
        pivot = empty(shoot, f"{label} / Emergence pivot", support, point, 0.013)
        pivot["organ"] = "emergence_pivot"
        sockets.append((pivot, depth))
        axis, nodes = make_axis(shoot, label, pivot, height, width, lean, palette, profile)
        if label == "S01":
            review_axis, (review_group, review_node) = axis, nodes[REVIEW_WHORL]
    underground = collection(colony, "Subsoil / Sterile rhizome")
    rhizome(underground, support, sockets, palette)
    section.collection.children.link(colony)

    for label, xpos, height, diameter, state in (
        ("F01A", -0.158, 0.309, 0.00415, "early"),
        ("F01B", 0.109, 0.363, 0.00438, "late"),
    ):
        study = collection(stages.collection, f"{label} / {state.capitalize()} fertile state")
        study["stage"] = state
        pivot = empty(study, f"{label} / Emergence pivot", location=(xpos,0,0), size=0.014)
        pivot["organ"] = "emergence_pivot"
        pivot["homologous_axis"] = "F01"
        published = empty(study, f"{label} / Ground support", location=(xpos,0,0), size=0.020)
        pivot.parent = published
        pivot.location = (0,0,0)
        make_axis(study, label, pivot, height, diameter, (0.018,-0.008), palette, profile, state)
        under = collection(study, f"{label} / Subsoil")
        rhizome(under, published, [(pivot, 0.104)], palette)
        under.hide_render = True

    ground = collection(main.collection, "Forest laboratory")
    flat_ground(ground, "Stage / Forest soil at Z=0", palette["ground"], 12.0, 0, 14.4)
    leaf_litter(ground, wet)
    forest_cam = camera(ground, "Colony three-quarter", (0.11,-1.29,0.66), (0.025,0,0.190), (1664,1100))
    set_camera(main, forest_cam)
    area(ground, "Forest / Broad canopy", (-0.42,-0.44,0.87), (0,0,0.20), 13, 0.73, (0.91,0.97,1.0))
    area(ground, "Forest / Warm overhead bounce", (0.46,0.66,0.75), (0.06,0,0.23), 17, 0.57, (1.0,0.92,0.74))
    area(ground, "Forest / Side fill", (-0.80,0.17,0.32), (0,0,0.15), 3.5, 0.54, (0.83,0.94,1.0))

    stage_kit = collection(stages.collection, "Fertile profiles / Studio")
    ink = surface("Stage / Reference datum", "a09c86", "a09c86", scale=14)
    mesh(stage_kit, "Stage / Reference datum Z=0", [(-0.275,0.24,-0.001), (0.275,0.24,-0.001),
                                                     (0.275,0.24,0), (-0.275,0.24,0)], [(0,1,2,3)], (ink,))
    stage_cam = camera(stage_kit, "Fertile two states", (0,-0.88,0.182), (0,0,0.182), (1640,1220), 0.609)
    set_camera(stages, stage_cam)
    ruler(stage_kit, stage_cam, 0.1, "10 cm", x=0.072, y=0.059)
    studio(stage_kit, (0,0,0.18))

    whorl.collection.children.link(review_group)
    whorl.collection.objects.link(review_axis)
    whorl["linked_study"] = "S01.N07 / Same colony node and full subtree"
    macro_group = collection(whorl.collection, "Branch profiles / Studio")
    bpy.context.view_layer.update()
    target = review_node.matrix_world.translation
    whorl_cam = camera(macro_group, "Full whorl profile", target+Vector((0.062,-0.64,-0.016)),
                       target+Vector((-0.002,0,-0.016)), (1750,990), 0.430)
    support_cam = camera(macro_group, "Full whorl upper view", target+Vector((0.065,-0.11,0.56)),
                         target+Vector((0,0,-0.007)), (1600,1200), 0.535)
    branches = [item for item in review_group.all_objects if item.get("organ") == "primary_branch"]
    macro_ray = min(branches, key=lambda item: (item.parent.matrix_world.to_3x3() @ Vector((1,0,0)) -
                                                Vector((0.7,-0.72,0))).length)
    macro_ray["macro_subject"] = True
    detail.collection.children.link(macro_ray.users_collection[0])
    detail["linked_study"] = macro_ray.name
    detail_kit = collection(detail.collection, "Secondary branching / Studio")
    macro_center = macro_ray.matrix_world @ macro_ray.data.splines[0].bezier_points[2].co
    side = macro_ray.matrix_world.to_3x3() @ Vector((0, -1, 0))
    side.z = 0
    side.normalize()
    macro_cam = camera(detail_kit, "Secondary branch profile", macro_center+side*0.42+UP*0.011,
                       macro_center-UP*0.011, (1620,990), 0.197)
    studio(macro_group, target, 0.77)
    studio(detail_kit, macro_center, 0.77)
    set_camera(whorl, whorl_cam)
    set_camera(detail, macro_cam)

    cut = collection(section.collection, "Rhizome profile / Cutaway")
    soil_section(cut, palette)
    cut_cam = camera(cut, "Rhizome cutaway", (0.385,-1.12,-0.038), (0.015,0,-0.038), (1650,985), 0.771)
    set_camera(section, cut_cam)
    studio(cut, (0,0,-0.05), 1.07)

    for group, cam, length, label, y in (
        (macro_group, whorl_cam, 0.05, "5 cm", 0.09),
        (macro_group, support_cam, 0.05, "5 cm", 0.09),
        (detail_kit, macro_cam, 0.01, "1 cm", 0.09),
        (cut, cut_cam, 0.1, "10 cm", 0.058),
    ):
        # Only the ruler for the active camera is rendered. All remain editable.
        ruler(group, cam, length, label, y=y)
    show_ruler(whorl_cam)
    show_ruler(cut_cam)
    show_ruler(stage_cam)

    intro = bpy.data.texts.new("EVORIA - Study notes")
    intro.write("PRÊLE DES BOIS | Equisetum sylvaticum L.\n"
                "Étude éditable à l'échelle du mètre, Z vertical, seed fixe.\n"
                "01 Sterile colony : déplacer Colony pivot pour déplacer la colonie et son rhizome.\n"
                "Déplacer un Joint pour courber Master axis avec sa gaine et son verticille.\n"
                "Déplacer un Secondary socket pour agir sur la courbe primaire et ses secondaires.\n"
                "02 Fertile axis : états précoce et tardif homologues, décalés en X pour la lecture.\n"
                "03 Diagnostic whorl : S01.N07 lié à la colonie, caméras de profil et de dessus.\n"
                "04 Diagnostic branch : l'un des rameaux du même verticille, isolé de profil.\n"
                "05 Rhizome section : même colonie avec sol en retrait. Les profondeurs sont illustratives.\n"
                "Forest moisture > wetness pilote la matière. 0,72 humide et 0,16 témoin plus sec.\n"
                "Textures incorporées : Mud Forest, eye-candy.xyz / Poly Haven, CC0.\n"
                "La planche et le rapport accompagnent la source avec les crédits et les mesures.\n")
    bpy.context.window.scene = main
    bpy.context.view_layer.update()
    for screen in bpy.data.screens:
        for area_ in screen.areas:
            if area_.type == "VIEW_3D":
                space = area_.spaces.active
                space.region_3d.view_perspective = "CAMERA"
                space.region_3d.view_camera_zoom = 1.0
                space.overlay.show_extras = False
                space.overlay.show_floor = False
                space.clip_start = 0.001
                space.shading.color_type = "MATERIAL"
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(destination), compress=True)


def show_ruler(cam):
    scene = next(scene for scene in bpy.data.scenes if cam.name in scene.objects)
    for item in scene.objects:
        if item.parent and item.parent.type == "CAMERA":
            item.hide_render = item.parent != cam
            item.hide_viewport = item.parent != cam


def set_wetness(scene, value):
    control = bpy.data.objects["Forest moisture"]
    control["wetness"] = value
    control.update_tag()
    scene.update_tag()
    bpy.context.view_layer.update()


STILL_VIEWS = (
    (FOREST, "Colony three-quarter", "01-colonie-humide.png", WETNESS),
    (FOREST, "Colony three-quarter", "02-colonie-temoin-sec.png", DRYNESS),
    (FERTILE, "Fertile two states", "03-axe-fertile.png", WETNESS),
    (WHORL, "Full whorl profile", "04-verticille-profil.png", WETNESS),
    (WHORL, "Full whorl upper view", "05-verticille-dessus.png", WETNESS),
    (BRANCH, "Secondary branch profile", "06-rameaux-secondaires.png", WETNESS),
    (SOIL, "Rhizome cutaway", "07-rhizome-coupe.png", WETNESS),
)


def render(output, preview=False, only=None):
    prefs = bpy.context.preferences.addons["cycles"].preferences
    try:
        prefs.compute_device_type = "OPTIX"
        prefs.refresh_devices()
        gpu_devices = [device for device in prefs.devices if device.type == "OPTIX"]
        for device in prefs.devices:
            device.use = device in gpu_devices
    except (RuntimeError, TypeError):
        gpu_devices = []
    for scene_name, camera_name, filename, wetness in STILL_VIEWS:
        if only is not None and filename[:2] not in only:
            continue
        scene = bpy.data.scenes[scene_name]
        bpy.context.window.scene = scene
        cam = bpy.data.objects[camera_name]
        show_ruler(cam)
        set_camera(scene, cam)
        scene.frame_set(1)
        set_wetness(scene, wetness)
        scene.cycles.device = "GPU" if gpu_devices else "CPU"
        if preview:
            scene.render.resolution_percentage = 56
            scene.cycles.samples = 10
        scene.render.filepath = str(output / filename)
        bpy.ops.render.render(write_still=True, scene=scene_name)


def active_scene(name):
    scene = bpy.data.scenes[name]
    bpy.context.window.scene = scene
    bpy.context.view_layer.update()
    return scene


def evaluated_bounds(items, depsgraph):
    low, high = [math.inf]*3, [-math.inf]*3
    for item in items:
        evaluated = item.evaluated_get(depsgraph)
        geometry = evaluated.to_mesh()
        try:
            assert geometry is not None and len(geometry.polygons) > 0, item.name
            transform = evaluated.matrix_world
            for vertex in geometry.vertices:
                for axis, coordinate in enumerate(transform @ vertex.co):
                    if coordinate < low[axis]:
                        low[axis] = coordinate
                    if coordinate > high[axis]:
                        high[axis] = coordinate
        finally:
            evaluated.to_mesh_clear()
    return low, high


def sampled_section_error(curve, expected, direction):
    evaluated = curve.evaluated_get(bpy.context.evaluated_depsgraph_get())
    geometry = evaluated.to_mesh()
    try:
        points = [evaluated.matrix_world @ vertex.co - expected for vertex in geometry.vertices]
        ring = [point for point in points if abs(point.dot(direction)) < 0.00035 and point.length < 0.008]
        if len(ring) < 8:
            raise AssertionError(f"No evaluated cross-section at {curve.name}: {tuple(expected)}, hits={len(ring)}")
        error = (sum(ring, Vector())/len(ring)).length
        assert error < 0.0006, (curve.name, error)
        return error
    finally:
        evaluated.to_mesh_clear()


def test_joint_motion(rail, joint, attached, direction, delta):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    before = [child.evaluated_get(depsgraph).matrix_world.translation.copy() for child in attached]
    start = joint.matrix_world.translation.copy()
    bind = joint.location.copy()
    error_at_bind = sampled_section_error(rail, start, direction)
    try:
        joint.location = bind + delta
        bpy.context.view_layer.update()
        depsgraph = bpy.context.evaluated_depsgraph_get()
        new_position = joint.evaluated_get(depsgraph).matrix_world.translation.copy()
        displacement = new_position-start
        assert abs(displacement.length-delta.length) < 1e-6
        error_after_move = sampled_section_error(rail, new_position, direction)
        following = max((child.evaluated_get(depsgraph).matrix_world.translation - old - displacement).length
                        for child, old in zip(attached, before))
        assert following < 1e-6, (joint.name, following)
        return {"object": joint.name, "move_m": displacement.length,
                "section_error_m": max(error_at_bind, error_after_move), "follow_error_m": following}
    finally:
        joint.location = bind
        bpy.context.view_layer.update()


def audit(output):
    assert set(bpy.data.scenes.keys()) == {FOREST, FERTILE, WHORL, BRANCH, SOIL}
    assert all(scene.unit_settings.system == "METRIC" and scene.unit_settings.scale_length == 1.0
               for scene in bpy.data.scenes)
    assert len(bpy.data.libraries) == 0
    textures = [image for image in bpy.data.images if image.source == "FILE"]
    assert len(textures) == 2 and all(image.packed_file is not None for image in textures)
    assert len(bpy.data.objects["Stem section / 14 ribs"].data.splines[0].points) == 14*4
    forest = active_scene(FOREST)
    root = forest.objects["Forest soil / Colony pivot"]
    assert root.matrix_world.translation.length < 1e-8
    assert all(abs(v.co.z) < 1e-8 for v in forest.objects["Stage / Forest soil at Z=0"].data.vertices)

    specimens, secondary_drop = {}, []
    sterile_bounds = []
    for scene_name in (FOREST, FERTILE):
        scene = active_scene(scene_name)
        depsgraph = bpy.context.evaluated_depsgraph_get()
        pivots = sorted((o for o in scene.objects if o.get("organ") == "emergence_pivot"), key=lambda x: x.name)
        assert len(pivots) == (4 if scene_name == FOREST else 2)
        for pivot in pivots:
            label = pivot.name.split(" ")[0]
            assert abs(pivot.matrix_world.translation.z) < 1e-8
            shoot = scene.objects[f"{label} / Master axis"]
            assert shoot.type == "CURVE" and shoot.data.bevel_object is not None
            assert len(shoot.modifiers) == len(shoot.data.splines[0].bezier_points)
            bow = [o for o in pivot.children_recursive if o.type in {"CURVE", "MESH"} and
                   o.get("organ") not in {"emergence"}]
            limits = evaluated_bounds(bow, depsgraph)
            assert 0.20 < limits[1][2] < 0.50, (label, limits)
            if scene_name == FOREST:
                sterile_bounds.append(limits)
            primary = [o for o in bow if o.get("organ") == "primary_branch"]
            branchlets = [o for o in bow if o.get("organ") == "secondary_cluster"]
            cones = [o for o in bow if o.get("organ") == "strobilus"]
            gaines = [o.get("lobe_count") for o in bow if "lobe_count" in o]
            assert all(3 <= lobes <= 6 for lobes in gaines)
            nodes = [Vector(p.co) for p in shoot.data.splines[0].bezier_points]
            spacing = [(v-u).length for u,v in zip(nodes,nodes[1:])]
            specimen = {"height_m": limits[1][2], "basal_diameter_m": shoot["diameter_at_ground_m"],
                        "internodes": len(spacing), "internode_range_m": [min(spacing), max(spacing)],
                        "stem_sheaths": len(gaines), "whorls": len({o.parent.parent for o in primary}),
                        "primary_branches": len(primary), "secondary_branches": sum(o["secondary_count"] for o in branchlets),
                        "tertiary_branches": sum(len(o.data.splines)-o["secondary_count"] for o in branchlets)}
            if label.startswith("F01"):
                assert len(cones) == 1 and cones[0].parent is shoot.modifiers[-1].object
                assert bool(primary) == label.endswith("B")
                specimen["apical_cone_m"] = cones[0]["length_m"]
            else:
                assert not cones and primary and branchlets
            specimens[label] = specimen

            emergence = [o for o in pivot.children if o.get("organ") == "emergence"]
            assert len(emergence) == 1
            bridge = emergence[0]
            tube = bridge.data.splines[0]
            join = bridge.matrix_world @ tube.bezier_points[0].co
            tops = bridge.matrix_world @ tube.bezier_points[-1].co
            assert (tops-pivot.matrix_world.translation).length < 1e-7
            group = bridge.users_collection[0]
            main = next(o for o in group.objects if o.get("organ") == "rhizome")
            gap = min((join - main.matrix_world @ p.co).length for p in main.data.splines[0].bezier_points)
            assert gap < 1e-7 and join.z < 0
            specimen["rhizome_contact_m"] = [*join]
            specimen["ground_join_error_m"] = (tops - pivot.matrix_world.translation).length
            specimen["rhizome_join_error_m"] = gap

            for ray in primary:
                base = ray.matrix_world @ ray.data.splines[0].bezier_points[0].co
                node = ray.parent.parent
                node_pos = node.matrix_world.translation
                local_base = node.matrix_world.inverted() @ base
                inward = specimen["basal_diameter_m"]/2*(1-0.42*node["t"])
                assert math.hypot(local_base.x, local_base.y) < inward and (base - node_pos).length < 0.002
            for spray in branchlets:
                curves = list(spray.data.splines)
                owner = next(child for child in spray.parent.parent.children if child.get("organ") == "primary_branch")
                joint = spray.parent
                assert any(mod.object == joint for mod in owner.modifiers)
                assert min((p.co-joint.location).length for p in owner.data.splines[0].bezier_points) < 1e-7
                ends = [(spray.matrix_world @ s.bezier_points[-1].co - spray.matrix_world @ s.bezier_points[0].co).z
                        for s in curves]
                assert all(value < 0 for value in ends), spray.name
                secondaries = [s for s in curves if s.bezier_points[0].co.length < 1e-8]
                assert len(secondaries) == spray["secondary_count"]
                primary_samples = [point.co for s in secondaries for point in s.bezier_points[1:-1]]
                for tertiary in (s for s in curves if s not in secondaries):
                    assert min((p-tertiary.bezier_points[0].co).length for p in primary_samples) < 1e-8
                secondary_drop.extend(-delta for delta, start in zip(ends, (s.bezier_points[0].co for s in curves))
                                      if start.length < 1e-8)

    active_scene(FOREST)
    depsgraph = bpy.context.evaluated_depsgraph_get()
    footprint = [[fn(box[j][axis] for box in sterile_bounds) for axis in range(3)] for j, fn in enumerate((min, max))]
    chosen = bpy.data.collections[f"S01 / Node {REVIEW_WHORL:02d}"]
    node = next(o for o in chosen.objects if o.get("organ") == "stem_node")
    axis = forest.objects["S01 / Master axis"]
    sheath_mesh = next(o for o in chosen.objects if "lobe_count" in o)
    rays = [o for o in chosen.all_objects if o.get("organ") == "primary_branch"]
    sprays = [o for o in chosen.all_objects if o.get("organ") == "secondary_cluster"]
    whorl_boxes = [list(product(*zip(*evaluated_bounds([o], depsgraph)))) for o in (*rays, *sprays)]
    assert len(rays) == node["primary_branch_count"] == 11
    macro = next(o for o in rays if o.get("macro_subject"))
    moving_joint = next(o for o in macro.parent.children if "Secondary socket" in o.name)
    branch_points = [Vector(p.co) for p in macro.data.splines[0].bezier_points]
    branch_idx = min(range(len(branch_points)), key=lambda i: (branch_points[i] - moving_joint.location).length)
    branch_tangent = (macro.matrix_world.to_3x3() @ tangent(branch_points, branch_idx)).normalized()
    motion = [test_joint_motion(axis, node, [sheath_mesh, *rays, *sprays],
                               (node.matrix_world.to_3x3() @ UP).normalized(), Vector((0.008,-0.012,0.014))),
              test_joint_motion(macro, moving_joint, list(moving_joint.children),
                                branch_tangent, Vector((0.0013,-0.0021,0.0034)))]

    moisture = []
    leaf = bpy.data.materials["Botany / stem"]
    soil = bpy.data.materials["Stage / Mud Forest"]
    moisture_control = forest.objects["Forest moisture"]
    locations = [pivot.matrix_world.translation.copy() for pivot in forest.objects if pivot.get("organ") == "emergence_pivot"]

    def check_wet(frame, value):
        forest.frame_set(frame)
        assert abs(moisture_control["wetness"]-value) < 1e-6
        graph = bpy.context.evaluated_depsgraph_get()
        row = {"frame": frame, "input": value}
        for material in (leaf, soil):
            nodes = material.evaluated_get(graph).node_tree.nodes
            driven = nodes["Surface wetness"].outputs[0].default_value
            assert abs(driven-value) < 1e-6, (material.name, driven, value)
            curve = nodes["Wet roughness"].inputs
            row[material.name] = curve["To Min"].default_value*(1-driven) + curve["To Max"].default_value*driven
        updated = [pivot.matrix_world.translation for pivot in forest.objects if pivot.get("organ") == "emergence_pivot"]
        row["max_pivot_shift_m"] = max((after-before).length for before, after in zip(locations, updated))
        assert row["max_pivot_shift_m"] < 1e-8
        return row
    for frame in (1, 60, 120):
        moisture.append(check_wet(frame, WETNESS))
    set_wetness(forest, DRYNESS)
    moisture.append(check_wet(1, DRYNESS))
    set_wetness(forest, WETNESS)

    shots = []
    for scene_name, camera_name, filename, wetness in STILL_VIEWS:
        scene = active_scene(scene_name)
        cam = scene.objects[camera_name]
        show_ruler(cam)
        set_camera(scene, cam)
        bpy.context.view_layer.update()
        data = {"file": filename, "scene": scene_name, "camera": camera_name,
                "position_m": list(cam.location), "target_m": list(cam["target_m"]),
                "resolution": list(cam["resolution"]), "wetness": wetness}
        if cam.data.type == "ORTHO":
            data["ortho_width_m"] = cam.data.ortho_scale
            bar = next(o for o in scene.objects if o.parent == cam and "scale_m" in o)
            points = [world_to_camera_view(scene, cam, bar.matrix_world @ bar.data.vertices[i].co) for i in (0, 1)]
            span = points[1].x-points[0].x
            assert abs(span*cam.data.ortho_scale-bar["scale_m"]) < 1e-6, (cam.name, span, bar.name)
            data["scale_bar_m"] = bar["scale_m"]
        if scene_name == WHORL:
            clip_points = [world_to_camera_view(scene, cam, Vector(corner)) for box in whorl_boxes for corner in box]
            margin = min(min(p.x, p.y, 1-p.x, 1-p.y) for p in clip_points)
            assert margin > 0, (camera_name, margin)
            data["minimum_whorl_screen_margin"] = margin
        shots.append(data)

    report = {
        "source": bpy.data.filepath,
        "sha256": hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest(),
        "blender": bpy.app.version_string, "taxon": TAXON, "seed": SEED,
        "scenes": list(bpy.data.scenes.keys()), "unit": "m", "unit_scale": 1,
        "external_libraries": len(bpy.data.libraries), "packed_maps": [x.name for x in textures],
        "sterile_extent_above_ground_m": [footprint[1][0]-footprint[0][0], footprint[1][1]-footprint[0][1], footprint[1][2]],
        "specimens": specimens, "whorl": {"id": node.name, "primary_branches": len(rays),
                                              "secondary_branches": sum(o["secondary_count"] for o in sprays),
                                              "tertiary_branches": sum(len(o.data.splines)-o["secondary_count"] for o in sprays),
                                              "macro_branch": macro.name},
        "secondary_drop_range_m": [min(secondary_drop), max(secondary_drop)],
        "joint_motion": motion, "moisture": moisture, "views": shots,
    }
    (output / "wood-horsetail-audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"Reopened source verified, {len(specimens)} axes and {len(shots)} documented views.", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--audit", action="store_true")
    parser.add_argument("--reopened", action="store_true", help="Use the source already open in Blender")
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--only", nargs="+")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    if not args.reopened:
        build(output / f"{ASSET}.blend")
    if args.audit:
        audit(output)
    if args.render:
        render(output, args.preview, args.only)


if __name__ == "__main__":
    main()
