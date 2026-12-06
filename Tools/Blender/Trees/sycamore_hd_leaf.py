"""Editable five-lobed sycamore leaves with a thin surface and integrated vein relief."""

from collections import Counter
from dataclasses import dataclass
import math
import random

import bpy
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

from larch_hd_bark import linear_color, mix, node, scalar, set_attribute, texture


@dataclass(frozen=True)
class Form:
    name: str
    size: float
    width: float
    flex: float
    twist: float
    age: float
    chipped: bool = False


FORMS = (
    Form("Young erect", .097, .94, .72, .6, .12),
    Form("Young broad", .105, 1.09, .65, -.45, .16),
    Form("Young cupped", .101, 1.00, 1.38, -.11, .13),
    Form("Young asymmetric", .111, .95, .72, .95, .22),
    Form("Sun rounded", .124, 1.08, .73, -.34, .50),
    Form("Sun deep sinuses", .138, .96, .65, .18, .63),
    Form("Sun bowed", .140, .99, 1.18, -.35, .57),
    Form("Sun lobes unequal", .130, 1.08, .88, .61, .65),
    Form("Mid-crown narrow", .137, .89, .78, -.30, .67),
    Form("Mid-crown broad", .143, 1.13, .52, .12, .68),
    Form("Mid-crown rippled", .133, 1.03, 1.13, 1.25, .71),
    Form("Mid-crown nicked", .145, .99, .75, -.56, .76, True),
    Form("Shade thin", .145, 1.07, .42, .20, .87),
    Form("Shade drooping", .147, 1.03, 1.48, -.65, .88),
    Form("Shade broad", .156, 1.10, .67, .18, .90),
    Form("Shade folded rim", .140, .95, 1.17, .88, .85, True),
)

# The tip indices follow the two basal, two lateral and one median veins around the margin.
HALF = (
    (0, 0), (.115, -.080), (.249, -.082), (.387, -.028), (.496, .082), (.548, .195),
    (.434, .227), (.324, .286), (.401, .374), (.526, .448), (.628, .549), (.659, .672),
    (.620, .809), (.514, .736), (.410, .697), (.302, .640), (.221, .555), (.244, .707),
    (.264, .843), (.181, .984), (.012, 1.121),
)
TIPS = (5, 12, 20, 28, 35)


def margin(form, rng):
    landmarks = (*HALF, *((-x, y) for x, y in reversed(HALF[1:-1])))
    offset = rng.uniform(-.061, .061)
    basal, lateral, median = (rng.uniform(.91, 1.09) for _ in range(3))
    mark = []
    sinus_depth = rng.uniform(.91,1.08)
    for i, (x, y) in enumerate(landmarks):
        breadth = basal if y < .30 else lateral if y < .76 else median
        x_new = x * form.width * breadth + offset * y**2
        y_new = y + .083 * form.twist * x * (.45 + .55*y) + .022 * math.sin(7*x + 5*y) * y
        if i in {7,16,24,33}:
            x_new, y_new = x_new*sinus_depth, y_new*sinus_depth
        mark.append(Vector((x_new, y_new)))
    outline, anchor = [], {}
    for i, (start, end) in enumerate(zip(mark, mark[1:] + mark[:1], strict=True)):
        anchor[i] = len(outline)
        outline.append(start)
        edge = end - start
        if i in {0, 1, len(mark) - 2, len(mark) - 1}:
            outline.append(start.lerp(end, .5))
            continue
        outward = Vector((edge.y, -edge.x)).normalized()
        fraction = rng.uniform(.34, .57)
        cut = rng.uniform(.011, .027)
        if form.chipped and i == (10 if form.twist < 0 else 31):
            cut *= -2.2
        if edge.length > .110 and i not in TIPS:
            outline.append(start.lerp(end, fraction*.63) + outward*cut*.37)
        outline.extend((start.lerp(end, fraction) + outward*cut,
                        start.lerp(end, .79) - outward*rng.uniform(.005, .020)))
    return outline, [anchor[i] for i in TIPS]


