"""Attached willow blades, review modules and matched cutout geometry."""

import math
import random

import bpy
from mathutils import Quaternion, Vector

from oak_geometry import MeshData, UP, frame
from willow_growth import axis, color_wind, wood_tube
from willow_materials import blade_profile, shoot_layout, SHOOT_LENGTH, SHOOT_WIDTH, SHOOT_ROOT, uv_in_tile


def blade(data, root, direction, normal, spec, variant, size, steps, wind):
    length, width = spec["length"] * size, spec["width"] * size
    across = direction.cross(normal).normalized()
    normal = across.cross(direction).normalized()
    roll_sign = -1 if variant % 2 else 1
    for side in (0, 1):
        tile = variant * 2 + side
        lift = -0.00028 if side else 0.0
        indices = []
        offset = len(data.vertices)
        for row in range(steps + 1):
            t = row / steps
            width_scale = float(blade_profile(t, spec))
            wave = (0.9 + 0.10 * math.cos(row * math.pi + variant)) if steps > 15 else 1.0
            half = 0.5 * width * width_scale * wave
            centreline = root + direction * (length * t)
            centreline += normal * (length * spec["curl"] * (0.31 * t - t ** 2) + lift)
            centreline += across * (roll_sign * width * 0.20 * math.sin(t * math.pi))
            columns = (0.0,) if row in (0, steps) else (-1.0, 0.0, 1.0)
            indices.append([])
            for fraction in columns:
                z = abs(fraction) * width * (0.13 + 0.11 * math.sin(4 * t + variant)) * width_scale
                z += abs(fraction) * length * 0.009 * math.sin(18 * t + 1.53 * fraction)
                data.vertices.append(centreline + across * (fraction * half) + normal * z)
                data.colors.append((*wind[:3], min(1, 0.17 + t * 0.82) if wind[0] else 0.0))
                indices[-1].append((offset, uv_in_tile(tile, 0.5 + 0.5 * fraction, t)))
                offset += 1
        for first, second in zip(indices, indices[1:]):
            if len(first) == 1:
                faces = [(first[0], second[1], second[0]), (first[0], second[2], second[1])]
            elif len(second) == 1:
                faces = [(first[0], first[1], second[0]), (first[1], first[2], second[0])]
            else:
                faces = [(first[c], first[c + 1], second[c + 1], second[c]) for c in range(2)]
            for face in faces:
                verts, uvs = zip(*(face[::-1] if side else face))
                data.face(verts, uvs)


def shoot_frame(item):
    direction = (item.points[-1] - item.points[0]).normalized()
    across, normal = frame(direction)
    # Avoid the perfectly vertical planes that expose cards in views from below.
    roll = (item.phase - 0.5) * 1.56 + 0.39 * math.sin(sum(map(ord, item.name)))
    rotation = Quaternion(direction, roll)
    return direction, rotation @ across, rotation @ normal


def shoot_geometry(blades, wood, item, variants, index, steps):
    forward, across, normal = shoot_frame(item)
    base = item.points[0]
    stems, leaves = shoot_layout(index, variants)
    scale = min(1.35, max(0.68, item.lengths[-1] / 0.53))

    def transform(position):
        x, y, z = position
        return base + scale * (across * x + forward * y + normal * z)

    for i, stem in enumerate(stems):
        start_radius = (0.0017 if i == 0 else 0.0012) * scale
        radii = [start_radius * (1.0 - 0.75 * j / (len(stem) - 1)) for j in range(len(stem))]
        twig = axis(f"{item.name}_shoot_{i}", 4, [(*transform(p), r) for p, r in zip(stem, radii)],
                    item.name, item.phase)
        wood_tube(wood, twig, 4, 0.082, material=0, ridges=0)
    for leaf in leaves:
        start, end = transform(leaf.start), transform(leaf.end)
        direction = (end - start).normalized()
        r = min(0.0065, 0.075 * variants[leaf.variant]["length"] * leaf.scale)
        origin = start + direction * r
        if steps > 10:
            petiole_end = origin + direction * 0.0007
            petiole = axis(item.name + "_petiole", 4, [(*start, 0.00039), (*petiole_end, 0.00026)], item.name, item.phase)
            wood_tube(wood, petiole, 4, 0.01, material=0, ridges=0)
        else:
            origin = start
        surface = Quaternion(direction, leaf.roll + (math.pi if leaf.reverse else 0)) @ normal
        surface = (surface - direction * surface.dot(direction)).normalized()
        blade(blades, origin, direction, surface, variants[leaf.variant], leaf.variant,
              leaf.scale * min(1.10, max(0.9, scale)), steps, color_wind(origin, item))
    return len(leaves)


