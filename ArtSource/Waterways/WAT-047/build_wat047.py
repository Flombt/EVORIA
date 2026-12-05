"""Build the editable WAT-047 studies with Blender 5.2.

blender -b --python build_wat047.py -- --output PATH
"""
import argparse
import json
import math
from pathlib import Path
import random
import sys
from types import SimpleNamespace
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

SOURCE = Path(__file__).resolve().parent
P = json.loads((SOURCE / "WAT-047.hydraulics.json").read_text(encoding="utf-8"))
G = P["gravityMps2"]
LIP = P["lipZM"]
END = P["outletZM"]
FPS = P["previewFps"]
PERIOD = P["pulsePeriodS"]
DURATION = P["durationS"]
TAU = math.tau
SEED = 470143


class Flow:
    def __init__(self, record):
        self.__dict__.update(record)
        self.time = math.sqrt(2 * (self.lipStageM - self.outletStageM) / G)
        self.impact = LIP + self.lipSpeedMps * self.time
        self.vin = self.dischargeM3S / (self.portWidthM * (self.approachStageM - P["ports"][0]["bedM"]))
        self.vout = self.dischargeM3S / (self.portWidthM * (self.outletStageM - P["ports"][1]["bedM"]))
        self.approach_time = 2 * LIP / (self.vin + self.lipSpeedMps)
        self.sections = [(v["zM"], v["widthM"] * self.basinWidthFactor) for v in P["basinSections"]]
        self.sections[-1] = (END, self.portWidthM)

    def approach(self, d):
        s = min(1.0, max(0.0, d / LIP))
        ease = s*s*(3 - 2*s)
        w = lerp(self.portWidthM, self.lipWidthM, ease)
        # Match the two datums with a horizontal tangent to the free sheet.
        y = lerp(self.approachStageM, self.lipStageM, ease)
        return w, y

    def flight(self, t):
        vz = G*t
        speed = math.hypot(self.lipSpeedMps, vz)
        h = self.dischargeM3S / (self.lipWidthM * speed)
        return (LIP + self.lipSpeedMps*t, self.lipStageM - 0.5*G*t*t, h, vz / speed, self.lipSpeedMps / speed)

    def width(self, d):
        for (z0, w0), (z1, w1) in zip(self.sections, self.sections[1:]):
            if d <= z1:
                return lerp(w0, w1, max(0, (d-z0)/(z1-z0)))
        return self.sections[-1][1]

    def basin_travel(self):
        # Integrate the plug-flow tracer using velocity Q/(w×depth).
        z = self.impact
        depth = self.outletStageM - P["ports"][1]["bedM"]
        elapsed = 0.0
        for (a, _), (b, _) in zip(self.sections, self.sections[1:]):
            lo = max(a, z)
            if lo < b:
                elapsed += (self.width(lo)+self.width(b))/2 * (b-lo) * depth / self.dischargeM3S
        return elapsed

    def tracer(self, elapsed, cross=0.0):
        if elapsed < self.approach_time:
            accel = (self.lipSpeedMps - self.vin) / self.approach_time
            d = self.vin*elapsed + 0.5*accel*elapsed**2
            w, y = self.approach(d)
            return cross*w, d, y+0.006
        t = elapsed - self.approach_time
        if t < self.time:
            d, y, _, _, _ = self.flight(t)
            return cross*self.lipWidthM, d+0.004, y+0.007
        remaining = t - self.time
        d = self.impact
        depth = self.outletStageM - P["ports"][1]["bedM"]
        for (a, _), (b, _) in zip(self.sections, self.sections[1:]):
            lo = max(a, d)
            if lo >= b:
                continue
            w0, w1 = self.width(lo), self.width(b)
            span = b-lo
            duration = (w0+w1)/2 * span * depth/self.dischargeM3S
            if remaining <= duration:
                # Stable positive solution of w0*s + (w1-w0)*s^2/(2*span) = target.
                target = remaining * self.dischargeM3S / depth
                rise = (w1-w0)/span
                offset = 2*target / (w0 + math.sqrt(w0*w0 + 2*rise*target))
                d = lo + offset
                break
            remaining -= duration
            d = b
        return cross*self.lipWidthM, d, self.outletStageM+.009


def lerp(a, b, t):
    return a + (b-a)*t


def collection(scene, label):
    col = bpy.data.collections.new(label)
    scene.collection.children.link(col)
    return col


def move_to(obj, col):
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def empty(col, label, p=(0, 0, 0), size=.075):
    obj = bpy.data.objects.new(label, None)
    col.objects.link(obj)
    obj.location = p
    obj.empty_display_size = size
    return obj


def mesh_obj(col, name, verts, faces, mat=None, uv=None, thickness=None, smooth=True):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    if mat:
        mesh.materials.append(mat)
    if uv:
        layer = mesh.uv_layers.new(name="Flow")
        for loop in mesh.loops:
            layer.data[loop.index].uv = uv[loop.vertex_index]
    if thickness:
        attr = mesh.attributes.new("thickness_m", 'FLOAT', 'POINT')
        attr.data.foreach_set("value", thickness)
    for poly in mesh.polygons:
        poly.use_smooth = smooth
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    return obj


def regular_mesh(n, m, fn):
    verts, uv, depths = [], [], []
    for row in range(n+1):
        for col in range(m+1):
            u, v = col/m, row/n
            p, depth = fn(u, v)
            verts.append(p)
            uv.append((u, v))
            depths.append(depth)
    return verts, uv, depths


def surface_faces(n, m):
    return [(i*(m+1)+j, i*(m+1)+j+1, (i+1)*(m+1)+j+1, (i+1)*(m+1)+j)
            for i in range(n) for j in range(m)]


def film_point(flow, u, v, phase, under=False):
    t = v*flow.time
    z, y, h, nd, nh = flow.flight(t)
    envelope = math.sin(math.pi*v)**0.8
    width = flow.lipWidthM*(1 + envelope*(.008*math.cos(17.6*v-TAU*phase)-.012*v))
    x = (u-.5)*width
    broad = math.sin(TAU*(u*7.7+v*.85) + .42*math.sin(27*u+9*v))
    narrow = math.sin(TAU*(u*18.1 - v*.5 + .13*math.sin(21*u)))
    motion = math.sin(TAU*(3*v-phase)+5*u) + .39*math.sin(TAU*(6*v-2*phase)-27*u)
    broad_shatter = .0029*(v**8)*math.sin(TAU*(u*16.3+2*v-phase)) if v<.998 else 0
    deflect = envelope * (.00165*broad + .0007*narrow + .0013*motion + broad_shatter)
    return (x, z + nd*deflect - (nd*h if under else 0), y + nh*deflect - (nh*h if under else 0)), h


