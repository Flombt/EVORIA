"""Compound spruce shoots with single needles, anchored pegs and terminal growth."""

from dataclasses import dataclass
import math
import random

import bpy
from mathutils import Quaternion, Vector
from mathutils.bvhtree import BVHTree

from cembra_hd_crown import annual_axis, needle
from larch_growth import LarchMesh, sweep
from larch_hd_bark import linear_color, mix, node, organ_material, ramp, scalar, set_attribute, texture
from oak_geometry import Axis, GOLDEN_ANGLE, UP, frame
from uncinata_hd_crown import drive, insert_on_wood, select_points


COVER = "Densité des aiguilles"
BRANCHING = "Rameaux secondaires"
VOLUME = "Épaisseur des masses"
SPRING = "Proportion printanière"
EXTENSION = "Longueur des jeunes pousses"
COLOUR = "Variations chromatiques"
ROUGHNESS = "Rugosité des aiguilles"
GRAIN = "Microrelief de l’écorce"
FLAKES = "Écailles soulevées"
SEED_CONTROL = "Graine de génération"
SECTION = ((0, .51), (.47, .01), (0, -.49), (-.47, -.02))
RINGS = (((0, .63), (.50, 1.0)), ((0, .64), (.42, 1.0), (.76, .74)),
         ((0, .55), (.30, .96), (.61, .83)))
MORPHOLOGIES = (
    ("Draping", 5, (-.91, -.36), (.40, .52)),
    ("Lateral", 6, (-.48, .33), (.35, .50)),
    ("Ascending", 4, (-.22, .47), (.25, .39)),
)


@dataclass(frozen=True)
class Spray:
    wood: bpy.types.Object
    needles: bpy.types.Object
    spring_wood: bpy.types.Object
    spring_needles: bpy.types.Object
    summer_wood: bpy.types.Object
    summer_needles: bpy.types.Object


def needle_skin(name, colors, controls, *, tender):
    material = bpy.data.materials.new(f"Picea abies · {name}")
    material.diffuse_color = linear_color(colors[1])
    material.use_nodes = True
    tree = material.node_tree
    tree.nodes.clear()
    coords = node(tree, "ShaderNodeTexCoord", (-1100, 130))
    varied = node(tree, "ShaderNodeValue", (-1100, 470), "Pigment variation")
    varied.outputs[0].default_value = 1.0
    drive(varied.outputs[0], controls, COLOUR)
    pigment = texture(tree, coords.outputs["Object"], (1, 1.16, 1.03), 20.0, 2.5,
                      (-900, 410), "Growth and exposure within the spray")
    instance = node(tree, "ShaderNodeObjectInfo", (-900, 690))
    bias = scalar(tree, "MULTIPLY", instance.outputs["Random"], .24, (-670, 690))
    signal = scalar(tree, "MULTIPLY_ADD", pigment, .62, (-680, 400))
    signal.node.inputs[2].default_value = -.43
    signal = scalar(tree, "ADD", signal, bias, (-470, 450))
    signal = scalar(tree, "MULTIPLY", signal, varied.outputs[0], (-270, 450))
    signal = scalar(tree, "ADD", signal, .55, (-74, 450))
    green = ramp(tree, signal, zip((.20, .55, .89), colors, strict=True), (135, 480), "Cohort pigment")
    uv = node(tree, "ShaderNodeSeparateXYZ", (-900, 68))
    tree.links.new(coords.outputs["UV"], uv.inputs[0])
    lane = scalar(tree, "SUBTRACT", uv.outputs["X"], .750, (-665, 70))
    lane = scalar(tree, "ABSOLUTE", lane, 0, (-470, 70))
    band = scalar(tree, "SUBTRACT", lane, .074, (-275, 70))
    band = scalar(tree, "ABSOLUTE", band, 0, (-75, 70))
    band = scalar(tree, "LESS_THAN", band, .020, (110, 75), "Fine paired stomatal rows on the faces")
    wax = texture(tree, coords.outputs["UV"], (15, 196, 1), 1.0, 2.0, (-670, -220), "Cuticle and stomatal pits")
    pale = scalar(tree, "MULTIPLY", wax, band, (310, 60))
    pale = scalar(tree, "MULTIPLY", pale, .15 if tender else .21, (495, 60))
    green = mix(tree, pale, green, linear_color("b0bf91" if tender else "839487"), (684, 450), "Fine whitish lines")
    rough = node(tree, "ShaderNodeValue", (304, -160), "Dry cuticle roughness")
    rough.outputs[0].default_value = .43
    drive(rough.outputs[0], controls, ROUGHNESS)
    gloss = scalar(tree, "ADD", rough.outputs[0], .04 if tender else .0, (500, -160))
    detail = node(tree, "ShaderNodeBump", (690, -220), "Submillimetre cuticle grain")
    detail.inputs["Strength"].default_value = .29
    detail.inputs["Distance"].default_value = .000055
    tree.links.new(wax, detail.inputs["Height"])
    cuticle = node(tree, "ShaderNodeBsdfPrincipled", (934, 530), "Needle cuticle")
    cuticle.inputs["Specular IOR Level"].default_value = .22 if tender else .24
    for socket, key in ((green, "Base Color"), (gloss, "Roughness"), (detail.outputs["Normal"], "Normal")):
        tree.links.new(socket, cuticle.inputs[key])
    translucent = node(tree, "ShaderNodeBsdfTranslucent", (940, 70), "Scattering through living tissue")
    tree.links.new(green, translucent.inputs[0])
    surface = node(tree, "ShaderNodeMixShader", (1240, 510))
    surface.inputs[0].default_value = .23 if tender else .15
    tree.links.new(cuticle.outputs[0], surface.inputs[1])
    tree.links.new(translucent.outputs[0], surface.inputs[2])
    out = node(tree, "ShaderNodeOutputMaterial", (1460, 505))
    tree.links.new(surface.outputs[0], out.inputs["Surface"])
    if "Thickness" in out.inputs:
        out.inputs["Thickness"].default_value = .00059 if tender else .00083
    return material


