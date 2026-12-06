"""Opposite leaf pairs on compound shoot modules and instanced branches."""

import math
import random

import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from cembra_hd_crown import annual_axis
from larch_growth import LarchMesh, sweep
from larch_hd_bark import node, organ_material, scalar, set_attribute
from larch_hd_crown import carrier, spray_nodes
from oak_geometry import Axis, GOLDEN_ANGLE, UP, frame
from sycamore_hd_leaf import FORMS, leaf_material, leaf_mesh
from uncinata_hd_crown import drive, insert_on_wood, select_points


COVER = "Couverture"
BRANCHING = "Rameaux fins"
YOUNG = "Jeunes feuilles"
SURFACE = "Microrelief"


def named(tree, name, kind, xy):
    attr = node(tree, "GeometryNodeInputNamedAttribute", xy, name)
    attr.data_type = kind
    attr.inputs["Name"].default_value = name
    return attr.outputs["Attribute"]


def lamina_group(bank, controls):
    tree = bpy.data.node_groups.new("EVORIA · Sycamore petioles and leaf pairs", "GeometryNodeTree")
    for direction in ("INPUT", "OUTPUT"):
        tree.interface.new_socket(name="Geometry", in_out=direction, socket_type="NodeSocketGeometry")
    start = node(tree, "NodeGroupInput", (-1120, 360))
    foliage = node(tree, "ShaderNodeValue", (-1150, -422), "Feuilles portées")
    young = node(tree, "ShaderNodeValue", (-1150, -655), "Proportion de jeunes limbes")
    for control, name in ((foliage, COVER), (young, YOUNG)):
        drive(control.outputs[0], controls, name)
    vertices = select_points(tree, start.outputs["Geometry"], "maple_pair_rank", foliage.outputs[0], -960,
                              "Activation des paires et pétioles")
    split = node(tree, "GeometryNodeSeparateGeometry", (-356, 300), "Séparer les points d’insertion")
    split.domain = "POINT"
    tree.links.new(vertices, split.inputs["Geometry"])
    tree.links.new(named(tree, "maple_seat", "FLOAT", (-645, 88)), split.inputs["Selection"])
    reference = node(tree, "GeometryNodeCollectionInfo", (-363, 620), "Bibliothèque de 16 limbes")
    reference.transform_space = "ORIGINAL"
    reference.inputs["Collection"].default_value = bank
    reference.inputs["Separate Children"].default_value = True
    reference.inputs["Reset Children"].default_value = True
    change = scalar(tree, "LESS_THAN", named(tree, "maple_youth_rank", "FLOAT", (-885, -640)), young.outputs[0],
                    (-595, -621), "Sélection par âge et exposition")
    choose = node(tree, "GeometryNodeSwitch", (-174, -335), "Cohortes de feuillage")
    choose.input_type = "INT"
    tree.links.new(change, choose.inputs["Switch"])
    for leaf, target, y in (("maple_mature_variant", "False", -812), ("maple_young_variant", "True", -1036)):
        tree.links.new(named(tree, leaf, "FLOAT", (-590,y)), choose.inputs[target])
    euler = node(tree, "FunctionNodeEulerToRotation", (-180, -10))
    tree.links.new(named(tree, "maple_blade_rotation", "FLOAT_VECTOR", (-450,-105)), euler.inputs["Euler"])
    instance = node(tree, "GeometryNodeInstanceOnPoints", (95, 335), "Limbes sur pétioles")
    instance.inputs["Pick Instance"].default_value = True
    for socket, key in ((split.outputs["Selection"], "Points"), (reference.outputs[0], "Instance"),
                        (choose.outputs[0], "Instance Index"), (euler.outputs[0], "Rotation"),
                        (named(tree, "maple_blade_scale", "FLOAT", (-146,-589)), "Scale")):
        tree.links.new(socket, instance.inputs[key])
    realize = node(tree, "GeometryNodeRealizeInstances", (326, 333), "Assembler le prototype de pousse")
    tree.links.new(instance.outputs[0], realize.inputs[0])
    result = node(tree, "GeometryNodeJoinGeometry", (541, 333))
    tree.links.new(realize.outputs[0], result.inputs[0])
    tree.links.new(split.outputs["Inverted"], result.inputs[0])
    end = node(tree, "NodeGroupOutput", (756, 330))
    tree.links.new(result.outputs[0], end.inputs[0])
    return tree


def shoot_group(controls):
    group = spray_nodes("EVORIA · Répartition des pousses de sycomore")
    source = next(n for n in group.nodes if n.type == "GROUP_INPUT")
    instances = next(n for n in group.nodes if n.type == "INSTANCE_ON_POINTS")
    level = node(group, "ShaderNodeValue", (-1250, 530), "Quantité de fins rameaux")
    drive(level.outputs[0], controls, BRANCHING)
    selected = select_points(group, source.outputs["Geometry"], "maple_branch_rank", level.outputs[0], -1230,
                             "Garder les pousses ancrées sélectionnées")
    group.links.new(selected, instances.inputs["Points"])
    return group


