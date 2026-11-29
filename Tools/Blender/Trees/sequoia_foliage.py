"""Decurrent leaves on spiral axes and a view atlas transferred from the actual geometry."""

import math
import random

import bpy
import numpy as np
from mathutils import Vector

from beech_growth import BeechMesh
from oak_geometry import Axis, GOLDEN_ANGLE, UP, frame
from oak_materials import png
from oak_review import select_cycles_device
from sequoia_geometry import clamp, environment_uv, sweep, wind
from sequoia_surfaces import hdrp_mask


VARIANTS = ("OuterPlume", "ShadeSpray", "LeaningTerminal", "OpenGrowingTip")
# Length of the apron represented by a full atlas tile, with the stem base at v=0.0588.
TILE_WIDTH = 0.84
TILE_BOTTOM = -0.050
TILE_HEIGHT = 0.85
PALETTE = ((69, 103, 56), (108, 138, 68), (48, 81, 50), (84, 111, 75), (83, 74, 46),
           (80, 108, 66), (119, 145, 81), (63, 96, 65), (95, 116, 82), (99, 86, 51))


def add_vertex(data, vertex, family, color):
    data.vertices.append(vertex)
    data.families.append(family)
    data.colors.append(color)
    return len(data.vertices) - 1


def organ_uv(u, v, stripe):
    return u, (stripe + 0.045 + v * 0.91) / 4


def leaf(data, root, forward, radial, length, width, lift, tone, family, color):
    """Basal tissue lies on the axis. The distal tip curls outward and narrows in two planes."""
    across = forward.cross(radial).normalized()
    offset = len(data.vertices)
    counts = ((0, 0.48, 0.0), (0.34, 1.0, 0.12), (0.69, 0.61, 0.57))
    for distance, breadth, rise in counts:
        center = root + forward * (length * distance) + radial * (lift * rise)
        for u, ridge in ((-1, 0.13), (0, 0.67), (1, 0.13), (0, -0.38)):
            add_vertex(data, center + across * (width * breadth * u) + radial * (width * breadth * ridge), family, color)
    tip = add_vertex(data, root + forward * length + radial * lift, family, color)
    data.face((offset + 3, offset + 2, offset + 1, offset), [organ_uv(u, 0, tone % 4) for u in (0.5, 0.92, 0.5, 0.08)], tone)
    for row in range(2):
        for j in range(4):
            k = (j + 1) % 4
            us = (0.07, 0.50, 0.93, 0.52)
            uv = [organ_uv(u, v, tone % 4) for u, v in
                  ((us[j], counts[row][0]), (us[k], counts[row][0]), (us[k], counts[row+1][0]), (us[j], counts[row+1][0]))]
            ring = offset + row * 4
            material = tone if j < 2 else tone + 5
            data.face((ring + j, ring + k, ring + 4 + k, ring + 4 + j), uv, material)
    for j in range(4):
        k = (j + 1) % 4
        us = (0.07, 0.50, 0.93, 0.52)
        data.face((offset + 8 + j, offset + 8 + k, tip),
                  [organ_uv(u, v, tone % 4) for u, v in ((us[j], 0.69), (us[k], 0.69), (0.5, 0.98))],
                  tone if j < 2 else tone + 5)


def clad_axis(data, name, guide, rng, variant, scale, family):
    axis = Axis.make(name, 5, guide, phase=rng.random())
    length = axis.lengths[-1]
    r0 = guide[0][3]
    count = max(6, round(length / (0.00210 * scale)))
    # Young stems stay green underneath the decurrent leaf bases.
    before = len(data.faces)
    uv_first = len(data.uvs)
    sweep(data, axis, family, (0.026, 0.043), 6, max(0.012 * scale, length / 25), detail=0)
    woody = name == "PrimaryLeafyTwig"
    data.materials[before:] = [4 if woody else 3] * (len(data.faces) - before)
    if not woody:
        data.uvs[uv_first:] = [organ_uv(u % 1, v % 1, 3) for u, v in data.uvs[uv_first:]]
    onset = 0.15 if r0 >= 0.0037 * scale else 0.015
    for index in range(count):
        f = onset + (0.986 - onset) * ((index + rng.uniform(0.12, 0.80)) / count)
        p, tangent, r = axis.at(f)
        right, across = frame(tangent)
        angle = index * GOLDEN_ANGLE + axis.phase * math.tau + rng.uniform(-0.18, 0.18)
        radial = right * math.cos(angle) + across * math.sin(angle)
        shortest = (0.0054, 0.0061, 0.0048, 0.0072)[variant]
        leaf_length = rng.uniform(shortest, shortest + 0.0048) * scale * (0.86 + 0.19 * f)
        leaf_width = rng.uniform(0.00110, 0.00215) * scale * (1.02 - f * 0.16)
        free_rise = leaf_length * rng.uniform(0.34, 0.62) * (0.77 + f * 0.37)
        tone = rng.choices((0, 1, 2, 3), (10, 3 + 9 * f ** 5, 3 + 6 * (1 - f), 2))[0]
        leaf(data, p + radial * (r * 0.84), tangent, radial, leaf_length, leaf_width, free_rise, tone,
             family, (0.7, 0.87, axis.phase, 0.90))
    return axis