def film_arrays(flow, n, m, phase):
    datasets = [regular_mesh(n, m, lambda u,v: film_point(flow,u,v,phase,under)) for under in (False, True)]
    return tuple(a+b for a,b in zip(*datasets))


def film_faces(n, m):
    faces = surface_faces(n,m)
    count = (n+1)*(m+1)
    rim = list(range(m+1)) + [i*(m+1)+m for i in range(1,n+1)]
    rim += [n*(m+1)+j for j in range(m-1,-1,-1)]
    rim += [i*(m+1) for i in range(n-1,0,-1)]
    sides = [(b,a,a+count,b+count) for a,b in zip(rim,rim[1:]+rim[:1])]
    return faces + [tuple(count+k for k in reversed(f)) for f in faces] + sides


def animate_shape(obj, points, count=12, step=2):
    obj.shape_key_add(name="Base · maillage éditable")
    for idx in range(1, count):
        key = obj.shape_key_add(name=f"Ondulation {idx:02d}")
        for vert, p in zip(key.data, points(idx/count)):
            vert.co = p
        for start in range(0, DURATION*FPS+1, count*step):
            peak = 1+start+idx*step
            if peak-step > DURATION*FPS+1:
                break
            for frame, value in [(peak-step,0),(peak,1),(peak+step,0)]:
                key.value = value
                key.keyframe_insert(data_path="value", frame=frame)
    animation = obj.data.shape_keys.animation_data.action
    bag = animation.layers[0].strips[0].channelbag(obj.data.shape_keys.animation_data.action_slot)
    for curve in bag.fcurves:
        for point in curve.keyframe_points:
            point.interpolation = 'LINEAR'


def principled(name, color, roughness, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    b = mat.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = (*color,1)
    b.inputs['Roughness'].default_value = roughness
    b.inputs['Metallic'].default_value = metallic
    return mat, b


def noise_node(nodes, links, coord, scale, detail=3, roughness=.56):
    n = nodes.new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value = scale
    n.inputs['Detail'].default_value = detail
    n.inputs['Roughness'].default_value = roughness
    links.new(coord, n.inputs['Vector'])
    return n.outputs['Fac']


def ramp_color(nodes, links, val, stops):
    ramp = nodes.new('ShaderNodeValToRGB')
    colors = ramp.color_ramp
    for i, (p, rgb) in enumerate(stops):
        el = colors.elements[i] if i < 2 else colors.elements.new(p)
        el.position, el.color = p, (*rgb,1)
    links.new(val, ramp.inputs[0])
    return ramp.outputs[0]


def scale_vector(nodes, links, coord, size):
    node = nodes.new('ShaderNodeVectorMath')
    node.operation = 'MULTIPLY'
    node.inputs[1].default_value = size
    links.new(coord, node.inputs[0])
    return node.outputs[0]


def relief(nodes, links, b, height, strength, distance):
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = strength
    bump.inputs['Distance'].default_value = distance
    links.new(height, bump.inputs['Height'])
    links.new(bump.outputs[0], b.inputs['Normal'])


def rock_material(name, wet=False, soil=False):
    mat, b = principled(name, (.13,.103,.071), .38 if wet else .77)
    n, l = mat.node_tree.nodes, mat.node_tree.links
    local = n.new('ShaderNodeTexCoord').outputs['Object']
    scale = (4,4,50) if not soil else (10,10,9)
    strata = noise_node(n,l,scale_vector(n,l,local,scale),1.0,5)
    grit = noise_node(n,l,local,178,3)
    mix = n.new('ShaderNodeMath')
    mix.operation = 'MULTIPLY_ADD'
    l.new(strata,mix.inputs[0])
    mix.inputs[1].default_value = .79
    fine = n.new('ShaderNodeMath')
    fine.operation = 'MULTIPLY'
    l.new(grit, fine.inputs[0])
    fine.inputs[1].default_value = .21
    l.new(fine.outputs[0], mix.inputs[2])
    if soil:
        stops = [(.24,(.024,.019,.009)),(.51,(.082,.064,.037)),(.74,(.166,.136,.08))]
    elif wet:
        stops = [(.24,(.018,.023,.021)),(.51,(.073,.078,.073)),(.75,(.205,.204,.171))]
    else:
        stops = [(.24,(.051,.045,.037)),(.53,(.139,.126,.104)),(.77,(.293,.262,.204))]
    l.new(ramp_color(n,l,mix.outputs[0],stops), b.inputs['Base Color'])
    glints = ramp_color(n,l,strata,[(.24,(.23,.23,.23)),(.74,(.52,.52,.52))]) if wet else ramp_color(n,l,strata,[(.27,(.62,.62,.62)),(.77,(.88,.88,.88))])
    l.new(glints,b.inputs['Roughness'])
    relief(n,l,b,mix.outputs[0],.52,.035 if soil else .024)
    return mat


def water_material(name, sheet=False):
    mat, b = principled(name, (.75,.92,.89), .11 if sheet else .105)
    n, l = mat.node_tree.nodes, mat.node_tree.links
    b.inputs['IOR'].default_value = 1.333
    b.inputs['Transmission Weight'].default_value = .95 if sheet else .98
    b.inputs['Coat Weight'].default_value = .14
    b.inputs['Coat IOR'].default_value = 1.333
    tex = n.new('ShaderNodeTexCoord').outputs['UV']
    direction = (52,3.8,1) if sheet else (17,7,1)
    stretched = scale_vector(n,l,tex,direction)
    phase = n.new('ShaderNodeValue')
    phase.label = "Horloge d'advection en secondes"
    phase.outputs[0].default_value = 0
    phase.outputs[0].keyframe_insert(data_path='default_value', frame=1)
    phase.outputs[0].default_value = DURATION
    phase.outputs[0].keyframe_insert(data_path='default_value', frame=1+DURATION*FPS)
    action = mat.node_tree.animation_data.action
    for curve in action.layers[0].strips[0].channelbag(mat.node_tree.animation_data.action_slot).fcurves:
        for point in curve.keyframe_points:
            point.interpolation = 'LINEAR'
    speed = n.new('ShaderNodeMath')
    speed.operation = 'MULTIPLY'
    speed.inputs[1].default_value = -9.0 if sheet else -1.6
    l.new(phase.outputs[0], speed.inputs[0])
    shift = n.new('ShaderNodeCombineXYZ')
    l.new(speed.outputs[0], shift.inputs['Y'])
    add = n.new('ShaderNodeVectorMath')
    add.operation = 'ADD'
    l.new(stretched,add.inputs[0])
    l.new(shift.outputs[0],add.inputs[1])
    rough = noise_node(n,l,add.outputs[0],1.0,3)
    if sheet:
        l.new(ramp_color(n,l,rough,[(.30,(.31,.53,.49)),(.63,(.91,.98,.955)),(.92,(.98,.99,.97))]), b.inputs['Base Color'])
    l.new(ramp_color(n,l,rough,[(.28,(.052,.052,.052)),(.66,(.22,.22,.22))]), b.inputs['Roughness'])
    relief(n,l,b,rough,.37 if sheet else .28,.016 if sheet else .012)
    output = n.get("Material Output")
    if sheet:
        attr = n.new('ShaderNodeAttribute')
        attr.attribute_name = 'thickness_m'
        if output.inputs.get('Thickness'):
            l.new(attr.outputs['Fac'],output.inputs['Thickness'])
        absorption = n.new('ShaderNodeVolumeAbsorption')
        absorption.inputs[0].default_value = (.27,.69,.62,1)
        absorption.inputs[1].default_value = .82
        l.new(absorption.outputs[0],output.inputs['Volume'])
    if hasattr(mat, "use_raytrace_refraction"):
        mat.use_raytrace_refraction = True
    return mat


def foam_material():
    mat, b = principled('WAT · écume et microbulles',(.86,.95,.93),.26)
    b.inputs['Subsurface Weight'].default_value = .15
    b.inputs['Subsurface Radius'].default_value = (1,.82,.62)
    n,l=mat.node_tree.nodes,mat.node_tree.links
    coord=n.new('ShaderNodeTexCoord').outputs['Object']
    foam=noise_node(n,l,coord,410,2)
    l.new(ramp_color(n,l,foam,[(.23,(.45,.66,.63)),(.53,(.77,.91,.89)),(.77,(.98,.99,.98))]),b.inputs['Base Color'])
    relief(n,l,b,foam,.35,.004)
    return mat


def flat_material(name,color):
    mat,b = principled(name,color,.47)
    b.inputs['Emission Color'].default_value = (*color,1)
    b.inputs['Emission Strength'].default_value = .15
    return mat


def pebble(col, name, p, size, mat, seed, detail=2):
    rng = random.Random(seed)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=detail, radius=1, location=p)
    obj = move_to(bpy.context.object, col)
    obj.name = name
    for vert in obj.data.vertices:
        v = vert.co
        gain = rng.uniform(.87,1.14)
        v.x *= gain*size[0]
        v.y *= gain*size[1]
        v.z = max(-0.74, v.z)*size[2]*gain
    obj.rotation_euler[2] = rng.uniform(0, TAU)
    obj.data.materials.append(mat)
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj


def pebble_field(col, name, records, mats, seed):
    rng = random.Random(seed)
    verts, faces, indices = [], [], []
    for x,z,y,rx,rz,ry,idx in records:
        offset = len(verts)
        for level in range(3):
            for j in range(7):
                angle = TAU*j/7 + rng.uniform(-.13,.13)
                r = [0.71,1,.50][level] * rng.uniform(.81,1.15)
                dy = [-.52,.05,.79][level] * rng.uniform(.82,1.18)
                verts.append((x+rx*r*math.cos(angle),z+rz*r*math.sin(angle),y+ry*dy))
        for level in (0,1):
            for j in range(7):
                base = offset + 7*level
                k = (j+1)%7
                faces.append((base+j,base+k,base+7+k,base+7+j))
                indices.append(idx)
        faces.extend([tuple(offset+j for j in reversed(range(7))),tuple(offset+14+j for j in range(7))])
        indices.extend([idx,idx])
    obj=mesh_obj(col,name,verts,faces,smooth=False)
    for mat in mats:
        obj.data.materials.append(mat)
    for face, idx in zip(obj.data.polygons, indices):
        face.material_index=idx
    return obj


def stone_terrain(col,name,sections,mat,seed,closed=True,half_n=15):
    """Build bed and bank, preserving the wetted band and all section endpoints."""
    rng = random.Random(seed)
    verts=[]
    for d, inner, outer, bed, bank in sections:
        for j in range(2*half_n+1):
            s = (j-half_n)/half_n
            blend = max(0, (abs(s)-.44)/.56)
            x = math.copysign(lerp(inner,outer,blend),s) if blend else (s/.44)*inner
            floor = bed + .009*math.cos(d*34+s*16) * math.sin(math.pi*max(0,1-abs(s)))
            if abs(s)<.48 and (abs(d)<1e-6 or abs(d-LIP)<1e-6 or abs(d-END)<1e-6):
                floor = bed
            y = lerp(floor, bank, math.sin(blend*math.pi/2)) + .019*blend*math.sin(25*d+s*9)
            x += .017*blend*math.sin(d*13+s*8) if abs(s) >= .5 else 0
            drow = d+.022*blend*math.cos(d*11+s*12)
            verts.append((x,drow,y))
    m=half_n*2
    n=len(sections)-1
    faces=surface_faces(n,m)
    if closed:
        rim=list(range(m+1))+[i*(m+1)+m for i in range(1,n+1)]
        rim += [n*(m+1)+j for j in range(m-1,-1,-1)]
        rim += [i*(m+1) for i in range(n-1,0,-1)]
        base=len(verts)
        for index in rim:
            x,d,y=verts[index]
            delta = rng.uniform(-.04,.04)
            verts.append((x*(.96+delta),d+math.copysign(delta*.25,d-.76),-.765+delta*.22))
        faces += [(rim[(k+1)%len(rim)],index,base+k,base+(k+1)%len(rim)) for k,index in enumerate(rim)]
        faces.append(tuple(reversed(range(base,base+len(rim)))))
    obj=mesh_obj(col,name,verts,faces,mat,smooth=False)
    bevel=obj.modifiers.new('Arêtes et strates', 'BEVEL')
    bevel.width=.018
    bevel.segments=2
    bevel.limit_method='ANGLE'
    obj.modifiers.new('Normales de facettes','WEIGHTED_NORMAL')
    return obj