def shoot_leaves(mesh, traits, axis, band, rng):
    """Create one pair of petioles per node, with a quarter-turn to the next pair."""
    first, face = len(mesh.vertices), len(mesh.faces)
    sweep(mesh, axis, 8, .021, 0)
    support = BVHTree.FromPolygons(mesh.vertices[first:], [tuple(i-first for i in f) for f in mesh.faces[face:]])
    count = max(3, round(axis.lengths[-1]*8.9))
    turn = rng.uniform(-.31, .31)
    data = []
    for j in range(count):
        t = .16 + .78*(j + rng.uniform(.26,.65))/count
        p, tangent, radius = axis.at(t)
        across, face_up = frame(tangent)
        phase = turn + (math.pi/2)*j + rng.uniform(-.115,.115)
        line = across*math.cos(phase) + face_up*math.sin(phase)
        rank = rng.uniform(.11,.994)
        youth = rng.uniform(.13,1.0) + (.17 if band == 2 else -.10 if band == 0 else .03) - .22*t
        pair_id = len(traits) + len(data)
        for side in (-1, 1):
            radial = line*side
            start = insert_on_wood(p + radial * (.55*radius), (support,), .00019)
            reach = rng.uniform(.061,.128) * (1.11 - .20*t) * (1.08 if band == 2 else 1)
            direction = (radial * rng.uniform(.79,1.12) + tangent * rng.uniform(.15,.43)
                         + UP * rng.uniform(-.17,.23)).normalized()
            tip = start + direction*reach
            bend = start.lerp(tip, .54) + UP * reach * rng.uniform(.07,.17)
            radius0 = rng.uniform(.00135,.00220) * (1-.27*t)
            stalk = Axis.make("Leaf petiole", 5, ((*start, radius0), (*bend, radius0*.66), (*tip, radius0*.50)))
            base = len(mesh.vertices)
            sweep(mesh, stalk, 5, .033, 1 if rng.random() < .72 else 2)
            forward = (direction * .82 + tangent * .45 + UP*rng.uniform(-.32,.40)).normalized()
            width = forward.cross(UP)
            if width.length_squared < .00004:
                width, _ = frame(forward)
            width.normalize()
            width.rotate(Matrix.Rotation(rng.uniform(-.78,.78), 3, forward))
            rotation = Matrix((width, forward, width.cross(forward))).transposed().to_euler()
            leaf_scale = rng.uniform(.93,1.095)
            mature = 4 + band*4 + rng.randrange(4)
            fresh = rng.randrange(4)
            data.append((pair_id, base, len(mesh.vertices), tip, rotation, leaf_scale,
                         mature, fresh, youth, rank))
    traits.extend(data)


def prototype(index, modules, group, tissues, seed):
    rng = random.Random(seed + 1747 + index * 127)
    band = index // 4
    length = rng.uniform(.34,.55) if index % 4 >= 2 else rng.uniform(.285,.385)
    axis = annual_axis("Apical growth", Vector(), Vector((1,0,rng.uniform(-.06,.14))), length,
                       rng.uniform(.0034,.0049), rng)
    mesh, traits = LarchMesh(), []
    shoot_leaves(mesh, traits, axis, band, rng)
    branches = (1, 2, 1, 2)[index % 4]
    for j in range(branches):
        p, tangent, radius = axis.at(.26 + .34*j + rng.uniform(-.07,.08))
        angle = rng.uniform(.16,.76) + j*math.pi
        stress = Vector((0, math.cos(angle), .68*math.sin(angle)))
        heading = (tangent * .58 + stress + UP*rng.uniform(.09,.47)).normalized()
        lateral = annual_axis("Lateral growth", p, heading, max(.182, length*rng.uniform(.48,.72)),
                              max(.0018, radius*.77), rng)
        shoot_leaves(mesh, traits, lateral, band, rng)
    first = len(mesh.vertices)
    for _, _, _, tip, *_ in traits:
        mesh.point(tip)
    count = len(mesh.vertices)
    values = {key: [0.0]*count for key in ("maple_seat","maple_pair_id","maple_pair_rank","maple_youth_rank",
                                             "maple_mature_variant","maple_young_variant","maple_blade_scale")}
    rotations = [(0.,0.,0.)]*count
    for k, (pair, start, end, tip, rotation, scale, mature, fresh, youth, rank) in enumerate(traits, first):
        values["maple_pair_rank"][start:end] = [rank]*(end-start)
        for key, value in (("maple_seat",1),("maple_pair_id",pair+1),("maple_pair_rank",rank),
                           ("maple_youth_rank",youth),("maple_mature_variant",mature),("maple_young_variant",fresh),
                           ("maple_blade_scale",scale)):
            values[key][k] = value
        rotations[k] = rotation
    obj = mesh.object(f"Maple shoot {index+1:02d}", tissues, modules)
    for key, value in values.items():
        set_attribute(obj.data, key, value)
    set_attribute(obj.data, "maple_blade_rotation", rotations, "FLOAT_VECTOR")
    mod = obj.modifiers.new("Foliage on the modeled petioles", "NODES")
    mod.node_group = group
    obj.hide_render = True
    obj.hide_set(True)
    obj["nominal_length_m"] = length
    obj["needles"] = len(traits)
    obj["leaf_pairs"] = len(traits)//2
    obj["annual_axes"] = 1+branches
    return obj


