"""Author the First Valley FBX library and an editable Blender composition.

Run from the repository root with Blender 4.5 LTS:
  blender -b -t 8 --python-exit-code 1 --python tools/first-valley/build_nature.py
"""
from math import cos, exp, pi, sin, sqrt, tau
from pathlib import Path
import json
import random
import sys

import bpy
import numpy as np
from mathutils import Vector


ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "Assets/_Project/Environment/FirstValley"
SOURCE = ROOT / "tools/first-valley"
sys.path.insert(0, str(SOURCE))
from build_surfaces import SOFT_HIGHLIGHTS, image, png, smooth_noise

RNG = random.Random(10828)
UP = Vector((0, 0, 1))
PALETTE = {
    "PineBark": ((0.28, 0.19, 0.12), 0.88),
    "BirchBark": ((0.70, 0.67, 0.55), 0.84),
    "BarkDark": ((0.20, 0.15, 0.09), 0.87),
    "WoodCut": ((0.56, 0.35, 0.18), 0.83),
    "Needle": ((0.19, 0.30, 0.15), 0.78),
    "Leaf": ((0.34, 0.44, 0.18), 0.73),
    "LeafDark": ((0.23, 0.35, 0.15), 0.76),
    "Grass": ((0.37, 0.45, 0.21), 0.85),
    "Rush": ((0.34, 0.42, 0.14), 0.81),
    "DryStem": ((0.63, 0.49, 0.24), 0.87),
    "PetalWhite": ((0.90, 0.85, 0.66), 0.70),
    "PetalViolet": ((0.54, 0.34, 0.64), 0.70),
    "Pollen": ((0.80, 0.53, 0.12), 0.78),
    "Fungus": ((0.46, 0.23, 0.10), 0.76),
    "Granite": ((0.45, 0.43, 0.38), 0.87),
    "Shale": ((0.36, 0.39, 0.38), 0.89),
    "Moss": ((0.32, 0.39, 0.21), 0.91),
    "Soil": ((0.40, 0.32, 0.22), 0.95),
    "Gravel": ((0.51, 0.47, 0.39), 0.89),
    "Terrain": ((0.37, 0.45, 0.21), 0.90),
    "Water": ((0.13, 0.31, 0.28), 0.16),
    "Foam": ((0.77, 0.86, 0.81), 0.52),
    "Fur": ((0.57, 0.32, 0.16), 0.78),
    "Cream": ((0.76, 0.63, 0.44), 0.82),
    "Horn": ((0.51, 0.40, 0.29), 0.89),
    "Black": ((0.10, 0.10, 0.09), 0.65),
    "Feather": ((0.25, 0.42, 0.53), 0.76),
    "WingOrange": ((0.85, 0.40, 0.11), 0.64),
}


def linear(srgb):
    return srgb / 12.92 if srgb <= 0.04045 else ((srgb + 0.055) / 1.055) ** 2.4


def make_material(name, srgb, roughness):
    base = tuple(linear(c) for c in srgb)
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*base, 1)
    material.use_nodes = True
    tree = material.node_tree
    shader = tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*base, 1)
    shader.inputs["Roughness"].default_value = roughness

    noise = tree.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 32 if name == "Water" else 6
    noise.inputs["Detail"].default_value = 4
    coordinates = tree.nodes.new("ShaderNodeTexCoord")
    tree.links.new(coordinates.outputs["Object"], noise.inputs["Vector"])
    colors = tree.nodes.new("ShaderNodeValToRGB")
    colors.color_ramp.elements[0].position = 0.18
    colors.color_ramp.elements[0].color = (*(c * 0.58 for c in base), 1)
    colors.color_ramp.elements[1].position = 0.84
    colors.color_ramp.elements[1].color = (*(min(1.0, c * 1.5) for c in base), 1)
    tree.links.new(noise.outputs["Fac"], colors.inputs["Fac"])
    tree.links.new(colors.outputs["Color"], shader.inputs["Base Color"])

    detail = tree.nodes.new("ShaderNodeTexNoise")
    detail.inputs["Scale"].default_value = 54 if name == "Water" else 27
    detail.inputs["Detail"].default_value = 3
    tree.links.new(coordinates.outputs["Object"], detail.inputs["Vector"])
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.23 if name == "Water" else 0.32
    bump.inputs["Distance"].default_value = 0.018 if name == "Water" else 0.05
    tree.links.new(detail.outputs["Fac"], bump.inputs["Height"])
    tree.links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    if name in {"Needle", "Leaf", "LeafDark", "Grass", "Rush"}:
        shader.inputs["Subsurface Weight"].default_value = 0.025
    if name == "Water":
        shader.inputs["Coat Weight"].default_value = 0.45
        shader.inputs["IOR"].default_value = 1.333
    return material