def stage_surface(flow, d, u, phase, approach):
    if approach:
        width, y = flow.approach(d)
        env = math.sin(math.pi*max(0,min(1,d/LIP)))**2
        y += .0028 * env * math.sin(TAU*(d*8 - phase)+u*8)
        depth = y - lerp(P['ports'][0]['bedM'],P['crestBedM'],max(0,d/LIP))
    else:
        width, y = flow.width(d), flow.outletStageM
        dx = (u-.5)*width
        r = math.hypot(dx*.80,(d-flow.impact)*1.21)
        env = 0 if d>=END or d<=P['basinStartM'] else min(1.,(END-d)*8,(d-P['basinStartM'])*19)
        y += env*(.0042*math.exp(-3.2*r)*math.sin(TAU*(r*11.4-phase)) + .0019*math.sin(TAU*(d*4.9-phase)+u*13))
        depth = y-P['ports'][1]['bedM']
    return ((u-.5)*width,d,y), max(0,depth)


def top_mesh(col, flow, name, start, end, mat, is_approach, n=48, m=32):
    def arrays(phase):
        return regular_mesh(n,m,lambda u,v: stage_surface(flow,lerp(start,end,v),u,phase,is_approach))
    verts, uv, depths=arrays(0)
    obj=mesh_obj(col,name,verts,surface_faces(n,m),mat,uv,depths)
    animate_shape(obj, lambda phase: arrays(phase)[0])
    return obj


def stripe(col,name,points,width,mat):
    verts=[]
    for i,(x,z,y) in enumerate(points):
        fac=math.sin(math.pi*(i+0.15)/(len(points)-0.7))**.45
        verts.extend([(x-width*fac/2,z,y),(x+width*fac/2,z,y)])
    faces=surface_faces(len(points)-1,1)
    return mesh_obj(col,name,verts,faces,mat)


def set_pose(obj,t,loc,scale):
    obj.location, obj.scale=loc,scale
    obj.keyframe_insert(data_path='location',frame=1+t*FPS)
    obj.keyframe_insert(data_path='scale',frame=1+t*FPS)


def linear_animation(obj):
    action = obj.animation_data.action
    bag = action.layers[0].strips[0].channelbag(obj.animation_data.action_slot)
    for curve in bag.fcurves:
        for point in curve.keyframe_points:
            point.interpolation = 'LINEAR'


def fx(flow, col, mat, droplets=True):
    rng=random.Random(SEED+50)
    # Continuous foam transport. One mesh for all filaments, shape-key waves and per-raft actions.
    for i in range(30 if droplets else 20):
        x=rng.uniform(-.46,.46)*flow.lipWidthM
        center=flow.impact
        spread=rng.uniform(.012,.13)
        length=rng.uniform(.029,.114)
        width=rng.uniform(.006,.021)
        points=[(x+.007*math.sin(j*.7+i),center+spread + (j/8)*length,flow.outletStageM+.006+.004*math.sin(j/8*math.pi+i)**2) for j in range(9)]
        obj=stripe(col,f'Ecume · filament {i+1:02d}',points,width,mat)
        # Pivot the foam fragment about its formation point for local scoping.
        pivot=Vector((x,center+spread,flow.outletStageM))
        for v in obj.data.vertices:
            v.co-=pivot
        first_arrival=P['firstReleaseS']+flow.time+P['foamDelayS']
        phase=(first_arrival + (i*.022 if i<9 else .24+i*.131))%PERIOD
        for c in range(-1,int(DURATION/PERIOD)+1):
            onset=phase + c*PERIOD
            for elapsed,s,advance in [(-.02,.001,0),(0,.22,0),(.13,1.0,.029),(.88,.7,.205),(1.25,.001,.34)]:
                set_pose(obj,onset+elapsed,(pivot.x*(1+elapsed*.18),pivot.y+advance,pivot.z), (s,s,s))
        linear_animation(obj)
    # Shallow, overlapping lenses at the toe are distinct from the loose downstream filaments.
    cells=[]
    for i in range(149):
        x=rng.uniform(-.48,.48)*flow.lipWidthM
        d=flow.impact + rng.gauss(.017 + .018*math.cos(x*7),.020)
        y=flow.outletStageM + rng.uniform(.0028,.0068)
        size=rng.uniform(.0022,.0108)*(1 + .21*math.cos(38*x))
        cells.append((x,d,y,size,size*rng.uniform(.50,1.35),size*rng.uniform(.18,.42),0))
    froth=pebble_field(col,'Impact · lit de microbulles',cells,[mat],70139)
    base=[v.co.copy() for v in froth.data.vertices]
    def stirred(phase):
        return [(p.x+.0025*math.sin(133*p.x+TAU*phase),p.y+.007*math.sin(p.x*44+TAU*phase),
                 p.z+.0055*math.sin(74*p.x+59*p.y-TAU*phase)) for p in base]
    animate_shape(froth,stirred)
    # A pulse travels from release to reference impact, then spawns ballistic droplets.
    knot=empty(col,'FX · pied de lame (horloge séquence)',(0,flow.impact,flow.outletStageM))
    knot['retard_ecume_s']=P['foamDelayS']
    knot['vol_s']=flow.time
    for i in range(22 if droplets else 10):
        xx=rng.uniform(-.465,.465)*flow.lipWidthM
        yy=rng.uniform(-.026,.061)
        life=rng.uniform(.24,.45)
        start_delay=rng.uniform(.004,.09) if i else 0
        velocity=Vector((rng.uniform(-.29,.29),rng.uniform(.14,.55),rng.uniform(.54,1.12)))
        scale=rng.uniform(.003,.009)
        obj=pebble(col,f'Embrun · {i+1:02d}',(0,0,0),(1,1,1.2),mat,400+i,1)
        for c in range(-1,int(DURATION/PERIOD)+1):
            onset=P['firstReleaseS']+c*PERIOD+flow.time+P['foamDelayS']+start_delay
            start=Vector((xx,flow.impact+yy,flow.outletStageM+.006))
            set_pose(obj,onset-.008,start,(.00001,)*3)
            for j in range(13):
                t=life*j/12
                pos=start+velocity*t+Vector((0,0,-.5*4.8*t*t))
                v=scale*(1-.82*j/12)
                if j==12 or pos.z<flow.outletStageM:
                    v=.00001
                set_pose(obj,onset+t,pos,(v,v,v))
        linear_animation(obj)