def plume(variant, seed, scale=1.0, family=0):
    """Four anatomically distinct modules. The base pivot is (0, 0, 0) and the axis points +Y."""
    rng = random.Random(seed + variant * 971)
    data = BeechMesh()
    extent = (0.70, 0.65, 0.72, 0.66)[variant] * scale
    lean = (-0.105, 0.048, 0.106, -0.027)[variant] * scale
    tip = Vector((lean, extent, (0.023, 0.061, -0.038, 0.081)[variant] * scale))
    frame_axis = clad_axis(data, "PrimaryLeafyTwig",
                           [(0,0,0,0.0053*scale), (0,extent*0.28,scale*0.010,0.0037*scale),
                            (lean*0.55,extent*0.68,scale*-0.022,0.0025*scale), (*tip,0.00055*scale)],
                           rng, variant, scale, family)
    count = (16, 14, 17, 12)[variant]
    for index in range(count):
        f = 0.12 + index / count * 0.86 + rng.uniform(-0.018, 0.019)
        root, direction, r = frame_axis.at(f)
        side = -1 if (index + variant) % 2 else 1
        side_reach = rng.uniform(0.105, 0.213) * scale * (1.24 - 0.58 * f)
        side_reach *= (1.0, 1.30, 0.92, 0.78)[variant]
        width = side_reach * (1.14 if index in (4, 6) else 1.0)
        incline = rng.uniform(-0.055, 0.090) * scale + (0.019 if index % 3 == 0 else -0.014) * scale
        ahead = rng.uniform(0.075, 0.165) * scale * (1 - f * 0.57)
        end = root + Vector((side * width, ahead, incline))
        bend = Vector((side * width * 0.19, -ahead * 0.15, -abs(incline) * 0.53))
        later = clad_axis(data, f"LeafyBranchlet_{index}", [(*root, r * 0.71),
                  (*(root.lerp(end, 0.42) + bend), r * 0.46), (*end, r * 0.17)], rng, variant, scale, family)
        for twig in range(rng.randint(5, 9) if index < count - 4 else 4):
            child_f = rng.uniform(0.25, 0.35) + twig * 0.086
            p, d, radius = later.at(child_f)
            dust = rng.uniform(0.010, 0.046) * scale
            size = rng.uniform(0.040, 0.097) * scale * (1.19 - child_f * 0.61)
            direction = (d * rng.uniform(0.20, 0.75) + Vector((rng.uniform(-0.17, 0.33) * side,
                         (0.88 if twig % 3 else -0.26), rng.uniform(-0.58, 0.68)))).normalized()
            end = p + direction * size + UP * dust * 0.23
            clad_axis(data, f"Terminal_{index}_{twig}", [(*p,radius*0.61),
                      (*(p.lerp(end, 0.54) - UP * dust * 0.14),radius*0.38), (*end,radius*0.12)], rng, variant, scale, family)
    return data