def assign_terrain_texture(material):
    tree = material.node_tree
    texture = tree.nodes.new("ShaderNodeTexImage")
    texture.image = bpy.data.images.load(str(ART/"Materials/ValleyTerrain_BaseColor.png"))
    texture.image.pack()
    relative = "//../../Assets/_Project/Environment/FirstValley/Materials/ValleyTerrain_BaseColor.png"
    texture.image.filepath = relative
    for packed in texture.image.packed_files:
        packed.filepath = relative
    tree.links.new(tree.nodes.get("Texture Coordinate").outputs["UV"],texture.inputs["Vector"])
    tree.links.new(texture.outputs["Color"],tree.nodes.get("Principled BSDF").inputs["Base Color"])


class Mesh:
    def __init__(self):
        self.vertices = []
        self.uvs = []
        self.faces = []
        self.surface = []

    def vertex(self, point, uv=(0, 0)):
        self.vertices.append(tuple(point))
        self.uvs.append(uv)
        return len(self.vertices) - 1

    def face(self, vertices, material):
        self.faces.append(tuple(vertices))
        self.surface.append(material)

    def tube(self, points, radii, material, sides=8, wobble=0.10, caps=True, cap=None):
        points = [Vector(point) for point in points]
        rings = []
        distance = 0
        for i, (center, radius) in enumerate(zip(points, radii)):
            if i > 0:
                distance += (center - points[i-1]).length
            tangent = (points[min(len(points)-1, i+1)] - points[max(0, i-1)]).normalized()
            reference = UP if abs(tangent.dot(UP)) < 0.9 else Vector((0, 1, 0))
            x = reference.cross(tangent).normalized()
            y = tangent.cross(x)
            ring = []
            for j in range(sides):
                angle = tau * j / sides
                r = radius * (1 + wobble * sin(3 * angle + i * 0.7))
                ring.append(self.vertex(center + r * (x * cos(angle) + y * sin(angle)),
                                        (j / sides, distance)))
            rings.append(ring)
        for lower, upper in zip(rings, rings[1:]):
            for j in range(sides):
                k = (j + 1) % sides
                self.face((lower[j], lower[k], upper[k], upper[j]), material)
        if caps:
            self.face(reversed(rings[0]), cap or material)
            self.face(rings[-1], cap or material)

    def ellipsoid(self, center, radii, material, seg=16, rows=8, skew=0, upper=None):
        center = Vector(center)
        rings = []
        low = self.vertex(center - Vector((0, 0, radii[2])), (0.5, 0))
        high = self.vertex(center + Vector((0, 0, radii[2])), (0.5, 1))
        phase = RNG.uniform(0, tau)
        for i in range(1, rows):
            angle = -pi / 2 + pi * i / rows
            ring = []
            for j in range(seg):
                a = j * tau / seg
                noise = 1 + skew * (sin(3*a + 2.3*angle + phase) + 0.5*cos(5*a - 3*angle))
                offset = Vector((radii[0]*cos(angle)*cos(a), radii[1]*cos(angle)*sin(a),
                                 radii[2]*sin(angle))) * noise
                ring.append(self.vertex(center + offset, (j/seg, i/rows)))
            rings.append(ring)
        for j in range(seg):
            k = (j + 1) % seg
            self.face((low, rings[0][k], rings[0][j]), material)
            self.face((high, rings[-1][j], rings[-1][k]), upper or material)
        for row, (a, b) in enumerate(zip(rings, rings[1:])):
            for j in range(seg):
                k = (j + 1) % seg
                self.face((a[j], a[k], b[k], b[j]),
                          upper if upper and row >= (rows-2)//2 and RNG.random() < 0.60 else material)

    def blade(self, start, mid, end, width, direction, material):
        direction = Vector(direction).normalized() * width
        points = (
            self.vertex(start, (0.5, 0)),
            self.vertex(Vector(mid) - direction, (0, 0.46)),
            self.vertex(mid, (0.5, 0.46)),
            self.vertex(Vector(mid) + direction, (1, 0.46)),
            self.vertex(end, (0.5, 1)),
        )
        a, b, c, d, e = points
        for face in ((a, b, c), (b, e, c), (a, c, d), (c, e, d)):
            self.face(face, material)

    def object(self, name, materials, smooth=True):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.vertices, [], self.faces)
        if mesh.validate():
            raise ValueError(f"Invalid topology in {name}")
        slots = {surface: n for n, surface in enumerate(dict.fromkeys(self.surface))}
        for surface in slots:
            mesh.materials.append(materials[surface])
        uv = mesh.uv_layers.new(name="UVMap")
        for polygon, surface in zip(mesh.polygons, self.surface):
            polygon.material_index = slots[surface]
            polygon.use_smooth = smooth
            uvs = [self.uvs[mesh.loops[index].vertex_index] for index in polygon.loop_indices]
            for index, point in zip(polygon.loop_indices, uvs):
                uv.data[index].uv = point
        result = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(result)
        return result


def radial(angle):
    return Vector((cos(angle), sin(angle), 0))