def cover_sites(records, seed, density):
    rng = random.Random(seed + 5498)
    for record in records:
        axis = record.axis
        if axis.root or axis.dead or axis.order == 0:
            continue
        length = axis.lengths[-1]
        z = axis.points[0].z
        vigor = .86 + .24*math.sin(record.family*.92 + z*.31)**2
        if axis.order <= 2:
            count, begin, end = max(3, round(length*3.4*density)), .35, .998
        elif axis.order == 3:
            count, begin, end = max(3, round((1.10+length*4.3)*density*vigor)), .26, .997
        else:
            count, begin, end = max(2, round((1.28+length*4.55)*density*vigor)), .18, .995
        phase = rng.random()*math.tau
        for j in range(count):
            terminal = j == count-1
            t = end if terminal else begin + (end-begin)*(j+rng.uniform(.14,.92))/count
            p, tangent, radius = axis.at(t)
            across, vertical = frame(tangent)
            angle = phase+j*GOLDEN_ANGLE
            radial = across*math.cos(angle) + vertical*math.sin(angle)
            local = (tangent*rng.uniform(.55,1.05) + radial*(.21 if terminal else rng.uniform(.62,1.23))
                     + UP*rng.uniform(-.22,.39)).normalized()
            branch_rank = 0 if terminal or j%4 == 0 else rng.uniform(.16,.985)
            exposure = .57*min(1.0, math.hypot(p.x,p.y)/8.8) + .43*min(1.0,max(0., (p.z-6)/17))
            exposure += rng.uniform(-.13,.13)
            band = 0 if exposure>.64 else 2 if exposure<.31 else 1
            yield p+radial*(radius*.51), local, rng.uniform(-1.9,1.9), branch_rank, band


def crown(records, bank, modules, owner, controls, supports, seed, density):
    rng = random.Random(seed+844)
    leaf_skin = leaf_material()
    leaves = [leaf_mesh(i, leaf_skin, bank, seed) for i in range(len(FORMS))]
    tissues = (
        organ_material("Acer pseudoplatanus · Living woody shoots", "4d4636", "796b53", .73),
        organ_material("Acer pseudoplatanus · Green petioles", "556739", "859659", .66),
        organ_material("Acer pseudoplatanus · Rosy petioles", "644038", "936452", .67),
    )
    leaf_nodes = lamina_group(bank, controls)
    site_nodes = shoot_group(controls)
    templates = [prototype(i, modules, leaf_nodes, tissues, seed) for i in range(12)]
    bins = [([],[],[],[]) for _ in templates]
    omitted = 0
    for p, heading, turn, rank, band in cover_sites(records, seed, density):
        i = band*4 + rng.randrange(4)
        weight = rng.uniform(.94,1.095)
        p = insert_on_wood(p, supports, .00065, required=False)
        if p is None:
            omitted += 1
            continue
        points, rotations, scales, ranks = bins[i]
        lateral, up = frame(heading)
        c, s = math.cos(turn), math.sin(turn)
        basis = Matrix((heading, lateral*c + up*s, up*c - lateral*s))
        points.append(p)
        rotations.append(basis.transposed().to_euler())
        scales.append((weight,)*3)
        ranks.append(rank)
    for i, (points, rotations, scales, ranks) in enumerate(bins):
        obj = carrier(f"Crown · Shoot sites {i+1:02d}", owner, site_nodes, templates[i], points, rotations, scales)
        set_attribute(obj.data, "maple_branch_rank", ranks)
        obj["leaf_estimate"] = obj["needle_estimate"]
        del obj["needle_estimate"]
    total = sum(len(b[0]) for b in bins)
    blades = sum(len(b[0])*obj["needles"] for b, obj in zip(bins, templates, strict=True))
    axes = sum(len(b[0])*obj["annual_axes"] for b, obj in zip(bins, templates, strict=True))
    return {"shoot_sites": total, "leaves": blades, "annual_axes": axes, "leaf_variants": len(leaves),
            "shoot_prototypes": len(templates), "unsupported_sites_discarded": omitted}, templates