def srgb_to_linear(channel):
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def atlas_materials(mode):
    materials = []
    for index, color in enumerate(PALETTE):
        mat = bpy.data.materials.new(f"Transfer_{mode}_{index}")
        mat.use_nodes = True
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links
        nodes.clear()
        output = nodes.new("ShaderNodeOutputMaterial")
        emit = nodes.new("ShaderNodeEmission")
        links.new(emit.outputs[0], output.inputs["Surface"])
        if mode == "color":
            emit.inputs["Color"].default_value = (*[srgb_to_linear(i / 255) for i in color], 1)
        elif mode == "normal":
            geometry = nodes.new("ShaderNodeNewGeometry")
            transform = nodes.new("ShaderNodeVectorTransform")
            transform.vector_type, transform.convert_from, transform.convert_to = "NORMAL", "WORLD", "CAMERA"
            bias = nodes.new("ShaderNodeVectorMath")
            bias.operation = "MULTIPLY_ADD"
            bias.inputs[1].default_value = (0.5, 0.5, 0.5)
            bias.inputs[2].default_value = (0.5, 0.5, 0.5)
            links.new(geometry.outputs["Normal"], transform.inputs[0])
            links.new(transform.outputs[0], bias.inputs[0])
            links.new(bias.outputs[0], emit.inputs["Color"])
        else:
            stem = index % 5 == 4
            emit.inputs["Color"].default_value = ((0.83 if stem else 0.51 + 0.049 * (index % 4)),
                                                    0.72 if stem else 0.86,
                                                    0.76 if stem else 0.60 + 0.028 * (index % 4), 1)
        materials.append(mat)
    return materials


def read_rgba(path):
    image = bpy.data.images.load(str(path), check_existing=False)
    image.colorspace_settings.name = "Non-Color"
    pixels = np.empty(len(image.pixels), dtype=np.float32)
    image.pixels.foreach_get(pixels)
    width, height = image.size
    bpy.data.images.remove(image)
    return pixels.reshape(height, width, 4)


def pad_pixels(rgb, valid, distance=9):
    rgb = rgb.copy()
    valid = valid.copy()
    for _ in range(distance):
        covered = valid.copy()
        for axis, amount in ((0, -1), (0, 1), (1, -1), (1, 1)):
            neighbor = np.roll(valid, amount, axis=axis)
            if axis == 0:
                neighbor[0 if amount == 1 else -1, :] = False
            else:
                neighbor[:, 0 if amount == 1 else -1] = False
            new = neighbor & ~covered
            rgb[new] = np.roll(rgb, amount, axis=axis)[new]
            covered |= neighbor
        valid = covered
    return rgb


def bake_sprays(models, directory, output, resume=False, cpu=False):
    bake = bpy.data.scenes.new("Spray projection")
    bake.render.engine = "CYCLES"
    bake.cycles.samples = 14
    bake.cycles.use_adaptive_sampling = False
    if not cpu:
        select_cycles_device(bake)
    bake.view_settings.view_transform = "Raw"
    bake.render.film_transparent = True
    bake.render.resolution_x = bake.render.resolution_y = 512
    bake.render.resolution_percentage = 100
    bake.render.image_settings.file_format = "PNG"
    bake.render.image_settings.color_mode = "RGBA"
    camera_data = bpy.data.cameras.new("Spray projection camera")
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = TILE_HEIGHT
    camera = bpy.data.objects.new(camera_data.name, camera_data)
    bake.collection.objects.link(camera)
    camera.location = (0, TILE_BOTTOM + TILE_HEIGHT * 0.5, 2)
    bake.camera = camera
    directory.mkdir(parents=True, exist_ok=True)
    matrix = {name: np.zeros((1024, 2048, 4), dtype=np.float32) for name in ("color", "normal", "parameters")}
    for mode, atlas in matrix.items():
        mat = atlas_materials(mode)
        bake.view_settings.view_transform = "Standard" if mode == "color" else "Raw"
        objects = [model.object(f"TransferSpray_{index}", mat, bake.collection) for index, model in enumerate(models)]
        for obj in objects:
            obj.hide_render = True
        for column, obj in enumerate(objects):
            obj.hide_render = False
            # A metre-scale spray carries overlapping groups. Reproject two shorter,
            # attached shoots in addition to the primary shoot for stable mip coverage.
            alternatives = []
            for j, (distance, angle, scale) in enumerate(((0.137, 0.56, 0.66), (0.282, -0.49, 0.59), (0.066,-0.31,0.61))):
                extra = objects[(column + j + 1) % len(objects)].copy()
                extra.hide_render = False
                extra.rotation_euler[2] = angle * (-1 if column % 2 else 1)
                extra.scale = (scale, scale, scale)
                extra.location = (0.009 * (j - 1), distance, -0.022 + 0.025 * j)
                bake.collection.objects.link(extra)
                alternatives.append(extra)
            for row, angle in enumerate((0.0, 1.02)):
                obj.rotation_euler[1] = angle
                for j, extra in enumerate(alternatives):
                    extra.rotation_euler[1] = angle + (j - 1) * 0.37
                path = directory / f"{mode}-{column}-{row}.png"
                bake.render.filepath = str(path)
                if not resume or not path.is_file():
                    try:
                        bpy.ops.render.render(write_still=True, scene=bake.name)
                    except RuntimeError:
                        if bake.cycles.device != "GPU":
                            raise
                        print("Atlas GPU unavailable. Retrying this transfer and the remaining transfers on CPU.", flush=True)
                        bake.cycles.device = "CPU"
                        bpy.ops.render.render(write_still=True, scene=bake.name)
                tile = read_rgba(path)
                footprint = tile[:, :, 3] > 0.46
                tile[:, :, :3] = pad_pixels(tile[:, :, :3], footprint)
                atlas[row * 512:(row + 1) * 512, column * 512:(column + 1) * 512] = tile
            obj.hide_render = True
            for extra in alternatives:
                bpy.data.objects.remove(extra, do_unlink=True)
        for obj in objects:
            mesh = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            bpy.data.meshes.remove(mesh)
        for unused in mat:
            bpy.data.materials.remove(unused)
    parameters = matrix["parameters"]
    norm = matrix["normal"][:, :, :3]
    color = matrix["color"]
    for x in range(4):
        for y in range(2):
            alpha = color[y * 512:(y + 1) * 512, x * 512:(x + 1) * 512, 3]
            neighbor = np.maximum.reduce([np.roll(alpha, n, axis=a) for a in (0, 1) for n in (-2, -1, 1, 2)])
            alpha[:] = np.maximum(alpha, neighbor * 0.61)
    covered = color[:, :, 3] > 0.015
    norm[~covered & np.all(norm < 0.02, axis=-1)] = (0.5, 0.5, 1.0)
    png(output / "T_Sequoia_Spray_BaseColor.png", color)
    png(output / "T_Sequoia_Spray_Normal.png", norm)
    png(output / "T_Sequoia_Spray_Mask.png", hdrp_mask(parameters[:, :, 1], parameters[:, :, 2]))
    png(output / "T_Sequoia_Spray_Thickness.png", parameters[:, :, :3])
    bpy.data.scenes.remove(bake)
    bpy.data.objects.remove(camera, do_unlink=True)
    bpy.data.cameras.remove(camera_data)