def inside(point, outline):
    x, y = point
    crossings = 0
    for a, b in zip(outline, outline[1:] + outline[:1], strict=True):
        if (a.y > y) != (b.y > y) and x < a.x + (b.x-a.x) * (y-a.y) / (b.y-a.y):
            crossings += 1
    return bool(crossings % 2)


def vein_layout(outline, tips):
    points = list(outline)
    edges = []
    ribs = ([], [])
    for j, end in enumerate(tips):
        apex = outline[end]
        side = Vector((apex.y, -apex.x))
        station = [0]
        for t in (.23, .42, .60, .76, .895):
            station.append(len(points))
            points.append(apex*t + side * (.039 * math.sin(math.pi*t) * (-1)**j))
        station.append(end)
        for i, (a, b) in enumerate(zip(station, station[1:])):
            edges.append((a, b))
            ribs[0].append((points[a], points[b], 1 - .125*i))
        for i in (1, 2, 3, 4):
            point = points[station[i]]
            wing = side.normalized() * (.023 - .0028*i)
            for shoulder in (point+wing, point-wing):
                if inside(shoulder, outline):
                    points.append(shoulder)
        for n, (s, jump) in enumerate(((2, 8), (3, 6), (4, 3))):
            start = station[s]
            for sense in (-1, 1):
                last = (end + jump*sense) % len(outline)
                a, b = points[start], points[last]
                if all(inside(a.lerp(b, t), outline) for t in (.28, .56, .84)):
                    edges.append((start, last))
                    ribs[1].append((a, b, .88 - .12*n))
    for row in range(-1, 10):
        for col in range(-7, 8):
            p = Vector((col*.119 + .021*(row % 2), row*.122 + .017))
            if inside(p, outline):
                points.append(p)
    vertices, _, faces, _, _, _ = delaunay_2d_cdt(points, edges, [list(range(len(outline)))], 1, .00012, False)
    return vertices, faces, ribs


def relief_at(point, segments, width):
    intensity = 0
    for a, b, gauge in segments:
        line = b-a
        t = min(1., max(0., (point-a).dot(line) / line.length_squared))
        delta = (point-a-line*t).length
        intensity = max(intensity, gauge * math.exp(-(delta / (width * gauge))**2))
    return intensity


def leaf_mesh(index, materials, library, seed):
    form = FORMS[index]
    rng = random.Random(seed + 317 * index)
    outline, tips = margin(form, rng)
    points, faces, (major, minor) = vein_layout(outline, tips)
    top, bottom, values, palms, laterals, co = [], [], [], [], [], []
    for p in points:
        x, y = p
        veins = relief_at(p, major, .023)
        second = relief_at(p, minor, .014)
        flex = form.flex * (.077*y - .198*y*y + .137*abs(x) - .097*x*x)
        twist = form.twist * (.103*x*y + .021*math.sin(9*y - 5*x)*abs(x))
        waves = .018*math.sin(10.2*y + 7.1*x)*abs(x) + .006*math.sin(27*x - 7*y)*min(.55, y*y+x*x)
        surface = flex + twist + waves
        thickness = form.size * (.00121 + .0063*veins + .0021*second)
        z = surface * form.size
        top.append((x*form.size, y*form.size, z + thickness*.28))
        bottom.append((x*form.size, y*form.size, z - thickness*.72))
        values.append(max(.88*veins, .54*second))
        palms.append(veins)
        laterals.append(second)
        co.append((x, y, surface))
    directed = Counter((a, b) for f in faces for a, b in zip(f, f[1:] + f[:1], strict=True))
    count = len(points)
    backs = [tuple(i + count for i in reversed(f)) for f in faces]
    edge = [(b, a, a+count, b+count) for a, b in directed if not directed.get((b, a))]
    name = f"Maple Lamina {index+1:02d} · {form.name}"
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(top + bottom, [], [*faces, *backs, *edge], shade_flat=False)
    if mesh.validate():
        raise RuntimeError(f"Invalid leaf triangulation for {name}")
    mesh.update()
    layer_thickness(mesh)
    set_attribute(mesh, "maple_coords", co*2, "FLOAT_VECTOR")
    set_attribute(mesh, "maple_veins", values*2)
    set_attribute(mesh, "maple_palmate", palms*2)
    set_attribute(mesh, "maple_secondary", laterals*2)
    set_attribute(mesh, "maple_age", [form.age] * (2*count))
    set_attribute(mesh, "maple_back", [0.0]*count + [1.0]*count)
    insertion = min(range(count), key=lambda i: points[i].length_squared)
    markers = [0.0] * (2*count)
    markers[insertion] = index + 1.0
    set_attribute(mesh, "maple_lamina_marker", markers)
    mesh.materials.append(materials)
    obj = bpy.data.objects.new(name, mesh)
    library.objects.link(obj)
    obj.hide_render = True
    obj["vein_axes"] = 5
    obj["blade_length_m"] = max(p[1] for p in top) - min(p[1] for p in top)
    obj["contour_landmarks"] = len(outline)
    obj["geometric_triangles"] = 2*len(faces) + 2*len(edge)
    return obj