def tree(height, kind):
    model = Mesh()
    pine = kind == "pine"
    birch = kind == "birch"
    bark = "PineBark" if pine else "BirchBark" if birch else "BarkDark"
    base = (0.023 if pine else 0.020 if birch else 0.032) * height
    lean = Vector((height * RNG.uniform(-0.06, 0.07), height * RNG.uniform(-0.06, 0.06), 0))

    def trunk(t):
        return lean * t**1.65 + UP * (height * t)

    t_values = (0, 0.024, 0.13, 0.32, 0.52, 0.71, 0.88, 1)
    model.tube([trunk(t) for t in t_values],
               [max(0.007, base*(1-t)**1.05) * (1.55 if t == 0 else 1) for t in t_values],
               bark, 12, 0.18)
    for root in range(7):
        a = radial(tau * root / 7 + RNG.uniform(-0.35, 0.35))
        model.tube([trunk(0.055), a*base*1.5 + UP*base*0.32, a*base*4.3],
                   [base*0.40, base*0.24, 0.011], bark, 6)

    level_count = 12 if pine else 8
    for level in range(level_count):
        t = (0.20 + 0.74 * level / (level_count-1)) if pine else (0.42 + 0.51 * level/(level_count-1))
        branch_count = 7 if pine else 5
        extent = height * (0.30 if pine else 0.33 if birch else 0.47)
        length = extent * ((1-t)**0.79 if pine else sin(pi*(t-.24))**0.65)
        for j in range(branch_count):
            a = radial(tau*j/branch_count + level*2.37 + RNG.uniform(-0.28, 0.28))
            side = UP.cross(a)
            start = trunk(t + RNG.uniform(-0.018, 0.018))
            reach = length * RNG.uniform(0.74, 1.18)
            bend = reach * (-0.16 if pine else 0.51)
            mid = start + a * (reach*0.49) + UP*(bend*0.46)
            end = start + a*reach + UP*bend
            branch_radius = base * (0.28 if pine else 0.35) * (1.12-t)
            model.tube([start, mid, end], [branch_radius, branch_radius*.56, .006], bark, 6)
            for k in range(8 if pine else 7):
                q = 0.29 + k * (0.67 / (7 if pine else 6))
                knot = start.lerp(end, q)
                fork = (side * (-1 if k % 2 == 0 else 1) * (0.83 if pine else 1.15) + a*.70)
                twig_end = knot + fork * reach * (.30 if pine else .36) * (1.25-q) + UP*reach*.24
                model.tube([knot, twig_end], [max(.004, branch_radius*.28), .002], bark, 4)
                for _ in range(23 if pine else 42):
                    anchor = knot.lerp(twig_end, RNG.uniform(.23, 1))
                    spread = radial(RNG.uniform(0, tau))
                    if pine:
                        size = height*RNG.uniform(.016,.032)
                        material = "Needle"
                        width = 0.023 + size*.14
                    else:
                        size = height * RNG.uniform(.016,.033)
                        material = RNG.choice(("Leaf","Leaf","LeafDark"))
                        width = size * 0.28
                    tip = anchor + spread*size + UP*(size*RNG.uniform(-0.32,0.40))
                    model.blade(anchor, anchor.lerp(tip,.53)+UP*size*.14, tip,
                                width, UP.cross(spread), material)
                if not pine:
                    # Clusters beyond the ends of forks fill the gaps in the crown.
                    for _ in range(17):
                        spread = radial(RNG.uniform(0,tau))
                        anchor = twig_end + spread*RNG.uniform(.07,.35)+UP*RNG.uniform(-.14,.28)
                        size = height*RNG.uniform(.014,.028)
                        tip = anchor+spread*size+UP*RNG.uniform(-.07,.07)
                        model.blade(anchor,anchor.lerp(tip,.55)+UP*.034,tip,
                                    size*.30,UP.cross(spread), "Leaf")
    return model


def rock(scale, material="Granite", moss=False, tall=False):
    model = Mesh()
    sz = scale*(1.48 if tall else .65)
    model.ellipsoid((0,0,sz*.40), (scale,scale*.73,sz), material,
                    seg=17, rows=8, skew=.19, upper="Moss" if moss else None)
    return model


def log_model(stump=False):
    model = Mesh()
    if stump:
        model.tube([(0,0,-.1), (.02,0,.25), (.06,.03,.74)], [.48,.34,.29],
                   "BarkDark", 13, .24, cap="WoodCut")
        for j in range(7):
            out = radial(j*tau/7)
            model.tube([(0,0,.31), out*.47, out*.81-UP*.04], [.17,.11,.019], "BarkDark", 7)
        return model
    model.tube([(-1.95,0,.30),(-.73,-.07,.29),(.55,.16,.31),(1.82,.20,.28)],
               [.32,.34,.27,.23], "BarkDark", 14, .18, cap="WoodCut")
    model.tube([(-.83,0,.32),(-.40,.45,.64),(-.43,.59,.76)],
               [.145,.088,.06], "BarkDark", 9, cap="WoodCut")
    for j in range(11):
        model.ellipsoid((-.99+j*.17, RNG.uniform(-.12,.19), .53),
                        (.19,.16,.07), "Moss", 8, 4, .18)
    return model