def awl_source(raw, owner, name, leaf_material, shoot_material):
    # Runtime geometry shares one awl material and a separate twig slot. Remap the source atlas tones.
    result = BeechMesh()
    result.vertices = raw.vertices.copy()
    result.faces = raw.faces.copy()
    result.uvs = raw.uvs.copy()
    result.families = raw.families.copy()
    result.colors = raw.colors.copy()
    result.materials = [1 if tone % 5 == 4 else 0 for tone in raw.materials]
    obj = result.object(name, [leaf_material, shoot_material], owner)
    environment_uv(obj.data)
    return obj


def card(data, root, heading, lateral, variant, row, extent, width_scale, family, axis, detail):
    lengths = (0.050 / TILE_HEIGHT, 0.31, 0.54, 0.76, 0.965)
    widths = (0.11, 0.305, 0.445, 0.363, 0.24)
    if detail == 2:
        select = (0, 2, 4)
    elif detail == 1:
        select = (0, 1, 2, 4)
    else:
        select = range(len(lengths))
    offset = len(data.vertices)
    texture_rows = []
    for index in select:
        v, spread = lengths[index], widths[index]
        distance = (v * TILE_HEIGHT + TILE_BOTTOM) * extent
        curl = UP * (0.050 * math.sin(2.3 * v) * extent) + lateral * (0.046 * v * v * extent)
        for side in (-1, 1):
            point = root + heading * distance + curl + lateral * (spread * side * TILE_WIDTH * extent * width_scale)
            add_vertex(data, point, family, wind(point, axis, 0.91))
        texture_rows.append((((variant + 0.5 - spread * TILE_WIDTH / TILE_HEIGHT) / 4, (row + v) / 2),
                             ((variant + 0.5 + spread * TILE_WIDTH / TILE_HEIGHT) / 4, (row + v) / 2)))
    for segment in range(len(texture_rows) - 1):
        a = offset + segment * 2
        lower, upper = texture_rows[segment:segment + 2]
        data.face((a, a + 1, a + 3, a + 2), (lower[0], lower[1], upper[1], upper[0]))