def skins(controls):
    old = needle_skin("Established deep needles", ("244b2c", "3a6938", "558048"), controls, tender=False)
    middle = needle_skin("Established exposed needles", ("325c32", "4e7e42", "6b9450"), controls, tender=False)
    spring = needle_skin("Light spring needles", ("638a40", "85a74c", "afc674"), controls, tender=True)
    summer = needle_skin("Hardened current-year needles", ("426735", "62894a", "829e57"), controls, tender=False)
    wood = organ_material("Picea abies · Ochre twig and woody sterigmata", "47392b", "675442", .74)
    bud = organ_material("Picea abies · Scaled buds", "553723", "976543", .71)
    young_wood = organ_material("Picea abies · Soft first-year axis", "626437", "8e944e", .62)
    summer_wood = organ_material("Picea abies · Hardened first-year axis", "654834", "90714a", .71)
    return (old, middle, spring, summer), (wood, bud, young_wood, summer_wood)


def sterigma(mesh, root, tip, width):
    direction = (tip - root).normalized()
    side, other = frame(direction)
    first = len(mesh.vertices)
    for centre, radius in ((root, width), (tip, width * .75)):
        for i in range(3):
            angle = i * math.tau / 3
            mesh.point(centre + radius * (side * math.cos(angle) + other * math.sin(angle)))
    for i in range(3):
        j = (i+1) % 3
        mesh.face((first+i, first+j, first+3+j, first+3+i), ((0,0),(1,0),(1,1),(0,1)), 0)
    mesh.face((first+2, first+1, first), ((0,0),(.5,1),(1,0)), 0)
    mesh.face((first+3, first+4, first+5), ((0,0),(1,0),(.5,1)), 0)