def grass(material, count=19, height=.55):
    model = Mesh()
    for _ in range(count):
        heading = radial(RNG.uniform(0,tau))
        start = heading * RNG.uniform(.018,.22)
        h = height * RNG.uniform(.40,1.07)
        end = start + heading * RNG.uniform(.12,.57)*h + UP*h
        middle = start.lerp(end,.46) + UP*h*.10
        model.blade(start, middle, end, h*RNG.uniform(.024,.064),
                    UP.cross(heading), material)
    return model


def fern():
    model = Mesh()
    for j in range(8):
        heading = radial(j*tau/8 + RNG.uniform(-.19,.19))
        side = UP.cross(heading)
        reach = RNG.uniform(.53,.87)
        h = RNG.uniform(.24,.57)
        points = [heading*(reach*t) + UP*(h*(sin(t*pi*.85)+t*.17))
                  for t in (0,.20,.45,.65,.83,1)]
        model.tube(points, [.012,.011,.009,.007,.004,.002], "Rush", 5)
        for k in range(2, 15):
            t = k/15
            start = heading*reach*t + UP*(h*(sin(t*pi*.85)+t*.17))
            leaf = reach*(.02 + .16*sin(pi*t)**1.15)
            for sign in (-1,1):
                tip = start + side*(leaf*sign) + heading*(leaf*.55) + UP*leaf*.10
                model.blade(start, start.lerp(tip,.49)+UP*.018, tip, leaf*.19, heading, "Leaf")
    return model


def shrub():
    model = Mesh()
    for j in range(13):
        direction = radial(j*2.39996)
        height = RNG.uniform(.36,1.21)
        tip = direction*RNG.uniform(.36,.78) + UP*height
        model.tube([(0,0,0), tip*.44, tip], [.028,.021,.004], "BarkDark", 5)
        for _ in range(19):
            start = tip*RNG.uniform(.34,.99)
            outward = radial(RNG.uniform(0,tau))
            end = start + outward*RNG.uniform(.10,.22) + UP*RNG.uniform(-.05,.09)
            model.blade(start, start.lerp(end,.53)+UP*.027, end, .042, UP.cross(outward),
                        RNG.choice(("Leaf", "LeafDark")))
    return model


def blossoms(color):
    model = grass("Grass", 8, .25)
    for j in range(9):
        direction = radial(j*2.39996)
        h = RNG.uniform(.31,.61)
        top = direction*RNG.uniform(.09,.23) + UP*h
        model.tube([top*0.17 - UP*h*.17, top*.67, top], [.009,.006,.004], "Rush", 5)
        for leaf in (-1, 1):
            a = top*RNG.uniform(.4,.65)
            end = a + UP*.056 + UP.cross(direction)*leaf*.10
            model.blade(a, a.lerp(end,.5)+UP*.027, end, .025, direction, "Leaf")
        model.ellipsoid(top, (.030,.030,.012), "Pollen", 10, 4)
        for k in range(9):
            out = radial(k*tau/9)
            mid = top + out*.057 + UP*.004
            model.blade(top + out*.015, mid, top + out*.090 - UP*.013,
                        .016, UP.cross(out), color)
    return model


def mushroom():
    model = Mesh()
    for x,y,h,r in [(0,0,.28,.14),(.16,-.10,.20,.11),(-.12,.14,.17,.09)]:
        model.tube([(x,y,-.012), (x+.018,y,h*.48), (x,y,h)],
                   [r*.30,r*.24,r*.22], "Cream", 9)
        model.ellipsoid((x,y,h), (r,r*.93,r*.37), "Cream", 18, 8, .08, "Fungus")
    return model


def deer():
    model = Mesh()
    model.ellipsoid((0,0,1.03), (.26,.65,.31), "Fur", 24, 12)
    model.ellipsoid((0,.38,1.10), (.27,.28,.33), "Fur", 18, 10)
    model.ellipsoid((0,-.44,1.04), (.23,.28,.30), "Fur", 18, 10)
    model.tube([(0,.30,1.06), (0,.47,1.26), (0,.61,1.51), (0,.73,1.63)],
               [.24,.19,.135,.107], "Fur", 14, .04)
    model.ellipsoid((0,.79,1.61), (.15,.24,.145), "Fur", 18, 10)
    model.ellipsoid((0,1.00,1.55), (.091,.11,.06), "Black", 14, 7)
    model.ellipsoid((0,-.69,1.13), (.11,.14,.09), "Cream", 14, 6)
    for side in (-1,1):
        model.ellipsoid((side*.121,.86,1.66), (.030,.034,.028), "Black", 12, 6)
        a = Vector((side*.075,.67,1.70))
        mid = a + Vector((side*.11,-.03,.090))
        tip = mid + Vector((side*.108,-.02,.08))
        model.blade(a,mid,tip,.057,(.1,.95,.3),"Fur")
        model.blade(a.lerp(mid,.27)+Vector((0,.005,0)),mid+Vector((0,.005,0)),
                    mid.lerp(tip,.67)+Vector((0,.005,0)),.033,(.1,.95,.3),"Cream")
        points = [(side*.077,.71,1.71), (side*.17,.63,1.86), (side*.23,.48,2.02),
                  (side*.31,.40,2.15)]
        model.tube(points, [.032,.027,.019,.007], "Horn", 8)
        model.tube([points[1], (side*.19,.72,1.99), (side*.22,.74,2.11)],
                   [.019,.013,.004], "Horn", 7)
        model.tube([points[2], (side*.22,.53,2.16), (side*.22,.55,2.22)],
                   [.014,.009,.003], "Horn", 7)
        for sign in (-1,1):
            y = sign*.40
            x = side*.155
            knee = y + (-.135 if sign < 0 else .025)
            foot = y + (.07 if sign < 0 else -.025) + side*.03
            model.tube([(x,y,1.00),(x,knee,.62),(x,foot,.18),(x,foot,.072)],
                       [.124 if sign < 0 else .095,.058,.036,.032], "Fur", 10)
            model.ellipsoid((x,foot+.018,.063), (.048,.068,.051), "Black", 10, 5)
    return model