def tracers(flow, col):
    colors=[(.021,.22,.31),(.018,.40,.25),(.44,.12,.028)]
    for i, (cross, color) in enumerate(zip((-.26,0,.26),colors)):
        obj=pebble(col,f"Traceur d'essai {i+1}",(0,0,0),(1,1,.8),flat_material(f'Traceur {i+1}',color),100+i,2)
        travel=flow.approach_time + flow.time+flow.basin_travel()
        # Stagger the three marked parcels. Each follows the very same flow field.
        begin=P['firstReleaseS']-flow.approach_time+i*.235
        for k in range(-1,3):
            start=begin+k*(9 if travel>=4.03 else 4.5)
            set_pose(obj,start-.03,flow.tracer(0,cross),(.00001,)*3)
            count=math.ceil(travel*FPS*2)
            for j in range(count+1):
                elapsed=j/count*travel
                set_pose(obj,start+elapsed,flow.tracer(elapsed,cross),(.012,)*3)
            set_pose(obj,start+travel+.03,flow.tracer(travel,cross),(.00001,)*3)
        linear_animation(obj)


def height_probe(objects):
    trees=[BVHTree.FromPolygons([v.co.copy() for v in obj.data.vertices],
           [tuple(f.vertices) for f in obj.data.polygons]) for obj in objects]
    def probe(x,d):
        hits=[tree.ray_cast(Vector((x,d,2)),Vector((0,0,-1)),5)[0] for tree in trees]
        return max((p.z for p in hits if p is not None),default=None)
    return probe


def seated(records, probe):
    for x,d,_y,rx,rz,ry,idx in records:
        height=probe(x,d)
        if height is not None:
            yield x,d,height+.11*ry,rx,rz,ry,idx


def support(scene, rock, wet, soil, moss):
    col=collection(scene,'SUPPORTS_LAB · profil et témoins originaux')
    rock_start=[
        (-.045,.30,.48,-.085,.106), (0,.30,.52,-.085,.132),(.09,.30,.55,-.077,.158),
        (.22,.30,.54,-.068,.135),(.344,.302,.52,-.0648,.113),(LIP,.303,.50,P['crestBedM'],.076)]
    crest=stone_terrain(col,'LAB_GEO143 · strates amont et lèvre détachée',rock_start,wet,42)
    bed=[
        (.405,.20,.42,-.697,-.29),(.53,.235,.435,-.70,-.34),(.61,.265,.47,-.700,-.393),
        (.77,.388,.57,-.70,-.36),(1.02,.482,.68,-.70,-.31),(1.18,.484,.69,-.70,-.321),
        (1.37,.452,.66,-.70,-.33),(1.61,.365,.55,-.70,-.37),(1.74,.321,.49,-.70,-.39),(1.80,.302,.45,-.70,-.397)]
    pool_bed=stone_terrain(col,'LAB_POOL · bassin et exutoire',bed,wet,278)
    rng=random.Random(SEED+5)
    stones=[]
    for side in (-1,1):
        for i in range(20):
            d=rng.uniform(.51,1.79)
            x=side*rng.uniform(.40,.58)
            stones.append((x,d,rng.uniform(-.63,-.52),rng.uniform(.03,.095),rng.uniform(.02,.10),rng.uniform(.02,.075),i%3))
        for i in range(8):
            x=side*rng.uniform(.397,.525)
            d=rng.uniform(.025,.39)
            stones.append((x,d,rng.uniform(-.051,.026),rng.uniform(.028,.075),rng.uniform(.027,.069),rng.uniform(.030,.074),i%3))
    surface=height_probe([crest,pool_bed])
    pebble_field(col,'LAB · clastes et reliefs de rive',seated(stones,surface),[rock,wet,soil],614)
    patches=[]
    for i in range(112):
        side=rng.choice((-1,1))
        d=rng.uniform(.01,1.68)
        x=side*rng.uniform(.487,.61)
        yy=(.09+rng.uniform(-.022,.026)) if d<.4 else rng.uniform(-.39,-.365)
        patches.append((x,d,yy,rng.uniform(.010,.043),rng.uniform(.012,.043),rng.uniform(.009,.032),i%2))
    pebble_field(col,'LAB · coussinets de mousse',seated(patches,surface),[moss,soil],1910)
    return col


