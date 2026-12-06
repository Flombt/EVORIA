"""Paired needles, branched shoot modules and hooked cones for Pinus uncinata."""

import json
import math
import random

import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from cembra_hd_crown import annual_axis, needle, needle_material
from larch_growth import LarchMesh, sweep
from larch_hd_bark import linear_color, mix, node, organ_material, scalar, set_attribute, texture
from larch_hd_crown import carrier, spray_nodes
from oak_geometry import Axis, GOLDEN_ANGLE, MeshData, UP, frame, tube
from pine_details import scale as cone_scale


PAIR_SECTION = ((-.30, .33), (.30, .33), (.50, -.16), (-.50, -.16))
CROSS_SECTION = tuple((math.cos(math.tau*i/6), math.sin(math.tau*i/6)) for i in range(6))
COVER = "Aiguilles"
BRANCHING = "Rameaux fins"
SURFACE = "Microrelief"


def drive(socket, controls, name, property_name="default_value"):
    curve = socket.driver_add(property_name)
    variable = curve.driver.variables.new()
    variable.name, variable.type = "gain", "SINGLE_PROP"
    variable.targets[0].id = controls
    variable.targets[0].data_path = f"[{json.dumps(name, ensure_ascii=False)}]"
    curve.driver.expression = "gain"


def sheath(mesh, base, ray, across, length, radius):
    """A closed grey sleeve, buried at its base and common to both needles."""
    first = len(mesh.vertices)
    other = ray.cross(across)
    for location, taper in ((base, 1.0), (base + ray * length, .76)):
        for u, v in CROSS_SECTION:
            mesh.point(location + (across * u + other * v * .90) * (radius * taper))
    sides = len(CROSS_SECTION)
    for i in range(sides):
        j = (i + 1) % sides
        mesh.face((first + i, first + j, first + sides + j, first + sides + i),
                  ((i/sides, 0), ((i+1)/sides, 0), ((i+1)/sides, 1), (i/sides, 1)), 1)
    uv = tuple((.50 + .50*u, .50 + .50*v) for u, v in CROSS_SECTION)
    mesh.face(tuple(range(first + sides - 1, first - 1, -1)), uv[::-1], 1)
    mesh.face(tuple(range(first + sides, first + 2*sides)), uv, 1)


def insert_on_wood(point, supports, inset, *, required=True):
    nearby = []
    for surface in supports:
        hit, normal, _, distance = surface.find_nearest(point, .075)
        if hit is not None:
            if (point - hit).dot(normal) < -.00006:
                return point
            nearby.append((distance, surface, hit, normal))
    for _, surface, hit, normal in sorted(nearby, key=lambda match: match[0]):
        # Thin ends may be narrower than the normal inset used on the mature wood.
        for factor in (1.0, .50, .23, .09):
            seat = hit - normal * (inset * factor)
            check, outward, _, _ = surface.find_nearest(seat)
            if (seat-check).dot(outward) < -.000012:
                return seat
    if required:
        raise RuntimeError(f"No woody insertion near {tuple(point)}")
    return None


def fascicles(needles, wood, axis, rng, stage):
    first, face = len(wood.vertices), len(wood.faces)
    sweep(wood, axis, 8, .017, 0)
    support = BVHTree.FromPolygons(wood.vertices[first:], [tuple(i-first for i in poly) for poly in wood.faces[face:]])
    length = axis.lengths[-1]
    count = max(10, round(length * rng.uniform(252, 319)))
    phase = rng.random() * math.tau
    for i in range(count):
        t = .072 + .890 * (i + rng.uniform(.11, .89)) / count
        centre, tangent, radius = axis.at(t)
        left, up = frame(tangent)
        angle = phase + i * GOLDEN_ANGLE + rng.uniform(-.22, .22)
        radial = left * math.cos(angle) + up * math.sin(angle)
        ray = (radial * (rng.uniform(.90, 1.25) - .29 * t) + tangent * (.36 + .76 * t)).normalized()
        start = insert_on_wood(centre + radial * (.67 * radius), (support,), .00028)
        cross = ray.cross(radial).normalized()
        cross = (cross + ray.cross(cross) * rng.uniform(-.30, .30)).normalized()
        collar = rng.uniform(.0124, .0165)
        sheath(wood, start, ray, cross, collar, rng.uniform(.00089, .00113))
        shared = start + ray * (collar - .0015)
        young = (stage and t > .40) or (t > .80 and rng.random() < .39)
        reach = rng.uniform(.029, .056) * (.92 if young else 1.0)
        separation = rng.uniform(.061, .167)
        for sign in (-1, 1):
            spreading = cross * sign
            vector = (ray + spreading * separation * rng.uniform(.81, 1.22)).normalized()
            needle(needles, shared + spreading * rng.uniform(.00028, .00043), vector, spreading,
                   reach * rng.uniform(.92, 1.08), rng.uniform(.00095, .00146), rng.uniform(.027, .093),
                   int(young), profile=PAIR_SECTION, flat_face=2)
    tip, tangent, radius = axis.at(1)
    bud_length = rng.uniform(.0061, .0093)
    bud = Axis.make("Bud", 4, ((*tip, radius * .82), (*(tip + tangent * bud_length * .38), .00197),
                   (*(tip + tangent * bud_length * .83), .00105), (*(tip + tangent * bud_length), .00029)))
    sweep(wood, bud, 6, .004, 2)
    return count