def needle_rows(wood, leaves, axis, rng, *, young=False, growth=None):
    """Seat one needle at each spiral leaf cushion. Return counts per cohort."""
    first, face = len(wood.vertices), len(wood.faces)
    sweep(wood, axis, 8, .013 if young else .019)
    support = BVHTree.FromPolygons(wood.vertices[first:], [
        tuple(index - first for index in poly) for poly in wood.faces[face:]
    ])
    length = axis.lengths[-1]
    count = max(8, round(length * (rng.uniform(722, 926) if young else rng.uniform(609, 791))))
    phase = rng.random() * math.tau
    midwinter_boundary = rng.uniform(.59, .73)
    counts = [0, 0]
    if young:
        origin, heading, _ = axis.at(0)
        wood_delta, leaf_delta = growth
        wood_delta.extend(heading * (.55 * max(0, (p - origin).dot(heading))) for p in wood.vertices[first:])
    for i in range(count):
        t = .072 + .895 * (i + rng.uniform(.13, .87)) / count
        p, tangent, radius = axis.at(t)
        side, vertical = frame(tangent)
        angle = phase + i * GOLDEN_ANGLE + rng.uniform(-.17, .17)
        radial = side * math.cos(angle) + vertical * math.sin(angle)
        outward = radial + vertical * .14 * math.sin(angle + .42)
        advance = (.98 + .47 * t) if young else (.51 + .64 * t)
        ray = (outward * rng.uniform(.76, 1.12) + tangent * advance).normalized()
        seat = insert_on_wood(p + radial * (radius * .54), (support,), .00019)
        peg = p + radial * (radius + rng.uniform(.00032, .00051)) + tangent * rng.uniform(.00040, .00078)
        length_mm = rng.uniform(9.4, 17.5) if young else rng.uniform(11.9, 24.7)
        width_mm = rng.uniform(.89, 1.48) if young else rng.uniform(1.09, 1.87)
        bend = rng.uniform(.056, .155) if young else rng.uniform(.008, .088)
        form = 2 if young else 1 if bend > .058 else 0
        cohort = int(not young and t > midwinter_boundary)
        start = len(leaves.vertices)
        sterigma(wood, seat, peg, width_mm * .00053)
        needle(leaves, seat.lerp(peg, .83), ray, radial, length_mm * .001, width_mm * .001, bend,
               cohort, profile=SECTION, flat_face=-1, rings=RINGS[form])
        if young:
            displacement = heading * (.55 * max(0, (p - origin).dot(heading)))
            wood_delta.extend([displacement] * 6)
            leaf_delta.extend([displacement] * (len(leaves.vertices) - start))
        counts[cohort] += 1
    return counts


def grow_year(old_axis, adult, aged, season_wood, season_leaf, rng, growth, *, terminal):
    counts = needle_rows(adult, aged, old_axis, rng)
    tip, tangent, width = old_axis.at(1)
    heading = (tangent + UP * rng.uniform(-.17, .24)).normalized()
    if terminal:
        length = rng.uniform(.064, .103) * min(1.23, max(.65, old_axis.lengths[-1] * 4.1))
        new_axis = annual_axis("Current-year extension", tip - tangent * .002, heading, length * .65,
                               max(.00073, width * 1.19), rng)
        young = sum(needle_rows(season_wood, season_leaf, new_axis, rng, young=True, growth=growth))
        tip, tangent, width = new_axis.at(1)
        target, size = season_wood, rng.uniform(.0030, .0044)
    else:
        young = 0
        target, size = adult, rng.uniform(.0041, .0057)
    bud = Axis.make("Bud", 4, (
        (*(tip - tangent * .0006), max(width, .00076)),
        (*(tip + tangent * size * .39), max(.00090, width * .91)),
        (*(tip + tangent * size), .00021),
    ))
    first = len(target.vertices)
    sweep(target, bud, 5, .004, 1)
    if terminal:
        growth[0].extend([heading * (.55 * length * .65)] * (len(target.vertices) - first))
    return (*counts, young)


def length_key(obj, deltas, controls):
    if len(deltas) != len(obj.data.vertices):
        raise ValueError(f"Growth field and mesh disagree on {obj.name}")
    obj.shape_key_add(name="Short growth")
    extended = obj.shape_key_add(name="Extended first-year growth")
    extended.slider_min, extended.slider_max = 0.0, 1.0
    for point, delta in zip(extended.data, deltas, strict=True):
        point.co += delta
    drive(extended, controls, EXTENSION, "value")