def card_geometry(data, item, index, bent):
    forward, across, normal = shoot_frame(item)
    origin = item.points[0]
    scale = min(1.50, max(0.75, item.lengths[-1] / 0.53))
    columns = (-0.50, 0.0, 0.50) if bent else (-0.50, 0.50)
    rows = (-0.006, 0.24, 0.665) if bent else (-0.006, 0.665)
    offset = len(data.vertices)
    uv = []
    for y in rows:
        width = SHOOT_WIDTH * (0.79 + 0.21 * math.sin(math.pi * min(1, y / 0.665))) if bent else SHOOT_WIDTH
        for column in columns:
            x = column * width
            z = (0.04 * abs(column) - 0.13 * y ** 2) if bent else 0.0
            p = origin + scale * (forward * y + across * x + normal * z)
            data.vertices.append(p)
            data.colors.append(color_wind(p, item, max(0.02, y)))
            uv.append(uv_in_tile(index + 10, SHOOT_ROOT[0] + x / SHOOT_WIDTH, SHOOT_ROOT[1] + y / SHOOT_LENGTH))
    count = len(columns)
    for row in range(len(rows) - 1):
        for col in range(count - 1):
            v = row * count + col
            indices = (v, v + 1, v + count + 1, v + count)
            data.face(tuple(offset + j for j in indices), [uv[j] for j in indices])


def make_canopy(shoots, groups, materials, profile):
    rng = random.Random(profile["seed"] + 512)
    poses = []
    for item in shoots:
        style = rng.randrange(6)
        chance = rng.random()
        poses.append((item, style, chance, True))
        if item.points[0].z < 6.0:
            continue
        forward, across, normal = shoot_frame(item)
        stems, _ = shoot_layout(style, profile["leaves"])
        scale = min(1.50, max(0.75, item.lengths[-1] / 0.53))
        for index, start in enumerate(stems[0][1:4]):
            if index == 2 and rng.random() > 0.44:
                continue
            x, y, z = start
            hanging = -1 if index % 2 else 1
            origin = item.points[0] + scale * (across * x + forward * y + normal * z)
            along = (forward * rng.uniform(0.57, 1.01) + across * (hanging * rng.uniform(0.34, 1.02))
                     + normal * rng.uniform(-0.76, 0.76) + UP * rng.uniform(-0.33, 0.46)).normalized()
            length = rng.uniform(0.36, 0.66)
            terminal = origin + along * length
            lateral = axis(f"{item.name}_lateral_{index}", 4,
                           [(*origin, 0.00135), (*origin.lerp(terminal, 0.6), 0.00077), (*terminal, 0.00035)],
                           item.name, (item.phase + rng.uniform(-0.19, 0.19)) % 1)
            poses.append((lateral, rng.randrange(6), rng.random(), False))
    totals = []
    for level, group in enumerate(groups):
        blades, cards, stems = MeshData(), MeshData(), MeshData()
        leaf_count = card_count = 0
        for item, style, chance, base in poses:
            first_person = item.name.startswith("FirstPersonRecurve") and item.points[0].z < 5.35
            geometry = base and ((level == 0 and (first_person and chance < 0.72 or chance < 0.021)) or
                                 (level == 1 and first_person and chance < 0.13))
            if geometry:
                leaf_count += shoot_geometry(blades, stems, item, profile["leaves"], style, 5 if level == 0 else 4)
            else:
                if level == 2 and not base and chance > 0.78:
                    continue
                card_geometry(cards, item, style, bent=level == 0)
                card_count += 1
        if blades.faces:
            blades.object(f"WillowLeaves_LOD{level}", [materials["WillowBlade"]], group)
            stems.object(f"WillowLeafAxes_LOD{level}", [materials["WillowTwig"]], group)
        cards.object(f"WillowSprays_LOD{level}", [materials["WillowSpray"]], group, smooth=False)
        totals.append({"individual_limbs": leaf_count, "sprays": card_count})
    return totals