def prototype(index, modules, leaf_materials, twig_materials, seed):
    rng = random.Random(seed + 83 * index + 495)
    length = rng.uniform(.263, .375) if index < 6 else rng.uniform(.403, .501)
    main = annual_axis("Apical shoot", Vector((0, 0, 0)), Vector((1, 0, rng.uniform(-.045, .12))),
                       length, rng.uniform(.0037, .0054), rng)
    wood, leaves = LarchMesh(), LarchMesh()
    pairs = fascicles(leaves, wood, main, rng, index in {2, 3, 7, 11})
    phase = rng.random() * math.tau
    first_order = (4, 5, 5, 4, 5, 4, 5, 6, 4, 5, 6, 5)[index]
    second_order = 0
    for i in range(first_order):
        t = .16 + .70 * (i + rng.uniform(.11, .91)) / first_order
        p, tangent, radius = main.at(t)
        angle = phase + i * GOLDEN_ANGLE
        around = Vector((0, math.cos(angle), .78 * math.sin(angle)))
        direction = (tangent * rng.uniform(.58, 1.08) + around * .90 + UP * rng.uniform(.11, .52)).normalized()
        extent = length * rng.uniform(.37, .68) * (1.07 - .35 * t)
        lateral = annual_axis("Lateral shoot", p, direction, extent, max(.00167, radius * .81), rng)
        pairs += fascicles(leaves, wood, lateral, rng, i == 2 and index % 3 == 1)
        if (index + i) % 3 != 0:
            p, tangent, radius = lateral.at(rng.uniform(.31, .62))
            right, _ = frame(tangent)
            heading = (tangent * .58 + (right if i % 2 else -right) * .65 + UP * .53).normalized()
            minor = annual_axis("Fine lateral", p, heading, extent * rng.uniform(.46, .71),
                                max(.00117, radius * .79), rng)
            pairs += fascicles(leaves, wood, minor, rng, i % 4 == 2 and index % 2 != 0)
            second_order += 1
    foliage_mesh = leaves.object(f"Uncinata needles {index+1:02} · paired", leaf_materials, modules)
    branch_mesh = wood.object(f"Uncinata wood {index+1:02} · shoot axes and sheaths", twig_materials, modules)
    foliage_mesh["fascicles"] = pairs
    foliage_mesh["needles"] = 2 * pairs
    foliage_mesh["needles_per_fascicle"] = 2
    branch_mesh["twig_axes"] = 1 + first_order + second_order
    branch_mesh["sheaths"] = pairs
    for obj in (foliage_mesh, branch_mesh):
        obj.hide_render = True
        obj.hide_set(True)
        obj["nominal_length_m"] = length
    return foliage_mesh, branch_mesh


def select_points(tree, geometry, rank, gain, x, title):
    field = node(tree, "GeometryNodeInputNamedAttribute", (x, -115), title)
    field.data_type = "FLOAT"
    field.inputs["Name"].default_value = rank
    selection = scalar(tree, "GREATER_THAN", field.outputs["Attribute"], gain, (x + 190, -65), title)
    delete = node(tree, "GeometryNodeDeleteGeometry", (x + 390, 152), title)
    delete.domain = "POINT"
    tree.links.new(geometry, delete.inputs["Geometry"])
    tree.links.new(selection, delete.inputs["Selection"])
    return delete.outputs["Geometry"]