def hardened_copy(obj, woody_color, modules):
    duplicate = obj.copy()
    duplicate.name = obj.name.replace("spring", "summer")
    modules.objects.link(duplicate)
    duplicate.material_slots[0].link = "OBJECT"
    duplicate.material_slots[0].material = woody_color
    return duplicate


def prototype(index, modules, surfaces, controls, seed):
    group, variant = divmod(index, 4)
    label, laterals, pitch, span = MORPHOLOGIES[group]
    number = index + 1
    rng = random.Random(seed + 2749 + index * 149)
    leaf_skin, twig_skin = surfaces
    wood, leaves, extension, fresh = (LarchMesh() for _ in range(4))
    growth = ([], [])
    length = rng.uniform(*span)
    heading = Vector((1, rng.uniform(-.09, .09), rng.uniform(-.10, .12))).normalized()
    axis = annual_axis("Apical shoot", Vector((0,0,0)), heading, length, rng.uniform(.0036, .0054), rng)
    shoots = [(axis, True)]
    for i in range(laterals + (variant % 2)):
        t = .087 + .84 * (i + rng.uniform(.15, .81)) / (laterals + (variant % 2))
        p, tangent, radius = axis.at(t)
        vertical = rng.uniform(*pitch)
        flank = -1 if i % 2 == variant % 2 else 1
        aim = (tangent * rng.uniform(.30, .90) + Vector((0, flank * rng.uniform(.59, .93), vertical))).normalized()
        reach = length * rng.uniform(.39, .87) * (1.09 - .48*t)
        fork = annual_axis("Lateral shoot", p, aim, reach, max(.00159, radius * .74), rng)
        shoots.append((fork, (i + variant) % 4 != 0))
        if (i + variant) % 4 != 1:
            q, heading, width = fork.at(rng.uniform(.31, .75))
            aim = (heading * .54 + Vector((.44, -flank * .39, rng.uniform(-.49, .69)))).normalized()
            tip = annual_axis("Short subordinate twig", q, aim, reach * rng.uniform(.43, .71),
                              max(.00113, width * .77), rng)
            shoots.append((tip, (i + variant) % 3 != 0))
    counts = [0, 0, 0]
    for shoot, is_terminal in shoots:
        counts = [a + b for a, b in zip(counts, grow_year(shoot, wood, leaves, extension, fresh, rng, growth,
                                                        terminal=is_terminal), strict=True)]
    stem, bud, new_stem, hardened_stem = twig_skin
    deep, middle, spring, summer = leaf_skin
    kind = f"Spruce {number:02} · {label}"
    adult_wood = wood.object(kind + " mature axes and pegs", (stem, bud), modules)
    adult_leaves = leaves.object(kind + " established needles", (deep, middle), modules)
    young_wood = extension.object(kind + " spring axes and pegs", (new_stem, bud), modules)
    young_leaves = fresh.object(kind + " spring needles", (spring,), modules)
    for obj, deltas in ((young_wood, growth[0]), (young_leaves, growth[1])):
        length_key(obj, deltas, controls)
    adult_wood["twig_axes"] = len(shoots)
    adult_wood["sterigmata"] = adult_leaves["needles"] = sum(counts[:2])
    adult_leaves["deep_needles"], adult_leaves["medium_needles"] = counts[:2]
    young_wood["twig_axes"] = sum(will_extend for _, will_extend in shoots)
    young_wood["sterigmata"] = young_leaves["needles"] = counts[2]
    summer_wood = hardened_copy(young_wood, hardened_stem, modules)
    summer_leaves = hardened_copy(young_leaves, summer, modules)
    for obj in (adult_wood, adult_leaves, young_wood, young_leaves, summer_wood, summer_leaves):
        obj.hide_render = True
        obj.hide_set(True)
        obj["nominal_length_m"] = length
    return Spray(adult_wood, adult_leaves, young_wood, young_leaves, summer_wood, summer_leaves)