def natural_support(scene, flow, rock, wet, ground, moss, pool):
    col=collection(scene,'CONTEXTE · approche, rive et exutoire témoins')
    # Bed interfaces align with the nominal water rig, no imported assets.
    a = [(-.78,.339,.86,-.051,.23),(-.53,.322,.76,-.065,.205),(-.27,.309,.65,-.08,.175),(0,.30,.52,-.085,.132)]
    down = [(1.8,.302,.45,-.7,-.397),(2.05,.322,.563,-.70,-.34),(2.34,.335,.65,-.72,-.38),(2.57,.356,.78,-.735,-.365)]
    stone_terrain(col,'LAB_APPROACH · amont du raccord',a,wet,700)
    stone_terrain(col,'LAB_OUT · aval du raccord',down,wet,701)
    for name,start,end,is_up in [('Témoin amont',P['approachStartM'],0,True),('Témoin aval',END,P['outletExtensionZM'],False)]:
        def fn(u,v):
            d=lerp(start,end,v)
            height=(flow.approachStageM+(-d)*.036 if is_up else flow.outletStageM-(d-END)*.016)
            width=flow.portWidthM+(abs(d if is_up else d-END))*.093
            return (((u-.5)*width,d,height+.0018*math.sin(math.pi*v)*math.sin(19*u+27*v)),.20)
        verts,uv,depths=regular_mesh(20,30,fn)
        mesh_obj(col,name,verts,surface_faces(20,30),pool,uv,depths)
    rng=random.Random(SEED+101)
    reaches=[(-2.50,P['approachStartM'],True),(P['outletExtensionZM'],4.0,False)]
    for start,end,is_up in reaches:
        def fn(u,v):
            d=lerp(start,end,v)
            y=(flow.approachStageM-d*.036 if is_up else flow.outletStageM-(d-END)*.016)
            width=flow.portWidthM+abs(P['approachStartM'] if is_up else P['outletExtensionZM']-END)*.093
            width += .07*math.sin(d*3.0)*math.sin(math.pi*v)
            return ((u-.5)*width,d,y+.003*math.sin(29*u+v*17)*math.sin(math.pi*v)),.18
        verts,uv,depths=regular_mesh(22,28,fn)
        mesh_obj(col,'Contexte · continuité visuelle '+str(start),verts,surface_faces(22,28),pool,uv,depths)
    bank_objects=[]
    for side in (-1,1):
        vs=[]
        nx, nz=31,65
        for j in range(nz+1):
            d=-2.3+6.2*j/nz
            ramp=max(0,min(1,(d-.38)/.62))
            local_stage=lerp(.125,-.468,ramp)
            edge=(.316 if d<.4 else flow.width(d)/2+.008) if .4<=d<=END else .317+.010*math.sin(d*8)
            if d<.4:
                edge+=max(0,-d)*.009
            if d>END:
                edge+=min(.035,(d-END)*.04)
            for i in range(nx+1):
                t=i/nx
                x=side*(edge+2.55*t)
                shoulder=(1-math.exp(-7*t))*.29
                y=local_stage+shoulder+.28*t + .18*t*math.sin(5.1*t+d*2)+.076*math.sin(d*8+t*7)*min(.6,t)
                vs.append((x,d,y))
        faces=surface_faces(nz,nx)
        if side<0:
            faces=[tuple(reversed(f)) for f in faces]
        bank_objects.append(mesh_obj(col, 'Rive forestière originale ' + str(side),vs,faces,ground))
        edge_pts=[]
        for j in range(nz+1):
            x,d,y=vs[j*(nx+1)]
            edge_pts.extend([(x,d,y),(x*(.96+.025*math.sin(d*9)),d,-.765)])
        mesh_obj(col,'Affleurement de berge '+str(side),edge_pts,surface_faces(nz,1),wet,smooth=False)
    surface=height_probe(bank_objects)
    chips=[]
    mats=[rock,wet,ground,moss]
    for i in range(530):
        d=rng.uniform(-1.7,3)
        x=rng.choice((-1,1))*rng.uniform(.59,1.9)
        t=(abs(x)-.54)/2.35
        center=lerp(.42,-.346,min(1.,max(0,(d-.22)/.8)))
        yy=center+.26*t+.15*t*math.sin(5.1*t+d*2)+.044*math.sin(d*8+t*7)*min(.6,t)
        size=rng.uniform(.013,.072) if i>42 else rng.uniform(.074,.21)
        chips.append((x,d,yy,size,size*rng.uniform(.6,1.51),size*rng.uniform(.32,.68),rng.choices(range(4),weights=(4,1,2,4))[0]))
    pebble_field(col,'Graviers, galets et nappes de mousse',seated(chips,surface),mats,1447)
    for i in range(38):
        d=rng.uniform(-1.46,2.4)
        x=rng.choice((-1,1))*rng.uniform(.64,1.77)
        t=(abs(x)-.54)/2.35
        y=lerp(.42,-.346,min(1., max(0,(d-.22)/.8)))+.26*t+.15*t*math.sin(5.1*t+d*2)
        y=surface(x,d)
        if y is None:
            continue
        # Small generic blades are authored only for this context view.
        blade_mat=flat_material('Feuillage de rive',(.033,.095,.019)) if i==0 or 'blade_mat' not in locals() else blade_mat
        pts=[]
        for j in range(11):
            angle=rng.uniform(0,TAU)
            h=rng.uniform(.059,.235)
            bx=x+rng.uniform(-.054,.054)
            bz=d+rng.uniform(-.063,.063)
            f1 = (math.cos(angle),math.sin(angle))
            width=rng.uniform(.007,.018)
            start=len(pts)
            for k in range(7):
                s=k/6
                bend=h*s*s*.57
                px=bx+f1[0]*bend
                pz=bz+f1[1]*bend
                py=y+h*(1-(1-s)**1.17)-s**3*h*.16
                wid=width*(.72+.75*s-.95*s**3)
                pts.extend([(px-f1[1]*wid/2,pz+f1[0]*wid/2,py),(px+f1[1]*wid/2,pz-f1[0]*wid/2,py)])
        faces=[]
        for start in range(0,len(pts),14):
            faces.extend(tuple(start+i for i in q) for q in surface_faces(6,1))
        mesh_obj(col,'Touffe de rive originale',pts,faces,blade_mat)
    return col


def camera(col,name,p,target,lens,ortho=None):
    data=bpy.data.cameras.new(name)
    obj=bpy.data.objects.new(name,data)
    col.objects.link(obj)
    obj.location=p
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
    data.lens=lens
    data.clip_end=160
    if ortho:
        data.type='ORTHO'
        data.ortho_scale=ortho
    return obj


def light(col,name,kind,p,target,energy,color,size=1):
    data=bpy.data.lights.new(name,kind)
    data.energy=energy
    data.color=color
    obj=bpy.data.objects.new(name,data)
    col.objects.link(obj)
    obj.location=p
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
    if kind=='AREA':
        data.shape='DISK'
        data.size=size
    if kind=='SUN':
        data.angle=size
    return obj