def crown_group(controls):
    instancer = spray_nodes("EVORIA · Instanciation des pousses du pin à crochets")
    tree = bpy.data.node_groups.new("EVORIA · Rameaux et aiguilles du pin à crochets", "GeometryNodeTree")
    tree.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    tree.interface.new_socket(name="Spray", in_out="INPUT", socket_type="NodeSocketObject")
    tree.interface.new_socket(name="Twig", in_out="INPUT", socket_type="NodeSocketObject")
    tree.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    src = node(tree, "NodeGroupInput", (-970, 260))
    target = node(tree, "NodeGroupOutput", (951, 243))
    branching = node(tree, "ShaderNodeValue", (-790, -338), "Quantité de rameaux fins")
    leaves = node(tree, "ShaderNodeValue", (-200, -338), "Densité des aiguilles")
    for control, name in ((branching, BRANCHING), (leaves, COVER)):
        control.outputs[0].default_value = 1
        drive(control.outputs[0], controls, name)
    sites = select_points(tree, src.outputs["Geometry"], "uncinata_branch_rank", branching.outputs[0], -800,
                          "Suppléments de rameaux")
    leafy_sites = select_points(tree, sites, "uncinata_leaf_rank", leaves.outputs[0], -200,
                                "Couverture des rameaux")
    combine = node(tree, "GeometryNodeJoinGeometry", (718, 245))
    for y, points, source, title in ((310, leafy_sites, "Spray", "Paires d’aiguilles"),
                                      (70, sites, "Twig", "Bois, gaines et bourgeons")):
        instance = node(tree, "GeometryNodeGroup", (450, y), title)
        instance.node_tree = instancer
        tree.links.new(points, instance.inputs["Geometry"])
        tree.links.new(src.outputs[source], instance.inputs["Spray"])
        tree.links.new(instance.outputs["Geometry"], combine.inputs["Geometry"])
    tree.links.new(combine.outputs["Geometry"], target.inputs["Geometry"])
    return tree


def cover_sites(records, seed, density):
    """Retain a core of shoots and grow optional laterals on each viable axis."""
    rng = random.Random(seed + 943)
    for record in records:
        axis = record.axis
        if axis.root or axis.dead:
            continue
        length = axis.lengths[-1]
        height = axis.points[0].z
        if axis.order == 0:
            count, begin, end = 16, .888, .999
        elif axis.order == 1:
            count, begin, end = max(4, round(length * 4.0 * density)), .34, .991
        elif axis.order == 2:
            count, begin, end = max(4, round(length * 7.7 * density)), .26, .993
        else:
            vigor = .87 + .26 * math.sin(record.family * 1.36 + height * .63)**2
            count = max(4, round((2.3 + length * 7.7) * vigor * density))
            begin, end = .20, .994
        turn = rng.random() * math.tau
        for i in range(count):
            terminal = i == count - 1
            t = end if terminal else begin + (end - begin) * (i + rng.uniform(.12, .91)) / count
            p, tangent, radius = axis.at(t)
            right, up = frame(tangent)
            a = turn + i * GOLDEN_ANGLE + .068 * record.family
            radial = right * math.cos(a) + up * math.sin(a)
            sling = .26 if terminal else rng.uniform(.54, 1.26)
            aim = (tangent * rng.uniform(.62, 1.14) + radial * sling + UP * rng.uniform(.10, .68)).normalized()
            # Sink each new axis into its carrier so every insertion survives minor bark variation.
            seat = p + radial * radius * .51
            branch_rank = 0.0 if terminal or i % 4 == 0 else rng.uniform(.14, .99)
            leaf_rank = rng.uniform(.035, .995)
            yield seat, aim, rng.uniform(-1.9, 1.9), branch_rank, leaf_rank, axis.order


