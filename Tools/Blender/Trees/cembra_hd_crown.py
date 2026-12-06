"""Fascicles of five needles on instanced, multi-cohort stone-pine shoots."""

import math
import random

import bpy
from mathutils import Matrix, Vector

from larch_growth import LarchMesh, sweep
from larch_hd_bark import linear_color, mix, node, ramp, scalar, texture
from larch_hd_crown import carrier, spray_nodes
from oak_geometry import Axis, GOLDEN_ANGLE, MeshData, UP, frame, tube
from pine_details import scale as cone_scale


def needle_material(name, shade, mid, light, wax, *, wax_strength=.34, roughness=.37, translucency=.28):
    material = bpy.data.materials.new(name)
    material.diffuse_color = linear_color(mid)
    material.use_nodes = True
    tree = material.node_tree
    tree.nodes.clear()
    coords = node(tree, "ShaderNodeTexCoord", (-1040, 100))
    pigment = texture(tree, coords.outputs["Object"], (1.0, 1.0, .66), 48, 2.3, (-824, 320), "Chlorophyll variation")
    obj = node(tree, "ShaderNodeObjectInfo", (-1030, 550))
    shift = scalar(tree, "MULTIPLY", obj.outputs["Random"], .24, (-640, 570), "Shoot variation")
    variation = scalar(tree, "ADD", pigment, shift, (-418, 390))
    green = ramp(tree, variation, ((.20, shade), (.58, mid), (.87, light)), (-188, 455),
                 "Needle pigment by cohort")
    uv = node(tree, "ShaderNodeSeparateXYZ", (-818, -30))
    tree.links.new(coords.outputs["UV"], uv.inputs[0])
    strip = scalar(tree, "SUBTRACT", uv.outputs["X"], .756, (-616, -18), "Centre of each inner face")
    strip = scalar(tree, "ABSOLUTE", strip, 0, (-422, -12))
    strip = scalar(tree, "LESS_THAN", strip, .076, (-222, -22), "Longitudinal stomatal band")
    strip = scalar(tree, "MULTIPLY", strip, wax_strength, (-37, -37))
    colour = mix(tree, strip, green, linear_color(wax), (164, 430), "Pale inner faces")
    gloss = scalar(tree, "MULTIPLY_ADD", pigment, .19, (163, -20), "Cuticle roughness")
    gloss.node.inputs[2].default_value = roughness
    leaf = node(tree, "ShaderNodeBsdfPrincipled", (460, 485), "Needle cuticle")
    leaf.inputs["Specular IOR Level"].default_value = .29
    tree.links.new(colour, leaf.inputs["Base Color"])
    tree.links.new(gloss, leaf.inputs["Roughness"])
    transmission = node(tree, "ShaderNodeBsdfTranslucent", (451, -90), "Transmitted light")
    tree.links.new(colour, transmission.inputs["Color"])
    combined = node(tree, "ShaderNodeMixShader", (770, 375))
    combined.inputs[0].default_value = translucency
    tree.links.new(leaf.outputs[0], combined.inputs[1])
    tree.links.new(transmission.outputs[0], combined.inputs[2])
    output = node(tree, "ShaderNodeOutputMaterial", (1000, 375))
    tree.links.new(combined.outputs[0], output.inputs["Surface"])
    return material