def configure(scene, studio):
    scene.unit_settings.system='METRIC'
    scene.unit_settings.length_unit='METERS'
    scene.unit_settings.scale_length=1
    scene.render.engine='CYCLES'
    scene.cycles.samples=48
    scene.cycles.use_denoising=True
    scene.cycles.max_bounces=8
    scene.cycles.transmission_bounces=6
    scene.render.resolution_x=1920
    scene.render.resolution_y=1280
    scene.render.resolution_percentage=100
    scene.render.fps=FPS
    scene.render.film_transparent=False
    scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.color_mode='RGB'
    scene.frame_start,scene.frame_end=1,round(DURATION*FPS)
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast' if not studio else 'AgX - Medium High Contrast'
    scene.view_settings.exposure=0.35 if studio else .45
    world=bpy.data.worlds.new(scene.name+' · ciel')
    world.use_nodes=True
    if studio:
        world.node_tree.nodes.get('Background').inputs[0].default_value=(.82,.82,.82,1)
        world.node_tree.nodes.get('Background').inputs[1].default_value=.48
        graph=world.node_tree
        white=graph.nodes.new('ShaderNodeBackground')
        white.inputs[0].default_value=(1,1,1,1)
        white.inputs[1].default_value=16
        rays=graph.nodes.new('ShaderNodeLightPath')
        choose=graph.nodes.new('ShaderNodeMixShader')
        graph.links.new(rays.outputs['Is Camera Ray'],choose.inputs[0])
        graph.links.new(graph.nodes.get('Background').outputs[0],choose.inputs[1])
        graph.links.new(white.outputs[0],choose.inputs[2])
        graph.links.new(choose.outputs[0],graph.nodes.get('World Output').inputs[0])
    else:
        sky=world.node_tree.nodes.new('ShaderNodeTexSky')
        sky.sky_type='NISHITA' if 'NISHITA' in sky.bl_rna.properties['sky_type'].enum_items.keys() else 'MULTIPLE_SCATTERING'
        sky.sun_rotation=.83
        sky.sun_elevation=.42
        sky.sun_disc=False
        mix=world.node_tree.nodes.new('ShaderNodeMixRGB')
        mix.inputs[0].default_value=.31
        mix.inputs[1].default_value=(.55,.59,.56,1)
        world.node_tree.links.new(sky.outputs[0],mix.inputs[2])
        world.node_tree.links.new(mix.outputs[0],world.node_tree.nodes.get('Background').inputs[0])
        world.node_tree.nodes.get('Background').inputs[1].default_value=.42
    scene.world=world


def setup_studio(scene):
    stage=collection(scene,'STUDIO · plateau, cartes et lumière')
    lights=collection(scene,'LIGHTS_STUDIO · trois sources')
    cameras=collection(scene,'CAMERAS_STUDIO')
    plate,b=principled('Studio · blanc mat neutre',(.87,.87,.87),.86)
    b.inputs['Emission Color'].default_value=(.85,.85,.85,1)
    b.inputs['Emission Strength'].default_value=.29
    nodes,links=plate.node_tree.nodes,plate.node_tree.links
    pos=nodes.new('ShaderNodeNewGeometry').outputs['Position']
    distance=nodes.new('ShaderNodeVectorMath')
    distance.operation='DISTANCE'
    distance.inputs[1].default_value=(0,.82,-.803)
    links.new(pos,distance.inputs[0])
    wash=nodes.new('ShaderNodeMapRange')
    wash.interpolation_type='SMOOTHERSTEP'
    wash.inputs['From Min'].default_value=.98
    wash.inputs['From Max'].default_value=4.2
    wash.inputs['To Min'].default_value=.29
    wash.inputs['To Max'].default_value=15
    links.new(distance.outputs['Value'],wash.inputs[0])
    # Camera-only wash avoids adding secondary lighting to the water and its specular.
    ray=nodes.new('ShaderNodeLightPath')
    mix=nodes.new('ShaderNodeMix')
    mix.inputs[2].default_value=.29
    links.new(ray.outputs['Is Camera Ray'],mix.inputs[0])
    links.new(wash.outputs[0],mix.inputs[3])
    links.new(mix.outputs[0],b.inputs['Emission Strength'])
    mesh_obj(stage,'Plateau blanc mat — hors livraison jeu',[(-200,-200,-.803),(200,-200,-.803),(200,200,-.803),(-200,200,-.803)],[(0,1,2,3)],plate)
    grey,_=principled('Studio · luxmètre gris diffus à 18 %',(.18,.18,.18),.87)
    grey_card=mesh_obj(stage,'Carte grise 18 % · contrôle uniquement',[(.67,.88,-.797),(.85,.88,-.797),(.85,1.05,-.797),(.67,1.05,-.797)],[(0,1,2,3)],grey)
    grey_card.hide_render=True
    grey_card.hide_set(True)
    light(lights,'Principale grande diffuse', 'AREA', (1.6,2.4,3.7),(0,.7,-.27),520,(1,1,1),3.7)
    light(lights,'Remplissage neutre', 'AREA', (-2.8,1.2,2),(0,.65,-.2),175,(1,1,1),4.4)
    light(lights,'Contre-jour doux','AREA',(.4,-2.2,2.2),(0,.6,-.26),345,(1,1,1),2.75)
    scene.camera=camera(cameras,'Studio · trois quarts aval',(2.38,3.20,2.04),(0,.84,-.34),56,3.19)
    camera(cameras,'Studio · côté fixe',(4.35,1.04,.91),(0,.82,-.27),52,2.43)
    camera(cameras,'Studio · coupe rapprochée',(3.4,.646,-.230),(0,.646,-.230),62,1.12)
    camera(cameras,'Studio · dessus',(.01,.85,3.88),(0,.85,-.30),50,2.20)
    camera(cameras,'Studio · rasant',(.67,2.85,.06),(0,.81,-.43),44,2.10)


def motion(scene, flow, mats, support_col=None, debug=None):
    sheet_mat,pool,foam=mats
    surfaces=collection(scene,'WATER_SURFACE · volumes et raccords')
    fx_col=collection(scene,'FX · impact, écume et embruns découplés')
    ports=collection(scene,'PORTS · IN et OUT métriques')
    guide=collection(scene,'FLOW_GUIDES · lèvre, empreinte et zone sans port')
    validation=collection(scene,'VALIDATION · traceurs désactivables')
    validation.hide_render=True
    validation.hide_viewport=True
    root=empty(ports,'WAT-047 · pivot de pose',size=.12)
    root['profil']=flow.id
    root['debit_m3s']=flow.dischargeM3S
    for record in P['ports']:
        y=flow.approachStageM if record['id']=='IN' else flow.outletStageM
        mark=empty(ports,record['id'],(0,record['zM'],y))
        mark.parent=root
        mark.empty_display_type='ARROWS'
        mark['classe']=record['connectionClass']
        mark['largeur_m']=flow.portWidthM
        mark['fond_m']=record['bedM']
        mark['normale_sortante_xyz_unity']=record['outward']
    lip=empty(guide,'Lèvre · séparation',(0,LIP,flow.lipStageM))
    toe=empty(guide,'Impact de référence',(0,flow.impact,flow.outletStageM))
    lip['epaisseur_m']=flow.flight(0)[2]
    toe['delai_depuis_levre_s']=flow.time
    toe['epaisseur_m']=flow.flight(flow.time)[2]
    flight_obj=empty(guide,'Saut · intervalle sans raccord')
    flight_obj['debut_z_m']=LIP
    flight_obj['fin_z_m']=flow.impact
    flight_obj['connectable']=False
    guide.hide_render=True
    n,m=52,64
    verts,uv,depths=film_arrays(flow,n,m,0)
    obj=mesh_obj(surfaces,'Lame 3D · dessus, dessous et tranches',verts,film_faces(n,m),sheet_mat,uv,depths)
    obj['resolution_longs_travers']=f'{n}×{m}'
    obj['epaisseur_attribut']='thickness_m'
    animate_shape(obj,lambda phase: film_arrays(flow,n,m,phase)[0])
    top_mesh(surfaces,flow,'Approche · surface accélérée',0,LIP,pool,True,28,44)
    top_mesh(surfaces,flow,'Bassin · réception et sortie',P['basinStartM'],END,pool,False,64,44)
    fx(flow,fx_col,foam,flow.id=='nominal')
    tracers(flow,validation)
    return SimpleNamespace(surfaces=surfaces,fx=fx_col,validation=validation,guide=guide,ports=ports,support=support_col)