def morphology_library(group, materials, profile):
    sources = []
    for i, spec in enumerate(profile["leaves"]):
        data = MeshData()
        blade(data, Vector((0, 0, 0)), Vector((0, 1, 0)), UP, spec, i, 1.0, 62, (0, 0, 0, 0))
        leaf = data.object(f"SalixAlba_Leaf_{i + 1:02}", [materials["WillowBlade"]], group)
        leaf.asset_mark()
        sources.append(leaf)

    # Each point is an adjustable leaf attachment. The same library can be used
    # for close-up authoring without turning the main crown into one opaque mesh.
    twig = axis("WillowStudyShoot", 4, [(0, 0, 0, 0.0015), (0, 0.5, -0.04, 0.00035)])
    foliage, wood = MeshData(), MeshData()
    shoot_geometry(foliage, wood, twig, profile["leaves"], 3, 30)
    wood.object("SalixAlba_ShootSupport", [materials["WillowTwig"]], group).asset_mark()
    foliage.object("SalixAlba_ShootBlades", [materials["WillowBlade"]], group).asset_mark()

    stems, placements = shoot_layout(3, profile["leaves"])
    indexed = bpy.data.meshes.new("SalixAlba_Attachments")
    indexed.from_pydata([leaf.start for leaf in placements], [], [])
    variant = indexed.attributes.new("BladeVariant", "INT", "POINT")
    orientation = indexed.attributes.new("BladeRotation", "FLOAT_VECTOR", "POINT")
    for i, placement in enumerate(placements):
        direction = (Vector(placement.end) - Vector(placement.start)).normalized()
        rotation = Quaternion(direction, placement.roll) @ direction.to_track_quat("Y", "Z")
        variant.data[i].value = placement.variant
        orientation.data[i].vector = rotation.to_euler()
    assembly = bpy.data.objects.new("SalixAlba_EditableShoot", indexed)
    group.objects.link(assembly)
    library = bpy.data.collections.new("SalixAlba_LeafVariants")
    group.children.link(library)
    library.hide_render = library.hide_viewport = True
    for leaf in sources:
        library.objects.link(leaf)
        group.objects.unlink(leaf)

    graph = bpy.data.node_groups.new("Salix alba alternate blade placement", "GeometryNodeTree")
    graph.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    graph.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    input_node, output = graph.nodes.new("NodeGroupInput"), graph.nodes.new("NodeGroupOutput")
    instance = graph.nodes.new("GeometryNodeInstanceOnPoints")
    variants = graph.nodes.new("GeometryNodeCollectionInfo")
    variants.inputs["Collection"].default_value = library
    variants.inputs["Separate Children"].default_value = True
    variants.inputs["Reset Children"].default_value = True
    variant = graph.nodes.new("GeometryNodeInputNamedAttribute")
    variant.data_type = "INT"
    variant.inputs["Name"].default_value = "BladeVariant"
    rotation = graph.nodes.new("GeometryNodeInputNamedAttribute")
    rotation.data_type = "FLOAT_VECTOR"
    rotation.inputs["Name"].default_value = "BladeRotation"
    for node, location in ((input_node, (-560, 180)), (variants, (-560, 20)), (variant, (-560, -160)),
                           (rotation, (-560, -340)), (instance, (-210, 160)), (output, (35, 160))):
        node.location = location
    instance.inputs["Pick Instance"].default_value = True
    graph.links.new(input_node.outputs["Geometry"], instance.inputs["Points"])
    graph.links.new(variants.outputs["Instances"], instance.inputs["Instance"])
    graph.links.new(variant.outputs["Attribute"], instance.inputs["Instance Index"])
    graph.links.new(rotation.outputs["Attribute"], instance.inputs["Rotation"])
    graph.links.new(instance.outputs["Instances"], output.inputs["Geometry"])
    assembly.modifiers.new("Place the five leaf forms", "NODES").node_group = graph
    return twig