def needle(mesh, base, ray, outward, length, width, flex, material, *,
           profile=((0.0, .57), (.5, -.235), (-.5, -.235)), flat_face=1,
           rings=((0.0, .60), (.39, 1.0), (.74, .77))):
    """Sweep a closed needle section and reserve UV lanes for the wax bands."""
    bend = (outward * .36 - UP * .64) * flex
    side = ray.cross(outward)
    if side.length_squared < 1e-8:
        side, _ = frame(ray)
    side.normalize()
    initial = len(mesh.vertices)
    sides = len(profile)
    for t, taper in rings:
        tangent = (ray + bend * (2 * t)).normalized()
        across = (side - tangent * side.dot(tangent)).normalized()
        inside = tangent.cross(across)
        p = base + (ray * t + bend * t * t) * length
        span = width * taper
        for u, v in profile:
            mesh.point(p + across * (span * u) + inside * (span * v))
    tip = len(mesh.vertices)
    mesh.point(base + (ray + bend) * length)
    mesh.face(tuple(range(initial, initial + sides)), tuple((i * .19, 0) for i in range(sides)), material)
    for j in range(sides):
        k = (j+1) % sides
        u, v = (.024, .429) if j == flat_face else (.527, .974)
        for i in range(len(rings) - 1):
            p = initial + sides*i
            lower, upper = rings[i][0], rings[i+1][0]
            mesh.face((p+j, p+j+sides, p+k+sides, p+k), ((u, lower), (u, upper), (v, upper), (v, lower)), material)
        p = initial + sides * (len(rings) - 1)
        last = rings[-1][0]
        mesh.face((p+j, tip, p+k), ((u, last), ((u+v)*.5, 1), (v, last)), material)


def annual_axis(name, base, heading, length, size, rng):
    side, _ = frame(heading)
    arch = rng.uniform(.020, .123)
    drift = rng.uniform(-.090, .095)
    guides = []
    for t, radius in ((0.0, 1.0), (.25, .79), (.59, .53), (.86, .32), (1., .17)):
        point = base + length * (heading * t + UP * arch * t**1.8 + side * drift * math.sin(t * math.pi))
        guides.append((*point, size * radius))
    return Axis.make(name, 3, guides)


def fascicles(mesh, axis, rng, stage, crowd):
    sweep(mesh, axis, 8, .026)
    length = axis.lengths[-1]
    count = max(11, round(length * rng.uniform(154, 196) * crowd))
    turn = rng.random() * math.tau
    for i in range(count):
        t = .096 + .872 * (i + rng.uniform(.08, .93)) / count
        p, tangent, radius = axis.at(t)
        left, up = frame(tangent)
        phase = i * GOLDEN_ANGLE + turn + rng.uniform(-.26, .26)
        radial = left * math.cos(phase) + up * math.sin(phase)
        heading = (radial * (rng.uniform(.82, 1.34) - .30 * t) + tangent * (.53 + .77 * t)).normalized()
        base = p + radial * radius * .77
        fresh = stage or (t > .68 and rng.random() < .72)
        if fresh and i % 3 == 0:
            sheath = Axis.make("Young fascicle collar", 4, ((*base, .00086), (*(base + heading * .0024), .00056)))
            sweep(mesh, sheath, 5, .012, 3)
        cross, upp = frame(heading)
        clock = rng.random() * math.tau
        central_length = rng.uniform(.044, .073 if fresh else .077)
        splay = rng.uniform(.080, .225) + .038 * (1 - t)
        for n in range(5):
            theta = clock + n * math.tau / 5 + rng.uniform(-.19, .19)
            director = cross * math.cos(theta) + upp * math.sin(theta)
            vector = (heading + director * splay * rng.uniform(.70, 1.38)).normalized()
            reach = min(.080, max(.040, central_length * rng.uniform(.90, 1.12)))
            needle(mesh, base + director * rng.uniform(.00017, .00052), vector, director,
                   reach, rng.uniform(.00076, .00120), rng.uniform(.052, .135), 2 if fresh else 1)
    tip, lead, radius = axis.at(1)
    bud_length = rng.uniform(.0061, .0100)
    bud = Axis.make("Terminal bud", 4, ((*tip, radius * .86),
                   (*(tip + lead * (.37 * bud_length)), .0020), (*(tip + lead * (bud_length * .81)), .00089),
                   (*(tip + lead * bud_length), .00026)))
    sweep(mesh, bud, 7, .0031, 3)
    return count