def named_field(tree, name, kind, xy):
    attr = node(tree, "GeometryNodeInputNamedAttribute", xy, name)
    attr.data_type = kind
    attr.inputs["Name"].default_value = name
    return attr.outputs["Attribute"]


def control(tree, controls, key, xy):
    gain = node(tree, "ShaderNodeValue", xy, key)
    gain.outputs[0].default_value = controls[key]
    drive(gain.outputs[0], controls, key)
    return gain.outputs[0]


def rotation_field(tree, controls):
    change = control(tree, controls, VOLUME, (-540, -280))
    seed = control(tree, controls, SEED_CONTROL, (-540, -550))
    orientation = named_field(tree, "spray_rotation", "FLOAT_VECTOR", (-540, -60))
    basis = node(tree, "FunctionNodeEulerToRotation", (-320, -42), "Shoot orientation on its host axis")
    tree.links.new(orientation, basis.inputs[0])
    angle = scalar(tree, "SUBTRACT", change, 1.0, (-335, -280))
    increment = named_field(tree, "spruce_spread_angle", "FLOAT", (-532, -435))
    angle = scalar(tree, "MULTIPLY", angle, increment, (-135, -278))
    spread = node(tree, "FunctionNodeAxisAngleToRotation", (83, -240), "Open or close the angle of the lateral")
    axis = named_field(tree, "spruce_spread_axis", "FLOAT_VECTOR", (-132, -477))
    tree.links.new(axis, spread.inputs["Axis"])
    tree.links.new(angle, spread.inputs["Angle"])
    combine = node(tree, "FunctionNodeRotateRotation", (293, -55))
    tree.links.new(basis.outputs[0], combine.inputs["Rotation"])
    tree.links.new(spread.outputs[0], combine.inputs["Rotate By"])
    rng = node(tree, "FunctionNodeRandomValue", (82, -580), "Stable variation about the shoot axis")
    rng.data_type = "FLOAT"
    rng.inputs["Min"].default_value, rng.inputs["Max"].default_value = -.28, .28
    tree.links.new(named_field(tree, "spruce_id", "INT", (-332, -685)), rng.inputs["ID"])
    tree.links.new(seed, rng.inputs["Seed"])
    twist = node(tree, "FunctionNodeAxisAngleToRotation", (307, -375), "Roll without moving the base")
    twist.inputs["Axis"].default_value = (1, 0, 0)
    tree.links.new(rng.outputs["Value"], twist.inputs["Angle"])
    rotate = node(tree, "FunctionNodeRotateRotation", (520, -42))
    rotate.rotation_space = "LOCAL"
    tree.links.new(combine.outputs[0], rotate.inputs["Rotation"])
    tree.links.new(twist.outputs[0], rotate.inputs["Rotate By"])
    return rotate.outputs[0]


def summer_points(tree, geometry, proportion):
    rank = named_field(tree, "spruce_spring_rank", "FLOAT", (-785, 350))
    bright = scalar(tree, "GREATER_THAN", rank, proportion, (-580, 350), "Keep sites whose growth has hardened")
    choice = scalar(tree, "SUBTRACT", 1.0, bright, (-391, 270))
    prune = node(tree, "GeometryNodeDeleteGeometry", (-370, 425))
    prune.domain = "POINT"
    tree.links.new(geometry, prune.inputs["Geometry"])
    tree.links.new(choice, prune.inputs["Selection"])
    return prune.outputs["Geometry"]