def bird():
    model = Mesh()
    model.ellipsoid((0,0,0), (.10,.21,.105), "Feather", 18, 10, upper="Black")
    model.ellipsoid((0,.176,.075), (.075,.086,.075), "Feather", 16, 8)
    model.tube([(0,.236,.07),(0,.292,.057)], [.030,.005], "Horn", 8)
    for sign in (-1,1):
        model.ellipsoid((sign*.064,.192,.085), (.016,.019,.017), "Black", 10, 6)
        start = Vector((sign*.047,.034,.019))
        for j in range(9):
            tip = Vector((sign*(.51-.024*j),.14-.038*j,.092-.013*j))
            model.blade(start, start.lerp(tip,.57)+UP*.022, tip, .045,
                        (0,1,.8), "Feather" if j<7 else "Black")
    for j in range(5):
        model.blade((0,-.12,0), ((j-2)*.023,-.26,.025), ((j-2)*.037,-.40,.055),
                    .026, (1,0,0), "Feather")
    return model


def butterfly():
    model = Mesh()
    model.tube([(0,-.029,0),(0,.017,.007),(0,.042,.010)],
               [.0065,.010,.005], "Black", 8)
    for sign in (-1, 1):
        model.tube([(0,.034,.010),(sign*.014,.059,.036),(sign*.021,.070,.038)],
                   [.0018,.0011,.0008], "Black", 5)
        for front in (True,False):
            origin = Vector((sign*.006,.013 if front else -.010,.006))
            edge = ([(.029,.058,.037),(.068,.068,.060),(.090,.049,.074),(.089,.027,.071),
                     (.066,.011,.053),(.045,-.002,.038)] if front else
                    [(.043,.010,.021),(.065,-.003,.026),(.069,-.027,.027),
                     (.056,-.054,.022),(.032,-.059,.017),(.016,-.036,.009)])
            outer = [Vector((sign*x,y,z)) for x,y,z in edge]
            a = model.vertex(origin)
            outer_ids = [model.vertex(point) for point in outer]
            inner = [model.vertex(origin.lerp(point,.84)) for point in outer]
            for k in range(len(outer)-1):
                for face, mat in [((a,inner[k],inner[k+1]), "WingOrange"),
                                  ((inner[k],outer_ids[k],outer_ids[k+1],inner[k+1]), "Black")]:
                    model.face(face,mat)
            for point in outer[1:4]:
                p = origin.lerp(point,.91)+UP*.001
                model.ellipsoid(p, (.0028,.0028,.0017), "Cream", 6, 4)
    return model


def river_x(y):
    return 9*sin((y+15)*.026) + 4*sin(y*.052) - .05*y


def river_level(y):
    return 3.55 + max(0, y+24)*.028


def basin_distance(x, y):
    return sqrt(((x-river_x(-24))/19)**2 + ((y+43)/25)**2)


def trail_x(y):
    return 32 + 10*sin(y*.023) + 4*sin(y*.051)


def relief(x, y):
    floor = river_level(y)
    d = abs(x-river_x(y))
    rugged = sin(x*.072+y*.018)*1.8 + sin(y*.079-x*.025)*1.1
    rugged += .42*sin(x*.36+y*.22)*cos(y*.18-x*.31)
    edges = 42*exp(-((x+106+12*sin(y*.026))/44)**2)
    edges += 36*exp(-((x-113+8*cos(y*.032))/48)**2)
    edges += 18*exp(-((y-125)/42)**2) * min(1,d/38)
    hills = 8*exp(-((x-32)/37)**2-((y-15)/54)**2)
    land = floor+1.1+edges+hills+rugged*min(1,d/20)
    if y > -27:
        channel = min(1.0,max(0.0,(d-1.55)/7.5))
        land = (floor-.96+.071*d*d)*(1-channel) + land*channel
    b = basin_distance(x,y)
    if b < 1.37:
        mix = max(0,min(1,(b-.81)/.56))
        land = (3.55-3.15*(1-min(1,b)*.76))*(1-mix) + land*mix
    return land


def terrain():
    model = Mesh()
    count = 193
    for j in range(count):
        y = 256*j/(count-1)-128
        for i in range(count):
            x = 256*i/(count-1)-128
            model.vertex((x,y,relief(x,y)),(i/(count-1),j/(count-1)))
    for j in range(count-1):
        for i in range(count-1):
            a = j*count+i
            model.face((a,a+1,a+1+count,a+count), "Terrain")
    return model