def canopy(layers, families, collections, materials, seed):
    rng = random.Random(seed + 113)
    groups = [[BeechMesh() for _ in range(4)] for _ in range(3)]
    point_instances = []
    for axis in layers[4]:
        if axis.dead:
            continue
        index = families[axis.name.split(".", 1)[0]]
        start, tangent, _ = axis.at(rng.uniform(0.28, 0.60))
        shade = rng.random()
        if start.z > 63.9:
            stretch = rng.uniform(0.46, 0.69)
        else:
            stretch = clamp(axis.lengths[-1] * rng.uniform(1.30, 2.24), 0.62, 1.42)
        main_side, main_normal = frame(tangent)
        twist = rng.uniform(-0.59, 0.59)
        choice = rng.randrange(4)
        lateral = main_side * math.cos(twist) + main_normal * math.sin(twist)
        cluster = index % 4
        card(groups[0][cluster], start, tangent, lateral, choice, 0, stretch, 1.04, index, axis, 0)
        if shade < 0.81:
            other_p, other_direction, _ = axis.at(rng.uniform(0.51, 0.89))
            angle = twist + rng.uniform(0.68, 1.54)
            alternative = main_side * math.cos(angle) + main_normal * math.sin(angle)
            other_direction = (other_direction + alternative * rng.uniform(0.18, 0.42)).normalized()
            card(groups[0][cluster], other_p, other_direction, alternative, (choice + 1) % 4, 1,
                 stretch * rng.uniform(0.75, 1.0), 0.92, index, axis, 1)
        if shade < 0.76:
            card(groups[1][cluster], start, tangent, lateral, choice, index % 2, stretch * 1.27, 1.05, index, axis, 1)
        if shade < 0.60:
            card(groups[2][cluster], start, tangent, lateral, choice, index % 2, stretch * 1.56, 1.12, index, axis, 2)
        if len(point_instances) < 180 and shade < 0.035:
            point_instances.append((start, tangent, lateral, choice, stretch))
    for level, buckets in enumerate(groups):
        for index, bucket in enumerate(buckets):
            obj = bucket.object(f"Sequoia_LOD{level}_Spray_{index}", [materials["Spray"]], collections[level])
            environment_uv(obj.data)
    return point_instances


def node_preview(points, modules, source, owner):
    """Editable high-definition placement preview from the same chosen crown attachment points."""
    mesh = bpy.data.meshes.new("Sequoia_SprayPlacementPoints")
    mesh.from_pydata([point[0] for point in points], [], [])
    obj = bpy.data.objects.new(mesh.name, mesh)
    owner.objects.link(obj)
    obj.hide_render = True
    obj.hide_set(True)
    for name, data_type, prop, values in (
        ("Variant", "INT", "value", [point[3] for point in points]),
        ("Scale", "FLOAT", "value", [point[4] for point in points]),
        ("SprayRotation", "FLOAT_VECTOR", "vector",
         [angle for _, tangent, _, _, _ in points for angle in tangent.to_track_quat("Y", "Z").to_euler()]),
    ):
        attr = mesh.attributes.new(name, data_type, "POINT")
        attr.data.foreach_set(prop, values)
    graph = bpy.data.node_groups.new("Sequoia — distribute 3D shoot variants", "GeometryNodeTree")
    graph.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    graph.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    nodes = graph.nodes
    links = graph.links
    entrance = nodes.new("NodeGroupInput")
    entrance.location = (-570, 120)
    output = nodes.new("NodeGroupOutput")
    output.location = (390, 130)
    instance = nodes.new("GeometryNodeInstanceOnPoints")
    instance.location = (130, 130)
    instance.inputs["Pick Instance"].default_value = True
    source_node = nodes.new("GeometryNodeCollectionInfo")
    source_node.location = (-330, -30)
    source_node.inputs["Collection"].default_value = source
    source_node.inputs["Separate Children"].default_value = True
    source_node.inputs["Reset Children"].default_value = True
    links.new(entrance.outputs["Geometry"], instance.inputs["Points"])
    links.new(source_node.outputs["Instances"], instance.inputs["Instance"])
    for index, (name, data_type, socket) in enumerate((("Variant", "INT", "Instance Index"),
                                                       ("Scale", "FLOAT", "Scale"),
                                                       ("SprayRotation", "FLOAT_VECTOR", "Rotation"))):
        value = nodes.new("GeometryNodeInputNamedAttribute")
        value.location = (-330, -230 - 140 * index)
        value.data_type = data_type
        value.inputs["Name"].default_value = name
        links.new(value.outputs["Attribute"], instance.inputs[socket])
    links.new(instance.outputs["Instances"], output.inputs["Geometry"])
    modifier = obj.modifiers.new("Preview full shoot geometry", "NODES")
    modifier.node_group = graph
    return obj