def timeline(scene,flow):
    for name, t in [
        ('Front IN',P['firstReleaseS']-flow.approach_time),('Détachement',P['firstReleaseS']),
        ('Impact de référence',P['firstReleaseS']+flow.time),
        ('Écume couplée',P['firstReleaseS']+flow.time+P['foamDelayS']),
        ('Sortie traceur',P['firstReleaseS']+flow.time+flow.basin_travel())]:
        marker=scene.timeline_markers.new(name,frame=round(1+t*FPS))
        del marker


def build(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.name='01 · WAT-047 — Studio'
    configure(s,True)
    nom,low=map(Flow,P['states'])
    dry=rock_material('Grès feuilleté · surface sèche')
    wet=rock_material('Grès feuilleté · surface mouillée',True)
    soil=rock_material('Rive · terre humique et grains',soil=True)
    moss,b=principled('Mousse · coussin humide',(.075,.124,.029),.71)
    n,l=moss.node_tree.nodes,moss.node_tree.links
    a=noise_node(n,l,n.new('ShaderNodeTexCoord').outputs['Object'],94,4)
    l.new(ramp_color(n,l,a,[(.25,(.026,.048,.009)),(.53,(.077,.12,.021)),(.81,(.236,.237,.048))]),b.inputs['Base Color'])
    relief(n,l,b,a,.48,.012)
    mats=water_material('WAT · lame réfractive avec épaisseur',True),water_material('WAT · bassin et approche'),foam_material()
    sup=support(s,dry,wet,soil,moss)
    rig=motion(s,nom,mats,sup)
    setup_studio(s)
    timeline(s,nom)
    natural=bpy.data.scenes.new('02 · WAT-047 — Contexte naturel')
    configure(natural,False)
    for col in (sup,rig.surfaces,rig.fx,rig.guide,rig.ports):
        natural.collection.children.link(col)
    bpy.context.window.scene=natural
    natural_support(natural,nom,dry,wet,soil,moss,mats[1])
    cameras=collection(natural,'CAMERAS_CONTEXTE')
    lights=collection(natural,'LIGHTS_CONTEXTE')
    natural.camera=camera(cameras,'Contexte · trois quarts',(-1.82,2.88,1.21),(-.04,.64,-.246),49)
    camera(cameras,'Contexte · angle optique B',(-1.65,2.78,1.25),(-.04,.72,-.28),49)
    camera(cameras,'Contexte · côté fixe', (3.6,.67,.085),(0,.67,-.29),54,2.76)
    light(lights,'Soleil · source jour','SUN',(-1.66,1.27,2.8),(0,.78,-.37),2.3,(1,.91,.79),.102)
    moon=light(lights,'Lune · source lune','SUN',(1.5,2.6,2.7),(0,.9,-.35),.24,(.59,.70,1),.115)
    moon.hide_render=True
    timeline(natural,nom)
    low_scene=bpy.data.scenes.new('03 · WAT-047 — Étiage')
    configure(low_scene,True)
    low_scene.collection.children.link(sup)
    bpy.context.window.scene=low_scene
    motion(low_scene,low,mats,sup)
    setup_studio(low_scene)
    timeline(low_scene,low)
    text=bpy.data.texts.new('WAT-047 — Lisez-moi')
    text.write("WAT-047 — Cascade basse sur seuil / v1 du banc.\n\n"
               "Trois scènes : studio trois quarts, contexte d'origine et étiage.\n"
               "L'eau +Z dans Unity correspond à +Y ici. Le pivot du module est le datum IN.\n"
               "Approche, lame fermée, bassin, traces et FX disposent d'objets ou de clés éditables.\n"
               "Les collections VALIDATION contiennent les traceurs pour le contrôle en mouvement.\n"
               "Les supports LAB sont des éprouvettes originales suivant les fiches planifiées.\n"
               "Les deux contrôles de port sont dans PORTS. Lèvre, impact et saut sont dans FLOW_GUIDES.\n"
               "The source contains only native meshes, materials, lights, constraints and actions.\n")
    for scene,flow in [(s,nom),(natural,nom),(low_scene,low)]:
        f=round(1+(P['firstReleaseS']+flow.time+.225)*FPS)
        scene.frame_set(f)
    bpy.context.window.scene=s
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA'
                area.spaces.active.overlay.show_overlays=False
                area.spaces.active.region_3d.view_camera_zoom=7
    path.parent.mkdir(parents=True,exist_ok=True)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)


if __name__ == '__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--output', type=Path, help="Chemin de travail du fichier Blender")
    options=args.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    output=options.output
    root=SOURCE.parents[2]
    if output is None:
        output=SOURCE/'WAT-047.blend'
        helpers=root/'Tools'/'Blender'
        if (helpers/'evoria_asset_output.py').is_file():
            sys.path.insert(0,str(helpers))
            from evoria_asset_output import rebuild_output
            output=rebuild_output("Water",root,output)
    if output.resolve().is_relative_to(root/'ASSETS_3D_READY') and output.exists():
        raise FileExistsError(output)
    output.parent.mkdir(parents=True,exist_ok=True)
    build(output)