def bake_terrain_texture():
    size = 1024
    rng = np.random.default_rng(16284)
    coordinates = np.linspace(-128,128,size)
    x,y = np.meshgrid(coordinates,coordinates[::-1])
    broad = smooth_noise(rng,19,16,size)-.5
    medium = smooth_noise(rng,91,83,size)-.5
    fine = smooth_noise(rng,261,257,size)-.5

    def merge(base, surface, weights):
        tint = np.asarray(PALETTE[surface][0])
        return base + (tint-base)*np.clip(weights,0,1)[:,:,None]

    base = np.broadcast_to(PALETTE["Grass"][0],(size,size,3)).copy()
    base = merge(base,"Moss",(-x-11+19*broad)/25+.35)
    height = np.vectorize(relief,otypes=[float])(x,y)
    base = merge(base,"Shale",(height-27+5*broad+2*medium)/13)
    stream = abs(x-(9*np.sin((y+15)*.026)+4*np.sin(y*.052)-.05*y))
    lake = np.sqrt(((x-river_x(-24))/19)**2+((y+43)/25)**2)
    bank = np.maximum((4.1-stream)/1.4*(y>-27),(1.14-lake)/.12)
    base = merge(base,"Gravel",bank+.1*medium)
    trail = abs(x-(32+10*np.sin(y*.023)+4*np.sin(y*.051)))
    base = merge(base,"Soil",(1.29-trail+.27*broad+.16*medium)/.67)
    base *= (1+.28*broad+.17*medium+.12*fine)[:,:,None]
    (ART/"Materials").mkdir(parents=True,exist_ok=True)
    png(ART/"Materials/ValleyTerrain_BaseColor.png",image(base))


def ridges():
    model = Mesh()
    segments = 160
    rings = 17
    for j in range(rings):
        radius = 128 + j*18
        for k in range(segments):
            a = tau*k/segments
            x = cos(a)*radius
            y = sin(a)*radius
            z = max(0,sin(pi*j/(rings-1)))*(47+25*sin(4*a+.4)+11*cos(9*a-.7))
            z += sin(j*.7)*sin(j*.17)*(5*sin(13*a+j*.8)+3*cos(23*a-j*.3))
            z += max(0, (7-j)/7) * min(38, relief(min(128,max(-128,x)),min(128,max(-128,y)))) - 2
            model.vertex((x,y,z),(k/13,j/2))
    for j in range(rings-1):
        for k in range(segments):
            a = j*segments+k
            b = j*segments+(k+1)%segments
            mat = "Shale" if j > 4 and sin(k*.21+j*.35) > .25 else "Moss"
            model.face((a,a+segments,b+segments,b),mat)
    return model


def river():
    model = Mesh()
    for j in range(113):
        y = -25+j*153/112
        w = 2.81+.25*sin(y*.11)+.23*cos(y*.29)
        for i in range(7):
            dx = w*(i-3)/3
            model.vertex((river_x(y)+dx, y, river_level(y)),
                         ((i-3)/3,y/5))
    for j in range(112):
        for i in range(6):
            a = j*7+i
            model.face((a,a+1,a+8,a+7),"Water")
    return model


def basin():
    model = Mesh()
    center = Vector((river_x(-24),-43,3.55))
    c = model.vertex(center,(.5,.5))
    rim = []
    for j in range(96):
        a = j*tau/96
        r = 1.025+.016*sin(a*5)*cos(a*3)
        rim.append(model.vertex(center+Vector((r*19*cos(a),r*25*sin(a),0)),
                                ((1+cos(a))*.5,(1+sin(a))*.5)))
    for j, vertex in enumerate(rim):
        model.face((c,vertex,rim[(j+1)%len(rim)]),"Water")
    return model


def ripples():
    model = Mesh()
    for i in range(11):
        y = RNG.uniform(-1.6,1.6)
        x = RNG.uniform(-1.05,1.05)
        width = RNG.uniform(.12,.54)
        start = Vector((x-width,y,.017))
        mid = Vector((x,y+width*.17,.021))
        end = Vector((x+width,y,.017))
        model.blade(start,mid,end,.018,(0,1,0),"Foam")
    return model


def gravel():
    model = Mesh()
    for i in range(11):
        p = radial(i*2.39996)*sqrt(i)*.18
        size = RNG.uniform(.07,.19)
        model.ellipsoid(p, (size,size*.75,size*.46),
                        RNG.choice(("Granite","Gravel","Shale")), 9, 5, .14)
    return model


def export_model(item, folder, name, model, materials, smooth=True):
    path = ART / folder / f"{name}.fbx"
    path.parent.mkdir(parents=True, exist_ok=True)
    obj = model.object(name, materials, smooth)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True, object_types={"MESH"},
                             axis_forward="-Z", axis_up="Y", apply_scale_options="FBX_SCALE_UNITS",
                             use_mesh_modifiers=True, mesh_smooth_type="FACE",
                             bake_anim=False, use_custom_props=False, add_leaf_bones=False)
    item[name] = (obj, path.relative_to(ART).as_posix())
    return obj