def prototype(index, modules, materials, seed):
    rng = random.Random(seed + 83 * index + 495)
    # Compact tips and longer branchlets share five-needle fascicles and distinct cohorts.
    length = rng.uniform(.305, .412) if index < 5 else rng.uniform(.422, .523)
    main = annual_axis("Annual leader", Vector(), Vector((1, 0, rng.uniform(-.035, .043))),
                       length, rng.uniform(.0037, .00485), rng)
    mesh = LarchMesh()
    total = fascicles(mesh, main, rng, index in {2, 8}, 1.04)
    branch_count = (3, 4, 3, 4, 4, 4, 5, 3, 4, 5)[index]
    phase = rng.random() * math.tau
    for i in range(branch_count):
        t = .20 + .61 * (i + rng.uniform(.13, .86)) / branch_count
        p, forward, size = main.at(t)
        angle = phase + i * GOLDEN_ANGLE
        around = Vector((0, math.cos(angle), .77 * math.sin(angle)))
        direction = (forward * rng.uniform(.56, 1.01) + around + UP * rng.uniform(.04, .39)).normalized()
        extent = length * rng.uniform(.33, .61) * (1.02 - .30 * t)
        child = annual_axis("Annual lateral", p, direction, extent, max(.0018, size * .72), rng)
        total += fascicles(mesh, child, rng, i == branch_count - 1 and index % 3 == 1, rng.uniform(.83, 1.14))
    obj = mesh.object(f"Cembra shoot {index + 1:02} · fascicles", materials, modules)
    obj["spray_length_m"] = length
    obj["fascicles"] = total
    obj["needles"] = 5 * total
    obj["needles_per_fascicle"] = 5
    return obj


def cover_sites(records, seed, density):
    """Attach sites by order and vigour, leaving only the shaded innermost wood exposed."""
    rng = random.Random(seed + 943)
    for record in records:
        axis = record.axis
        if axis.root or axis.dead or not axis.order:
            continue
        length = axis.lengths[-1]
        height = axis.points[0].z
        family_vigour = .84 + .28 * math.sin(1.70 * record.family + height * .37)**2
        if axis.order == 1:
            count, begin, end, size = max(3, round(length * 2.65 * density * family_vigour)), .29, .98, (.31, .54)
        elif axis.order == 2:
            count, begin, end, size = max(2, round(length * 4.65 * density * family_vigour)), .27, .99, (.29, .51)
        else:
            count, begin, end, size = max(2, round((1.12 + length * 4.40) * density * family_vigour)), .32, .998, (.24, .45)
        for i in range(count):
            terminal = i == count - 1
            t = end if terminal else begin + (end - begin) * (i + rng.uniform(.11, .83)) / count
            p, tangent, _ = axis.at(t)
            side = UP.cross(tangent).normalized()
            vertical = tangent.cross(side)
            azimuth = (i * GOLDEN_ANGLE + .66 * record.family) % math.tau
            direction = (tangent * rng.uniform(.63, 1.06) + UP * rng.uniform(.02, .38) +
                         (side * math.cos(azimuth) + vertical * math.sin(azimuth)) * (.25 if terminal else rng.uniform(.56, 1.04))).normalized()
            yield p, direction, rng.uniform(*size), rng.uniform(-1.06, 1.06), height, record


def conifer_cone(mesh, base, direction, length, maturity, rng):
    radius = length * rng.uniform(.329, .377)
    right, up = frame(direction)
    core = Axis.make("Cone core", 3, [(*(base + direction * length * f), max(.0009, radius * (math.sin(math.pi*f)**.57) * .79))
                                    for f in (0., .14, .31, .52, .75, .91, 1.)])
    tube(mesh, core, 12, material=maturity)
    phase = rng.random() * math.tau
    for i in range(52):
        t = .075 + .90 * (i + rng.uniform(.16, .86)) / 52
        phi = i * GOLDEN_ANGLE + phase
        radial = math.cos(phi) * right + math.sin(phi) * up
        r = radius * math.sin(t * math.pi)**.64 * (1.12 - .27 * t)
        point = base + direction * (length * t * .91) + radial * (r * .90)
        taper = max(.38, (.88 + .21 * math.sin(t * math.pi)) * (1 - .35 * t))
        cone_scale(mesh, point, direction, radial, length * .048 * taper,
                   radius * .77 * taper, length * .185 * taper, maturity)