def layer_thickness(mesh):
    """Expose the actual blade thickness to EEVEE's thin-slab lighting model."""
    middle = len(mesh.vertices)//2
    thickness = [mesh.vertices[i].co.z - mesh.vertices[i+middle].co.z for i in range(middle)]
    set_attribute(mesh, "maple_thickness_m", thickness*2)


def leaf_material():
    material = bpy.data.materials.new("Acer pseudoplatanus · Living leaf")
    material.diffuse_color = linear_color("487a3b")
    material.use_nodes = True
    material.thickness_mode = "SLAB"
    material.use_thickness_from_shadow = False
    outer = material.node_tree
    outer.nodes.clear()
    tree = bpy.data.node_groups.new("EVORIA · Sycamore pigments and transmission", "ShaderNodeTree")
    for name, tint in (("Exposed green", "4b783a"), ("Young green", "739c48"), ("Underleaf green", "648b59"),
                       ("Vascular green", "839f60")):
        socket = tree.interface.new_socket(name=name, in_out="INPUT", socket_type="NodeSocketColor")
        socket.default_value = linear_color(tint)
    for name, value in (("Translucence", .37), ("Vein visibility", .59), ("Cuticle roughness", .53), ("Fine relief", .47)):
        socket = tree.interface.new_socket(name=name, in_out="INPUT", socket_type="NodeSocketFloat")
        socket.default_value, socket.min_value, socket.max_value = value, 0, 1
    tree.interface.new_socket(name="Surface", in_out="OUTPUT", socket_type="NodeSocketShader")
    src = node(tree, "NodeGroupInput", (-1280, -448))
    outputs = {}
    for i, field in enumerate(("coords", "veins", "age", "back", "palmate", "secondary")):
        attr = node(tree, "ShaderNodeAttribute", (-1280, 618 - 195*i), field)
        attr.attribute_name = f"maple_{field}"
        outputs[field] = attr.outputs["Vector" if field == "coords" else "Fac"]
    coords = outputs["coords"]
    chlorophyll = texture(tree, coords, (1.1, 1., 1.), 5.2, 2.8, (-1024, 680), "Chlorophyll fields")
    fine = texture(tree, coords, (1., 1., 1.1), 146, 2.0, (-1024, 382), "Cuticle microrelief")
    shade = scalar(tree, "MULTIPLY", outputs["age"], .72, (-1002, -69), "Leaf age")
    mature = mix(tree, shade, src.outputs["Young green"], src.outputs["Exposed green"], (-747, -46), "Pigment by stage")
    mature = mix(tree, outputs["back"], mature, src.outputs["Underleaf green"], (-511, -29), "Lighter lower surface")
    shadows = scalar(tree, "MULTIPLY", chlorophyll, .33, (-589, 677), "Subtle pigment mottling")
    colour = mix(tree, shadows, mature, linear_color("244935"), (-268, 450), "Mesophyll")
    crest = scalar(tree, "MULTIPLY_ADD", outputs["palmate"], 1.62, (-767, -255), "Narrow palmate veins")
    crest.node.inputs[2].default_value = -.31
    crest.node.use_clamp = True
    tributaries = scalar(tree, "POWER", outputs["secondary"], 2.6, (-781, -850), "Delicate lateral veins")
    tributaries = scalar(tree, "MULTIPLY", tributaries, .61, (-574, -830))
    crest = scalar(tree, "MAXIMUM", crest, tributaries, (-491, -307))
    conduct = scalar(tree, "MULTIPLY", crest, src.outputs["Vein visibility"], (-267, -308))
    colour = mix(tree, conduct, colour, src.outputs["Vascular green"], (14, 469), "Vascular tissue")
    minor_network = node(tree, "ShaderNodeTexVoronoi", (-785, 167), "Areoles between smaller veins")
    minor_network.feature = "DISTANCE_TO_EDGE"
    minor_network.inputs["Scale"].default_value = 53
    tree.links.new(coords, minor_network.inputs["Vector"])
    thread = scalar(tree, "MULTIPLY_ADD", minor_network.outputs["Distance"], -9.0, (-640,180),
                    "Veinlets around areoles")
    thread.node.inputs[2].default_value = .51
    thread.node.use_clamp = True
    network = scalar(tree, "MULTIPLY", thread, .21, (-425, 218))
    bump = node(tree, "ShaderNodeBump", (208, 38), "Fine leaf relief")
    tree.links.new(scalar(tree, "ADD", network, fine, (-156, 41)), bump.inputs["Height"])
    bump.inputs["Distance"].default_value = .00018
    tree.links.new(src.outputs["Fine relief"], bump.inputs["Strength"])
    rough = scalar(tree, "MULTIPLY_ADD", chlorophyll, .14, (-148, -197), "Cuticle variation")
    tree.links.new(src.outputs["Cuticle roughness"], rough.node.inputs[2])
    bsdf = node(tree, "ShaderNodeBsdfPrincipled", (466, 535), "Leaf epidermis")
    bsdf.inputs["Specular IOR Level"].default_value = .27
    for source, target in ((colour, "Base Color"), (rough, "Roughness"), (bump.outputs["Normal"], "Normal")):
        tree.links.new(source, bsdf.inputs[target])
    transmitted = node(tree, "ShaderNodeBsdfTranslucent", (462, -98), "Diffuse transmitted light")
    tree.links.new(colour, transmitted.inputs["Color"])
    permeability = scalar(tree, "MULTIPLY_ADD", outputs["veins"], -.69, (54, -289), "Thicker veins transmit less")
    permeability.node.inputs[2].default_value = 1.0
    factor = scalar(tree, "MULTIPLY", permeability, src.outputs["Translucence"], (331, -361))
    composite = node(tree, "ShaderNodeMixShader", (792, 432))
    for i, value in enumerate((factor, bsdf.outputs[0], transmitted.outputs[0])):
        tree.links.new(value, composite.inputs[i])
    target = node(tree, "NodeGroupOutput", (1022, 428))
    tree.links.new(composite.outputs[0], target.inputs["Surface"])
    group = node(outer, "ShaderNodeGroup", (0, 0))
    group.node_tree = tree
    output = node(outer, "ShaderNodeOutputMaterial", (284, 0))
    outer.links.new(group.outputs["Surface"], output.inputs["Surface"])
    thickness = node(outer, "ShaderNodeAttribute", (-316, -280), "Thin lamina · metres")
    thickness.attribute_name = "maple_thickness_m"
    volume = scalar(outer, "MULTIPLY_ADD", thickness.outputs["Fac"], 1.0, (-76,-282), "Thin layer shadow bias")
    volume.node.inputs[2].default_value = .00032
    outer.links.new(volume, output.inputs["Thickness"])
    return material