def make_assets(materials):
    models = {}
    entries = [
        ("Environments", "ValleyTerrain", terrain),
        ("Environments", "DistantRidges", ridges),
        ("Environments", "GraniteBoulder", lambda: rock(1.18)),
        ("Environments", "MossyBoulder", lambda: rock(.94, moss=True)),
        ("Environments", "ShaleOutcrop", lambda: rock(1.56, "Shale", tall=True)),
        ("Environments", "RiverPebbles", gravel),
        ("Environments", "FallenLog", log_model),
        ("Environments", "WeatheredStump", lambda: log_model(stump=True)),
        ("Vegetation", "Pine", lambda: tree(13.6, "pine")),
        ("Vegetation", "Birch", lambda: tree(10.0, "birch")),
        ("Vegetation", "Oak", lambda: tree(10.9, "oak")),
        ("Vegetation", "HazelShrub", shrub),
        ("Vegetation", "Fern", fern),
        ("Vegetation", "MeadowGrass", lambda: grass("Grass", 27, .59)),
        ("Vegetation", "RiverRush", lambda: grass("Rush", 25, .96)),
        ("Vegetation", "WhiteWildflowers", lambda: blossoms("PetalWhite")),
        ("Vegetation", "VioletWildflowers", lambda: blossoms("PetalViolet")),
        ("Vegetation", "ForestMushrooms", mushroom),
        ("Water", "RiverSurface", river),
        ("Water", "BasinSurface", basin),
        ("Water", "StreamFoam", ripples),
        ("Wildlife", "RedDeer", deer),
        ("Wildlife", "Kingfisher", bird),
        ("Wildlife", "SmallTortoiseshell", butterfly),
    ]
    library = bpy.data.collections.new("Source models — hidden in composition")
    bpy.context.scene.collection.children.link(library)
    for folder, name, build in entries:
        obj = export_model(models, folder, name, build(), materials)
        for collection in list(obj.users_collection):
            collection.objects.unlink(obj)
        library.objects.link(obj)
    library.hide_render = True
    library.hide_viewport = True
    return models


def assemble(models):
    layout = []
    groups = {}
    parents = {}
    labels = {
        "Environments": "01 · Terrain and rocks",
        "Vegetation": "02 · Woodland and meadow",
        "Water": "03 · River and basin",
        "Wildlife": "04 · Wildlife studies",
    }
    for key, label in labels.items():
        groups[key] = bpy.data.collections.new(label)
        bpy.context.scene.collection.children.link(groups[key])
        parents[key] = bpy.data.objects.new(key,None)
        groups[key].objects.link(parents[key])

    def add(name, x=0, y=0, z=None, s=1, yaw=0):
        source, path = models[name]
        obj = bpy.data.objects.new(name, source.data)
        group = path.split("/")[0]
        groups[group].objects.link(obj)
        obj.parent = parents[group]
        z = relief(x,y) if z is None else z
        obj.location = (x,y,z)
        obj.scale = (s,s,s)
        obj.rotation_euler.z = yaw
        layout.append({"model": path, "position": [round(v, 3) for v in (x,y,z)],
                       "yawDegrees": round(yaw*180/pi, 3), "scale": round(s, 3)})

    for item in ("ValleyTerrain","DistantRidges","RiverSurface","BasinSurface"):
        add(item,z=0)

    rng = random.Random(404)
    for _ in range(1060):
        x, y = rng.uniform(-124,124), rng.uniform(-111,124)
        if ((x-26)**2 + (y+92)**2 < 100
                or abs(x-trail_x(y)) < 4
                or (y > -29 and abs(x-river_x(y)) < 5.0)
                or basin_distance(x,y) < 1.13
                or (x > 9 and -74 < y < 28 and abs(x) < 64 and rng.random() < .88)):
            continue
        p = .6 + .26*sin(x*.093)*sin(y*.087)
        if rng.random() > p:
            continue
        species = rng.choices(("Pine","Birch","Oak"), (7,2,1) if x < -25 else (5,3,2))[0]
        add(species,x,y,s=rng.uniform(.48,1.18),yaw=rng.uniform(0,tau))

    for _ in range(2350):
        x, y = rng.uniform(-102,104), rng.uniform(-106,111)
        d = abs(x-river_x(y))
        b = basin_distance(x,y)
        z = relief(x,y)
        if (abs(x-trail_x(y)) < 1.3 or b < 1.01 or (y > -26 and d < 3.65)):
            continue
        if (y > -28 and d < 8) or 1.02 < b < 1.21:
            name = rng.choices(("RiverRush","RiverPebbles","MossyBoulder"),(5,3,1))[0]
        elif x > 12 and -79 < y < 23:
            name = rng.choices(("MeadowGrass","WhiteWildflowers","VioletWildflowers","GraniteBoulder"),
                               (28,6,5,1))[0]
        elif z < 37:
            name = rng.choices(("Fern","HazelShrub","MeadowGrass","MossyBoulder","ForestMushrooms"),
                               (6,5,6,3,1))[0]
        else:
            name = rng.choice(("ShaleOutcrop","MeadowGrass","GraniteBoulder"))
        add(name,x,y,s=rng.uniform(.66,1.47),yaw=rng.uniform(0,tau))

    for index in range(87):
        y = rng.uniform(-65,-25)
        x = rng.uniform(-22,30)
        if .99 < basin_distance(x,y) < 1.4:
            add(rng.choice(("MossyBoulder","RiverRush","Fern","RiverPebbles")), x,y,
                s=rng.uniform(.7,1.4),yaw=rng.uniform(0,tau))
    for x,y,name,s in [
        (-13,-65,"Pine",1.1), (-22,-42,"Birch",1.12), (21,-29,"Oak",1.06),
        (15,-66,"Birch",.67), (-26,-59,"Fern",1.2), (18,-73,"WhiteWildflowers",1.38),
        (16,-71,"VioletWildflowers",1.11), (18,-68,"MeadowGrass",1.2),
        (17,-70,"FallenLog",1.14), (-14,-63,"WeatheredStump",.87),
        (36,-25,"RedDeer",1), (3,-31,"Kingfisher",1), (19,-74,"SmallTortoiseshell",1),
    ]:
        offset = {"Kingfisher": 1.8, "SmallTortoiseshell": .64}.get(name, 0)
        add(name,x,y,z=relief(x,y)+offset,s=s,yaw=rng.uniform(0,tau))
    for y in (-19,-12,-3,11,22,36,54,66,79,98):
        add("StreamFoam",river_x(y),y,z=river_level(y)+.015,s=.95,yaw=rng.uniform(-.1,.1))

    info = {"units":"metres","axes":"Blender Z up","+Y":"upstream","footprintMetres":[256,256]}
    header = json.dumps(info,indent=2).rstrip()[:-2]
    (SOURCE / "layout.json").write_text(
        header+',\n  "instances": [\n'+",\n".join("    "+json.dumps(item) for item in layout)+
        "\n  ]\n}\n", encoding="utf-8")
    return groups