def hooked_cone(mesh, base, direction, outward, length, material, rng):
    right, up = frame(direction)
    radius = length * rng.uniform(.290, .338)
    axis = Axis.make("Cone axis", 4, [
        (*(base + direction * length * f + outward * radius * .24 * math.sin(math.pi*f)),
         max(.0007, radius * .53 * math.sin(math.pi*f)**.57))
        for f in (0., .14, .31, .52, .75, .91, 1.)
    ])
    tube(mesh, axis, 10, material=4)
    phase = rng.random() * math.tau
    for i in range(58):
        t = .067 + .885 * (i + rng.uniform(.13, .86)) / 58
        phi = i * GOLDEN_ANGLE + phase
        radial = right * math.cos(phi) + up * math.sin(phi)
        prominence = min(1.0, max(0.0, .50 + .50 * radial.dot(outward)))
        belly = math.sin(math.pi*t)**.62 * (1.16 - .40 * t)
        ledge = radius * belly * (.73 + .33 * prominence)
        place = base + direction * (length * t * .94) + outward * radius * (.26 * belly) + radial * ledge
        taper = max(.26, (.63 + .37 * math.sin(t * math.pi)) * (1 - .41 * t))
        cone_scale(mesh, place, direction, radial, length * (.076 + .112 * prominence) * taper,
                   radius * .84 * taper, length * .226 * taper, material,
                   hook=.12 + .67 * prominence**1.5, root_depth=ledge - radius * belly * .34)


def cones(records, collection, materials, supports, seed):
    rng = random.Random(seed + 8295)
    mesh = MeshData()
    candidates = [record for record in records if record.axis.order == 2 and not record.axis.root
                  and record.axis.points[-1].z > 3.8 and record.axis.lengths[-1] > .37]
    front = Vector((.59, -.80, 0))
    short_axes = [g for g in records if g.axis.order == 3 and not g.axis.root and 2.55 < g.axis.points[-1].z < 4.5
                  and g.axis.lengths[-1] > .29]
    witness = max(short_axes, key=lambda g: front.dot(g.axis.points[-1]) - .42 * abs(g.axis.points[-1].z - 3.6))
    candidates.append(witness)
    quantity = 0
    close = None
    for record in candidates:
        if record is not witness and rng.random() > .246:
            continue
        count = 1 if record is witness else rng.choices((1, 2, 3), (9, 4, 1))[0]
        for i in range(count):
            f = .92 if record is witness else .73 + .23 * (i + rng.uniform(.26, .75)) / count
            p, tangent, radius = record.axis.at(f)
            axis = (-UP * rng.uniform(.75, 1.23) - tangent * rng.uniform(.43, .81) + front * rng.uniform(.12, .40))
            axis.normalize()
            view_side = front if record is witness else Vector((p.x, p.y, 0))
            outward = (view_side - axis * axis.dot(view_side)).normalized()
            seat = insert_on_wood(p, supports, .00056)
            base = seat + axis * (radius * .82 + rng.uniform(.0030, .0056))
            peduncle = Axis.make("Short cone attachment", 4, ((*seat, min(radius * .72, .0028)), (*base, .0017)))
            tube(mesh, peduncle, 6)
            length = rng.uniform(.042, .068)
            maturity = 2 if record is witness else rng.choices((1, 2, 3), (3, 7, 1))[0]
            hooked_cone(mesh, base, axis, outward, length, maturity, rng)
            if record is witness and i == 0:
                close = base + axis * (.42 * length), outward, axis
            quantity += 1
    obj = mesh.object("Crown · Asymmetric hooked cones", materials, collection)
    obj["cone_count"] = quantity
    return obj, close


def cone_skin(name, dark, light, roughness):
    material = organ_material(name, dark, light, roughness)
    tree = material.node_tree
    coords = next(n for n in tree.nodes if n.type == "TEX_COORD")
    grain = texture(tree, coords.outputs["Object"], (1, 1, .61), 730, 2.0, (-320, -283), "Dry scale fibres")
    detail = node(tree, "ShaderNodeBump", (500, -215), "Umbos and scale grain")
    detail.inputs["Strength"].default_value = .58
    detail.inputs["Distance"].default_value = .00035
    tree.links.new(grain, detail.inputs["Height"])
    bsdf = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    tree.links.new(detail.outputs["Normal"], bsdf.inputs["Normal"])
    uv = node(tree, "ShaderNodeSeparateXYZ", (-330, -100), "Scale face coordinates")
    tree.links.new(coords.outputs["UV"], uv.inputs[0])
    wing = scalar(tree, "SUBTRACT", uv.outputs["X"], .50, (-140, -90))
    wing = scalar(tree, "ABSOLUTE", wing, 0, (45, -90))
    edge = scalar(tree, "MULTIPLY_ADD", wing, 2.4, (231, -85), "Scale margins")
    edge.node.inputs[2].default_value = -.12
    centre = bsdf.inputs["Base Color"].links[0].from_socket
    skin = mix(tree, edge, centre, linear_color(dark), (538, 65), "Darker wood where scales overlap")
    tree.links.new(skin, bsdf.inputs["Base Color"])
    return material