def emitter_group(name, controls, kind):
    tree = bpy.data.node_groups.new(f"EVORIA · Picea · {name}", "GeometryNodeTree")
    tree.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    tree.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    names = ("Spring axis", "Spring needles", "Summer axis", "Summer needles") if kind == "young" else ("Shoot",)
    for component in names:
        tree.interface.new_socket(name=component, in_out="INPUT", socket_type="NodeSocketObject")
    src = node(tree, "NodeGroupInput", (-1740, 815))
    branching = control(tree, controls, BRANCHING, (-1730, 80))
    sites = select_points(tree, src.outputs["Geometry"], "spruce_branch_rank", branching, -1510, "Branching")
    if kind == "young":
        spring = control(tree, controls, SPRING, (-1070, 490))
        bright = select_points(tree, sites, "spruce_spring_rank", spring, -810, "Spring growth")
        hardened = summer_points(tree, sites, spring)
        woody = bright, hardened
    else:
        woody = (sites,)
    if kind != "wood":
        density = control(tree, controls, COVER, (-295, 308))
        foliage = tuple(select_points(tree, points, "spruce_leaf_rank", density, -237 + 90*i, "Needle density")
                        for i, points in enumerate(woody))
    if kind == "young":
        populations = woody[0], foliage[0], woody[1], foliage[1]
    else:
        populations = woody if kind == "wood" else foliage
    orientation = rotation_field(tree, controls)
    scale = named_field(tree, "spray_scale", "FLOAT_VECTOR", (530, -508))
    union = node(tree, "GeometryNodeJoinGeometry", (1315, 720))
    for i, (population, component) in enumerate(zip(populations, names, strict=True)):
        y = 880 - 240*i
        info = node(tree, "GeometryNodeObjectInfo", (550, y), component)
        info.inputs["As Instance"].default_value = True
        tree.links.new(src.outputs[component], info.inputs["Object"])
        instance = node(tree, "GeometryNodeInstanceOnPoints", (930, y), component)
        for socket, key in ((info.outputs["Geometry"], "Instance"), (population, "Points"),
                            (orientation, "Rotation"), (scale, "Scale")):
            tree.links.new(socket, instance.inputs[key])
        tree.links.new(instance.outputs[0], union.inputs[0])
    out = node(tree, "NodeGroupOutput", (1524, 720))
    tree.links.new(union.outputs[0], out.inputs[0])
    return tree


def cover_sites(records, seed, density):
    rng = random.Random(seed + 953)
    for guide in records:
        axis = guide.axis
        if axis.root or axis.dead:
            continue
        length = axis.lengths[-1]
        height = axis.points[0].z
        if axis.order == 0:
            number, first = 152.0, .842
        elif axis.order == 1:
            number, first = length * 3.15 + 1.11, .26
        elif axis.order == 2:
            number, first = length * 2.32 + .95, .282
        else:
            number, first = length * 2.01 + .74, .237
        amount = max(1, math.floor(number * density + rng.random()))
        phase = rng.random() * math.tau
        last_lateral = .997 if axis.order == 0 else .893
        for i in range(amount):
            tip = i == amount - 1
            if tip:
                t = .9995 if axis.order == 0 else .953 + .033 * rng.random()
            else:
                t = first + (last_lateral - first) * (i + rng.uniform(.18, .77)) / (amount - 1)
            p, tangent, radius = axis.at(t)
            side, vertical = frame(tangent)
            angle = phase + i * GOLDEN_ANGLE
            radial = side * math.cos(angle) + vertical * math.sin(angle)
            downweight = .39 if axis.order >= 2 and height < 20.5 else .13
            divergence = rng.uniform(.76, 1.37) if axis.order == 0 else .44 if tip else .91
            heading = (tangent * rng.uniform(.87, 1.24) + radial * divergence
                       + UP * rng.uniform(-downweight, .29)).normalized()
            if axis.order and tip and height < 20:
                heading = (heading + UP * rng.uniform(.02, .38)).normalized()
            if heading.z < -.26 and height < 23:
                group = 0
            elif height > 24 or heading.z > .26:
                group = 2
            else:
                group = 1
            width = rng.uniform(.91, 1.10)
            turn = rng.uniform(-.48, .48)
            euler = (heading.to_track_quat("X", "Z") @ Quaternion((1, 0, 0), turn)).to_euler()
            swing = tangent.cross(heading)
            spread = math.acos(max(-1., min(1., tangent.dot(heading))))
            bud_exposure = max(0.0, min(1.0, .51 + .4 * (p.z / 30)
                                        + .23 * math.sin(guide.family * 1.6 + .51 * p.z)))
            spring = max(.01, min(.999, rng.uniform(.10, 1.0) + .37 * (.52 - bud_exposure)))
            branching = 0.0 if tip or (axis.order < 3 and i % 3 == 0) else rng.uniform(.18, .99)
            yield (p + radial * (.43 * radius), group * 4 + rng.randrange(4), euler, (width,) * 3,
                   swing.normalized(), spread, branching, rng.uniform(.03, .999), spring)