def closed_cones(records, collection, materials, seed):
    rng = random.Random(seed + 8295)
    mesh = MeshData()
    attached = []
    candidates = [record for record in records if record.axis.order == 2 and not record.axis.root
                  and record.axis.points[-1].z > 9.40 and record.axis.lengths[-1] > .40]
    front = Vector((.66, -.75, 0))
    witness = max(candidates, key=lambda record: front.dot(record.axis.points[-1]) - .57 * abs(record.axis.points[-1].z - 10.1))
    for record in candidates:
        if record is not witness and rng.random() > .245:
            continue
        rail = record.axis
        count = 3 if record is witness else rng.choices((1, 2, 3), (6, 4, 1))[0]
        for i in range(count):
            f = .48 + .45 * (i + rng.uniform(.17, .83)) / count
            point, tangent, radius = rail.at(f)
            axis = (tangent * rng.uniform(.29, .74) + UP * rng.uniform(.52, 1.00)).normalized()
            seat = point + axis * (radius * .94 + .0054)
            neck = Axis.make("Cone attachment", 3, ((*point, min(.0039, radius * .66)), (*seat, .0026)))
            tube(mesh, neck, 7)
            length = rng.uniform(.051, .079)
            maturity = 1 if record is witness and i == 1 else rng.choices((1, 2, 3), (5, 2, 3))[0]
            conifer_cone(mesh, seat, axis, length, maturity, rng)
            attached.append((seat + axis * (.42 * length), record is witness))
    obj = mesh.object("Crown · Closed seed cones", materials, collection)
    obj["cone_count"] = len(attached)
    return obj, next(p for p, visible in attached if visible)


def foliage(records, modules, collection, organs, materials, cone_materials, seed, density):
    rng = random.Random(seed + 521)
    group = spray_nodes("EVORIA · Pinus cembra shoot instancing")
    prototypes = [prototype(i, modules, materials, seed) for i in range(10)]
    bins = [([], [], []) for _ in prototypes]
    close = None
    best = math.inf
    for p, direction, length, turn, height, record in cover_sites(records, seed, density):
        index = rng.randrange(5) + (5 if length > .370 else 0)
        proto = prototypes[index]
        points, rotations, scales = bins[index]
        right, up = frame(direction)
        right, up = right * math.cos(turn) + up * math.sin(turn), up * math.cos(turn) - right * math.sin(turn)
        rotation = Matrix((direction, right, up)).transposed()
        points.append(p)
        rotations.append(rotation.to_euler())
        strength = (1.05 if height > 7.5 else .99) * rng.uniform(.92, 1.17)
        s = min(1.28, max(.68, length / proto["spray_length_m"]))
        scales.append((s, strength, strength * rng.uniform(.91, 1.10)))
        score = (p - Vector((2.3, -3.2, 5.3))).length_squared
        if score < best:
            best = score
            close = p + direction * .21, direction
    for i, (points, rotations, scales) in enumerate(bins):
        carrier(f"Crown · Fascicle sprays {i + 1:02}", collection, group, prototypes[i], points, rotations, scales)
        prototypes[i].hide_set(True)
        prototypes[i].hide_render = True
    cone_obj, eye = closed_cones(records, organs, cone_materials, seed)
    count = sum(len(items[0]) for items in bins)
    needles = sum(len(items[0]) * proto["needles"] for items, proto in zip(bins, prototypes, strict=True))
    return {"sprays": count, "needles": needles, "fascicles": needles // 5, "cone_count": cone_obj["cone_count"],
            "prototypes": len(prototypes)}, close, eye