def foliage(records, modules, crown, organs, controls, supports, seed, density):
    rng = random.Random(seed + 521)
    leaf_materials = (
        needle_material("Pinus uncinata · Established needles", "183521", "356740", "5a8749", "657969",
                        wax_strength=.14, roughness=.46, translucency=.24),
        needle_material("Pinus uncinata · Current-year needles", "2a491d", "527a34", "88a654", "82936e",
                        wax_strength=.14, roughness=.43, translucency=.24),
    )
    twig_materials = (
        organ_material("Pinus uncinata · Brown young bark", "3e3330", "776354", .74),
        organ_material("Pinus uncinata · Persistent grey sheath", "393630", "615a51", .79),
        organ_material("Pinus uncinata · Bud scales", "45372d", "876e53", .68),
    )
    cone_materials = (
        twig_materials[0],
        cone_skin("Pinus uncinata · Young purple cones", "3e3237", "705c62", .69),
        cone_skin("Pinus uncinata · Mature brown cones", "432f22", "7c573c", .66),
        cone_skin("Pinus uncinata · Dry older cones", "4b413e", "81766d", .77),
        organ_material("Pinus uncinata · Dark cone rachis", "251c16", "3e2e24", .82),
    )
    group = crown_group(controls)
    twig_socket = next(s for s in group.interface.items_tree if s.name == "Twig")
    prototypes = [prototype(i, modules, leaf_materials, twig_materials, seed) for i in range(12)]
    bins = [([], [], [], [], []) for _ in prototypes]
    close = None
    best = math.inf
    skipped_sites = 0
    for p, heading, turn, branch, leaf, order in cover_sites(records, seed, density):
        index = rng.randrange(6) + (6 if rng.random() < (.75 if order < 3 else .47) else 0)
        strength = rng.uniform(.91, 1.10)
        p = insert_on_wood(p, supports, .00062, required=False)
        if p is None:
            skipped_sites += 1
            continue
        points, rotations, scales, branch_ranks, leaf_ranks = bins[index]
        right, up = frame(heading)
        right, up = right * math.cos(turn) + up * math.sin(turn), up * math.cos(turn) - right * math.sin(turn)
        rotations.append(Matrix((heading, right, up)).transposed().to_euler())
        scales.append((strength, strength, strength))
        points.append(p)
        branch_ranks.append(branch)
        leaf_ranks.append(leaf)
        score = (p - Vector((2.3, -3.2, 3.66))).length_squared
        if score < best:
            best = score
            close = p + heading * (.64 * prototypes[index][0]["nominal_length_m"] * strength), heading
    needles = twigs = 0
    for i, ((points, rotations, scales, branch, leaf), (leaves, wood)) in enumerate(zip(bins, prototypes, strict=True)):
        obj = carrier(f"Crown · Shoot sites {i+1:02}", crown, group, leaves, points, rotations, scales)
        getattr(obj.modifiers[0].properties.inputs, twig_socket.identifier).value = wood
        set_attribute(obj.data, "uncinata_branch_rank", branch)
        set_attribute(obj.data, "uncinata_leaf_rank", leaf)
        needles += len(points) * leaves["needles"]
        twigs += len(points) * wood["twig_axes"]
    cone_obj, eye = cones(records, organs, cone_materials, supports, seed)
    count = sum(len(items[0]) for items in bins)
    return {"sprays": count, "needles": needles, "fascicles": needles // 2, "twig_axes": twigs,
            "cone_count": cone_obj["cone_count"], "prototypes": len(prototypes),
            "unsupported_sites_discarded": skipped_sites}, close, eye