def foliage(records, library, wood, foliage_owner, young, controls, supports, seed, density):
    mesh_channels = (
        ("spray_rotation", "FLOAT_VECTOR"), ("spray_scale", "FLOAT_VECTOR"),
        ("spruce_spread_axis", "FLOAT_VECTOR"), ("spruce_spread_angle", "FLOAT"),
        ("spruce_branch_rank", "FLOAT"), ("spruce_leaf_rank", "FLOAT"),
        ("spruce_spring_rank", "FLOAT"), ("spruce_id", "INT"),
    )
    surfaces = skins(controls)
    templates = [prototype(i, library, surfaces, controls, seed) for i in range(12)]
    sites = [[] for _ in templates]
    skipped = 0
    for index, (point, variant, *fields) in enumerate(cover_sites(records, seed, density)):
        seat = insert_on_wood(point, supports, .00043, required=False)
        if seat is None:
            skipped += 1
            continue
        sites[variant].append((seat, *fields, index))
    groups = (
        (wood, "Twig wood", emitter_group("Established twig axes", controls, "wood")),
        (foliage_owner, "Established needles", emitter_group("Established needles", controls, "leaves")),
        (young, "Current-year growth", emitter_group("Terminal spring and summer cohorts", controls, "young")),
    )
    stats = dict(shoot_sites=0, needles=0, deep_needles=0, medium_needles=0, spring_needles=0,
                 current_year_needles=0, twig_axes=0, current_year_axes=0, prototypes=len(templates),
                 unseated_proposals=skipped)
    for i, (spray, positions) in enumerate(zip(templates, sites, strict=True)):
        if not positions:
            continue
        points, *data = zip(*positions, strict=True)
        mesh = bpy.data.meshes.new(f"Picea · Supported shoot sites {i+1:02}")
        mesh.from_pydata(points, [], [])
        for (attr, dtype), values in zip(mesh_channels, data, strict=True):
            set_attribute(mesh, attr, values, dtype)
        seeds = (
            (spray.wood,), (spray.needles,),
            (spray.spring_wood, spray.spring_needles, spray.summer_wood, spray.summer_needles),
        )
        for (owner, label, tree), objects in zip(groups, seeds, strict=True):
            obj = bpy.data.objects.new(f"Crown · Shoot sites {i+1:02} · {label}", mesh)
            owner.objects.link(obj)
            modifier = obj.modifiers.new(label, "NODES")
            modifier.node_group = tree
            inputs = [sock for sock in tree.interface.items_tree
                      if sock.item_type == "SOCKET" and sock.in_out == "INPUT" and sock.socket_type == "NodeSocketObject"]
            for socket, template in zip(inputs, objects, strict=True):
                getattr(modifier.properties.inputs, socket.identifier).value = template
        number = len(points)
        bright = sum(point[7] <= controls[SPRING] for point in positions)
        stats["shoot_sites"] += number
        stats["twig_axes"] += spray.wood["twig_axes"] * number
        stats["current_year_axes"] += spray.spring_wood["twig_axes"] * number
        stats["needles"] += (spray.needles["needles"] + spray.spring_needles["needles"]) * number
        stats["deep_needles"] += spray.needles["deep_needles"] * number
        stats["medium_needles"] += spray.needles["medium_needles"] * number + (number - bright) * spray.spring_needles["needles"]
        stats["spring_needles"] += bright * spray.spring_needles["needles"]
        stats["current_year_needles"] += number * spray.spring_needles["needles"]
    return stats, templates