def export_assembly(groups):
    bpy.ops.object.select_all(action="DESELECT")
    for group in groups.values():
        for obj in group.objects:
            obj.select_set(True)
    bpy.ops.export_scene.fbx(filepath=str(ART/"FirstValleyAssembly.fbx"),
                             use_selection=True, object_types={"MESH","EMPTY"},
                             axis_forward="-Z", axis_up="Y", apply_scale_options="FBX_SCALE_UNITS",
                             use_mesh_modifiers=True, mesh_smooth_type="FACE", bake_anim=False)
    bpy.ops.object.select_all(action="DESELECT")


def camera(name, eye, target, lens):
    data = bpy.data.cameras.new(name)
    data.lens = lens
    data.clip_end = 1650
    obj = bpy.data.objects.new(name,data)
    bpy.context.collection.objects.link(obj)
    obj.location = eye
    obj.rotation_euler = (Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()
    return obj


def setup_preview(scene):
    scene.camera = camera("Basin overlook", (26,-92,21), (-9,23,14), 39)
    world = bpy.data.worlds.new("Late afternoon")
    scene.world = world
    world.use_nodes = True
    sky = world.node_tree.nodes.new("ShaderNodeTexSky")
    sky.sky_type = "NISHITA"
    sky.sun_elevation = .39
    sky.sun_rotation = 3.00
    sky.sun_size = .022
    sky.air_density = 1.05
    sky.dust_density = 1.35
    world.node_tree.links.new(sky.outputs[0], world.node_tree.nodes["Background"].inputs["Color"])
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.exposure = -1.86
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 20
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 5
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 740
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.quality = 94
    scene.render.filepath = "//first-valley-preview.jpg"
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"


def write_palette():
    two_sided = {"Needle", "Leaf", "LeafDark", "Grass", "Rush", "PetalWhite", "PetalViolet",
                 "WingOrange", "Black", "Cream", "Fur", "Feather", "Foam"}
    texture_names = {name: name for name in SOFT_HIGHLIGHTS}
    texture_names.update({"Water": "Water", "Terrain": "ValleyTerrain"})
    palette = {"entries": [
        {"name": name, "srgb": rgb, "roughness": roughness,
         "textures": texture_names.get(name, ""), "doubleSided": name in two_sided}
        for name, (rgb, roughness) in PALETTE.items()
    ]}
    path = ART / "Editor/FirstValleyPalette.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(palette, indent=2)+"\n", encoding="utf-8")


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bake_terrain_texture()
    materials = {name: make_material(name, *p) for name, p in PALETTE.items()}
    models = make_assets(materials)
    groups = assemble(models)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1
    export_assembly(groups)
    assign_terrain_texture(materials["Terrain"])
    bpy.context.preferences.filepaths.save_version = 0
    setup_preview(scene)
    bpy.ops.wm.save_as_mainfile(filepath=str(SOURCE / "FirstValley.blend"), relative_remap=False)
    write_palette()


if __name__ == "__main__":
    main()
