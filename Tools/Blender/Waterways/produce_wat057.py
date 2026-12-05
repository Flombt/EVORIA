"""Build the editable WAT-057 studio and ravine, and export the allowed runtime meshes."""
import argparse
from math import atan, cos, exp, pi, sin, sqrt
from pathlib import Path
import random
import sys

import bmesh
import bpy
from mathutils import Quaternion, Vector
from mathutils.noise import noise_vector, turbulence_vector

HERE = Path(__file__).parent
sys.path.insert(0,str(HERE))
from wat057_hydraulics import B, DESIGN as D, G, H, H0, IMPACT, OUT_HEAD, OUT_WIDTH, ROOT, RUNTIME, SOURCE, TAU, U, section

RNG=random.Random(D["seed"])
Z=Vector((0,0,1))
ZERO=Vector((0,0,0))
MAT={}
EXPORT=[]
STUDIO=None
SITE=None


def v(values):
    return Vector(values)


def rgb(code):
    vals=[int(code[i:i+2],16)/255 for i in (0,2,4)]
    return (*(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in vals),1)


def col(parent,name):
    c=bpy.data.collections.new(name)
    parent.children.link(c)
    return c


def put(collection,name,data):
    ob=bpy.data.objects.new(name,data)
    collection.objects.link(ob)
    return ob


def mesh(collection,name,vtx,faces,materials,uv=None,face_ids=None,*,smooth=False,export=False):
    data=bpy.data.meshes.new(name)
    data.from_pydata(vtx,[],faces)
    data.update()
    assert not data.validate(verbose=False),name
    for m in materials:
        data.materials.append(MAT[m] if isinstance(m,str) else m)
    for i,polygon in enumerate(data.polygons):
        polygon.use_smooth=smooth
        if face_ids:
            polygon.material_index=face_ids[i]
    if uv:
        layer=data.uv_layers.new(name="Flow")
        for loop in data.loops:
            layer.data[loop.index].uv=uv[loop.vertex_index]
    obj=put(collection,name,data)
    if export:
        EXPORT.append(obj)
    return obj


def simple(key,code,rough=.7,metal=0):
    m=bpy.data.materials.new(key)
    m.diffuse_color=rgb(code)
    bsdf=m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value=m.diffuse_color
    bsdf.inputs["Roughness"].default_value=rough
    bsdf.inputs["Metallic"].default_value=metal
    MAT[key]=m
    return m,bsdf


def wiring(tree,value,socket):
    if isinstance(value,bpy.types.NodeSocket):
        tree.links.new(value,socket)
    else:
        socket.default_value=value


def math_node(tree,op,a,b=None,c=None):
    node=tree.nodes.new("ShaderNodeMath"); node.operation=op
    for socket,value in zip(node.inputs,(a,b,c)):
        if value is not None:
            wiring(tree,value,socket)
    return node.outputs[0]


def components(tree,vec):
    node=tree.nodes.new("ShaderNodeSeparateXYZ"); wiring(tree,vec,node.inputs[0])
    return node.outputs[:3]


def vector(tree,x,y,z):
    node=tree.nodes.new("ShaderNodeCombineXYZ")
    for value,sock in zip((x,y,z),node.inputs):
        wiring(tree,value,sock)
    return node.outputs[0]


def noise(tree,vec,scale,detail=2.):
    node=tree.nodes.new("ShaderNodeTexNoise")
    wiring(tree,vec,node.inputs["Vector"])
    node.inputs["Scale"].default_value=scale
    node.inputs["Detail"].default_value=detail
    return node.outputs["Fac"]


def remap(tree,signal,a,b,c,d):
    node=tree.nodes.new("ShaderNodeMapRange")
    node.interpolation_type="SMOOTHSTEP"
    for name,value in zip(("Value","From Min","From Max","To Min","To Max"),(signal,a,b,c,d)):
        wiring(tree,value,node.inputs[name])
    return node.outputs[0]


def palette(tree,signal,colors):
    n=tree.nodes.new("ShaderNodeValToRGB")
    ram=n.color_ramp
    ram.elements[0].position,ram.elements[0].color=colors[0][0],rgb(colors[0][1])
    ram.elements[1].position,ram.elements[1].color=colors[-1][0],rgb(colors[-1][1])
    for stop,c in colors[1:-1]:
        ram.elements.new(stop).color=rgb(c)
    wiring(tree,signal,n.inputs[0])
    return n.outputs[0]


def timer(tree,offset=0):
    n=tree.nodes.new("ShaderNodeValue")
    n.name="Horloge 30 images/s"
    n.outputs[0].driver_add("default_value").driver.expression=f"(frame-1)/{D['previewFps']}+({offset})"
    return n.outputs[0]


def patterns(tree,bsdf,height,distance):
    u,vv,_=components(tree,tree.nodes.new("ShaderNodeTexCoord").outputs["UV"])
    phase=math_node(tree,"SUBTRACT",math_node(tree,"MULTIPLY",vv,distance),timer(tree))
    f=noise(tree,vector(tree,math_node(tree,"MULTIPLY",u,43),math_node(tree,"MULTIPLY",phase,2.1),0),1,3)
    g=noise(tree,vector(tree,math_node(tree,"MULTIPLY",u,15),math_node(tree,"MULTIPLY",phase,3.8),3.7),1,5)
    streak=math_node(tree,"MULTIPLY_ADD",f,.71,math_node(tree,"MULTIPLY",g,.29))
    signal=pulse_mod(tree,timer(tree),math_node(tree,"MULTIPLY",vv,distance))
    strength=math_node(tree,"MULTIPLY_ADD",signal,.16,streak)
    if height:
        strength=math_node(tree,"MULTIPLY_ADD",vv,.17,strength)
    return strength,u,vv


def water_materials():
    for key,dist,is_fall in [("WaterFall",TAU,True),("Approach",D["approachM"]/U,False),("TailWater",2.,False)]:
        mat,shader=simple(key,"5d939a",.19)
        tree=mat.node_tree
        shader.inputs["IOR"].default_value=1.333
        shader.inputs["Coat Weight"].default_value=.31
        shader.inputs["Coat Roughness"].default_value=.17
        fac,u,vv=patterns(tree,shader,is_fall,dist)
        if is_fall:
            colors=[(.08,"2d5664"),(.34,"477783"),(.49,"87b1b8"),(.64,"c7dfdd"),(.85,"f4f9f1")]
            alpha=remap(tree,fac,.12,.65,.42,.99)
        else:
            colors=[(.15,"224b51"),(.44,"407878"),(.63,"83a9a1"),(.8,"cedcd1")]
            alpha=remap(tree,fac,.14,.59,.78,1.0)
        pigment=palette(tree,fac,colors)
        wiring(tree,pigment,shader.inputs["Base Color"])
        wiring(tree,pigment,shader.inputs["Emission Color"])
        shader.inputs["Emission Strength"].default_value=.16 if is_fall else .07
        wiring(tree,alpha,shader.inputs["Alpha"])
        mat.surface_render_method="DITHERED"
        bump=tree.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value=.33
        bump.inputs["Distance"].default_value=.082 if is_fall else .055
        wiring(tree,fac,bump.inputs["Height"])
        wiring(tree,bump.outputs["Normal"],shader.inputs["Normal"])
    m,p=simple("PlungePool","295e57",.24)
    p.inputs["IOR"].default_value=1.333
    p.inputs["Coat Weight"].default_value=.38
    p.inputs["Coat Roughness"].default_value=.15
    tree=m.node_tree
    position=tree.nodes.new("ShaderNodeTexCoord").outputs["Object"]
    xx,yy,_=components(tree,position)
    from_hit=math_node(tree,"SUBTRACT",yy,IMPACT)
    dx=math_node(tree,"MULTIPLY",xx,.62)
    rad=math_node(tree,"SQRT",math_node(tree,"ADD",math_node(tree,"MULTIPLY",dx,dx),
                                               math_node(tree,"MULTIPLY",from_hit,from_hit)))
    phase=math_node(tree,"SUBTRACT",math_node(tree,"MULTIPLY",rad,3.2),
                                         math_node(tree,"MULTIPLY",timer(tree),5.6))
    rings=math_node(tree,"MULTIPLY_ADD",math_node(tree,"SINE",phase),.5,.5)
    clock=timer(tree)
    flow=vector(tree,xx,math_node(tree,"SUBTRACT",yy,math_node(tree,"MULTIPLY",clock,.44)),0)
    n=noise(tree,flow,1.6,4.0)
    f=remap(tree,n,.42,.71,0,1)
    r=remap(tree,rad,.30,4.8,1,0)
    swirl=math_node(tree,"MULTIPLY",r,math_node(tree,"MULTIPLY",f,rings))
    swirl=math_node(tree,"MULTIPLY",swirl,math_node(tree,"MULTIPLY_ADD",pulse_mod(tree,clock,TAU),.46,1.))
    tint=math_node(tree,"MULTIPLY_ADD",n,.40,math_node(tree,"MULTIPLY",swirl,.96))
    pal=palette(tree,tint,[(.06,"1c3e3a"),(.26,"407c70"),(.41,"66a094"),(.55,"a4bdb4"),(.73,"edf4ed")])
    wiring(tree,pal,p.inputs["Base Color"])
    wiring(tree,pal,p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value=.11
    bump=tree.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value=.38; bump.inputs["Distance"].default_value=.075
    wiring(tree,tint,bump.inputs["Height"]); wiring(tree,bump.outputs["Normal"],p.inputs["Normal"])
    simple("Spray","e9f4f4",.23)
    _,white=simple("White","fefefe",.86)
    white.inputs["Emission Color"].default_value=(1,1,1,1)
    white.inputs["Emission Strength"].default_value=.65
    simple("MarkDark","123232",.82)
    simple("MarkLight","f0e2b6",.65)
    simple("Trunk","39362b",.84)
    simple("NeedlesDark","35462e",.76)
    simple("NeedlesLight","526743",.79)
    simple("NeedlesWarm","6e7650",.82)
    simple("Ground","56624a",.88)
    simple("Ridge","4e5e56",.92)


def stone_materials():
    for key,colors in {
        "StoneGrey":("354044","5e6664","81877e"),
        "StoneBand":("423f35","636151","938670"),
        "StoneWet":("232e2e","39494a","667770"),
        "StoneLichen":("414c35","626851","8e9170"),
    }.items():
        mat,shader=simple(key,colors[1],.72 if key!="StoneWet" else .48)
        tree=mat.node_tree
        point=tree.nodes.new("ShaderNodeTexCoord").outputs["Object"]
        xx,yy,zz=components(tree,point)
        coord=vector(tree,math_node(tree,"MULTIPLY",xx,.43),math_node(tree,"MULTIPLY",yy,.48),
                    math_node(tree,"MULTIPLY",zz,1.42))
        broad=noise(tree,coord,1.35,4)
        fine=noise(tree,point,8.5,4)
        grain=math_node(tree,"MULTIPLY_ADD",broad,.77,math_node(tree,"MULTIPLY",fine,.23))
        pal=palette(tree,grain,[(.14,colors[0]),(.5,colors[1]),(.85,colors[2])])
        wiring(tree,pal,shader.inputs["Base Color"])
        r=tree.nodes.new("ShaderNodeBump")
        r.inputs["Strength"].default_value=.43
        r.inputs["Distance"].default_value=.23
        wiring(tree,grain,r.inputs["Height"]); wiring(tree,r.outputs["Normal"],shader.inputs["Normal"])


def band_available(q,drop,detail):
    if drop < 8:
        return True
    lower=min(1.,(drop-8)/18)
    edge=.965-.11*lower
    if abs(q)>edge:
        return low_band(q,drop) if detail else abs(q)<=.96
    if drop<19 or not detail:
        return True
    fissures=(-.67,-.29,.48,.72)
    chance=min(1.,(drop-19)/8)
    return not any(abs(q-a)<(.014+.023*chance) and sin(drop*.62+a*7.7)>.49-.67*chance
                   for a in fissures)


def low_band(q,drop):
    return abs(q)<1 and (cos(drop*.93+q*7)>-.5)


def waterfall(collection,lod,index):
    n=lod["widthSegments"]; rows=lod["heightSegments"]
    coords=[]; uv=[]; faces=[]; cells=set()
    layer_size=(rows+1)*(n+1)
    for side in range(2):
        for j in range(rows+1):
            t=TAU*j/rows
            y,z,w,th=section(t)
            drop=H-z
            forward=v((0,G*t,U)).normalized()
            for i in range(n+1):
                q=2*i/n-1
                active=q*.5*w
                side_roll=sin(drop*.41+q*26)*.086*(j/rows)
                undulate=(.14*sin(q*9+drop*.86)+.060*sin(q*29-drop*1.14))*abs(sin(pi*j/rows))**.45
                swash=.105*(q*q)*sin(pi*j/rows)+side_roll+undulate
                x=active+(sqrt(j/rows)*(.078*sin(drop*.33)+.069*q*sin(drop*.83)))
                z_min=z-.014*(j/rows)**13
                local=v((x,y,z_min))+forward*(swash-th*side*(1.+.075*cos(q*13+z*.44)*(j/rows)))
                coords.append(local)
                uv.append((i/n,j/rows))
    for j in range(rows):
        drop=.5*G*(TAU*(j+.5)/rows)**2
        for i in range(n):
            if band_available(2*(i+.5)/n-1,drop,index<2) or i in (n//2-1,n//2):
                cells.add((j,i))
    for j,i in sorted(cells):
        a=j*(n+1)+i; b=a+1; c=b+n+1; d=c-1
        faces.append((d,c,b,a)); faces.append((a+layer_size,b+layer_size,c+layer_size,d+layer_size))
        for other,(lo,hi) in [((j-1,i),(b,a)),((j,i+1),(c,b)),((j+1,i),(d,c)),((j,i-1),(a,d))]:
            if other not in cells:
                faces.append((hi,lo,lo+layer_size,hi+layer_size))
    ob=mesh(collection,f"WaterSheet_L{index}",coords,faces,["WaterFall"],uv,smooth=True,export=True)
    ob["Q_m3_s"]=D["nominalQ"]
    ob["Hauteur_m"]=H
    ob["Temps_vol_s"]=TAU
    ob["Sections"]=rows
    ob["Colonnes"]=n
    ob["Cellules_retires"]=n*rows-len(cells)
    if index:
        ob.hide_render=True
        ob.hide_viewport=True
    return ob


def sheet_spans(obj,rows,cols):
    half=(rows+1)*(cols+1)
    used=[[] for _ in range(rows+1)]
    for face in obj.data.polygons:
        if max(face.vertices)>=half:
            continue
        for idx in face.vertices:
            used[idx//(cols+1)].append(obj.data.vertices[idx].co.x)
    return [(min(xs),max(xs)) for xs in used]


def interpolate_span(limits,phase):
    index=min(len(limits)-1,phase*(len(limits)-1))
    j=min(int(index),len(limits)-2)
    return tuple(lo+(hi-lo)*(index-j) for lo,hi in zip(limits[j],limits[j+1]))


def match_outline(reference,simplified):
    """Keep the original screen silhouette while fewer interior pieces remain."""
    near,far=D["lods"][0],D["lods"][2]
    limits=sheet_spans(reference,near["heightSegments"],near["widthSegments"])
    rows,cols=far["heightSegments"],far["widthSegments"]
    decimated=sheet_spans(simplified,rows,cols)
    stride=cols+1
    for j,(left,right) in enumerate(decimated):
        target_left,target_right=interpolate_span(limits,j/rows)
        ratio=(target_right-target_left)/(right-left)
        for i in range(stride):
            for layer in (0,(rows+1)*stride):
                vertex=simplified.data.vertices[layer+j*stride+i]
                vertex.co.x=target_left+(vertex.co.x-left)*ratio
    simplified.data.update()


def channel(collection,name,y0,y1,z,width,depth,material,steps=26,export=True):
    points=[]; uv=[]; faces=[]
    n=16
    for j in range(steps+1):
        f=j/steps
        yy=y0+(y1-y0)*f
        for i in range(n+1):
            q=2*i/n-1
            wav=.041*sin(2*pi*f+q*7)*sin(pi*f)*(1-q*q)
            points.append((q*width/2,yy,z+wav))
            uv.append((i/n,f))
    for j in range(steps):
        for i in range(n):
            a=j*(n+1)+i; b=a+1
            faces.append((a,b,b+n+1,a+n+1))
    return mesh(collection,name,points,faces,[material],uv,smooth=True,export=export)


def basin(collection):
    rx,ry=D["basinSurfaceRadiiM"]
    cy=D["basinCenterZ"]
    mouth_y=19.93
    ww=OUT_WIDTH*.5
    rim=[]
    for i in range(100):
        a=2*pi*i/100
        x=rx*cos(a)
        y=cy+ry*sin(a)
        if y>mouth_y:
            continue
        rim.append((x,y))
    rim.extend(((ww,mouth_y),(-ww,mouth_y)))
    rim.sort(key=lambda p:atan_order(p[0],p[1]-cy))
    verts=[(0,cy,0)]+[(x,y,0) for x,y in rim]
    faces=[(0,1+i,1+(i+1)%len(rim)) for i in range(len(rim))]
    uv=[(.5,.5)]+[(.5+x/(2*rx),.5+(y-cy)/(2*ry)) for x,y in rim]
    bowl_water=mesh(collection,"BasinWater",verts,faces,["PlungePool"],uv,smooth=True,export=True)
    channel(collection,"Tailrace",mouth_y,D["outZ"],0.0,OUT_WIDTH,OUT_HEAD,"TailWater",steps=14)
    return bowl_water


def atan_order(x,y):
    from math import atan2
    return atan2(y,x)


def slab(collection, name, x0, x1, top, depth, *, course=.0, export=False):
    i_count,j_count=round((x1-x0)*2.1),76
    points=[]; faces=[]; bands=[]; uv=[]
    for j in range(j_count+1):
        p=j/j_count
        for i in range(i_count+1):
            q=i/i_count
            x=x0+(x1-x0)*q
            zz=-2.9+(top+2.9)*p
            xz=v((x*.28,course,zz*.21))
            edge=noise_vector(xz)
            frac=noise_vector((x*.51,course+9,zz*.38))
            step=.32*sin(zz*2.35 + sin(x*.19)*1.95)+.22*cos(zz*4.6-x*.41)
            hollow=(1-p**7)*(1.35+.56*cos(p*7.7+x*.13))
            y=-.035-hollow + step*sin(pi*p)**.32 + .62*edge.y+.36*frac.y
            if course:
                blend=min(1.,abs(abs(x)-6.45)/4.)
                y+=country_rise(x,p)*blend
                y*=1-.96*p**10*(1-blend)
            else:
                y*=1-.96*p**10
                # A continuous radial notch across the actual crest section.
                if abs(x)<=B*.54 and p>.93:
                    y=min(0.0,y)
            zz+=.31*frac.z*sin(pi*p)
            if p>.85:
                rr=(p-.85)/.15
                zz+=rr*(.42*edge.z+.16*sin(.62*x))
            if not course and abs(x)<B*.54:
                zz=min(zz,H-H0)
                if j==j_count:
                    y=0.0; zz=H-H0
            points.append((x,y,zz)); uv.append((q,p))
    stride=i_count+1
    for j in range(j_count):
        for i in range(i_count):
            a=j*stride+i
            faces.append((a,a+stride,a+stride+1,a+1))
            p=(j+.5)/j_count
            x=x0+(x1-x0)*(i+.5)/i_count
            stratum=sin(38*p+x*.17+.48*sin(x*.40))
            wet=abs(x+.16*sin(p*28))<1.38 and not course
            bands.append(2 if wet else 1 if stratum>.76 else 3 if p>.77 and stratum<-.58 else 0)
    front_count=len(points)
    for i,(x,y,z) in enumerate(tuple(points)):
        points.append((x,-depth-abs(x)*.016,z)); uv.append(uv[i])
    faces.extend(tuple(front_count+n for n in reversed(face)) for face in tuple(faces))
    bands+=bands.copy()
    rim=(list(range(stride))+
         [j*stride+i_count for j in range(1,j_count+1)] +
         [j_count*stride+i for i in range(i_count-1,-1,-1)] +
         [j*stride for j in range(j_count-1,0,-1)])
    for a,b in zip(rim,rim[1:]+rim[:1]):
        faces.append((b,a,a+front_count,b+front_count)); bands.append(0)
    return mesh(collection,name,points,faces,["StoneGrey","StoneBand","StoneWet","StoneLichen"],
                uv,bands,smooth=False,export=export)


def country_rise(x,p):
    return min(5.2,.11*(abs(x)-8)) + 1.15*sin(x*.18+1.8)*sin(pi*p)


def lip_rails(collection):
    for sign in (-1,1):
        px=sign*(B*.5+.67)
        ob=block(collection,"CrestBank_L" if sign<0 else "CrestBank_R",
                 (px,-6.0,H-H0+.22),(1.39,12.0,1.10),"StoneGrey",export=True)
        for vert in ob.data.vertices:
            if vert.co.z>H-H0:
                x,y,z=vert.co
                vert.co.z+=.13*sin(3.21*y+sign)+.11*cos(y*.41+4.0)
    return


def block(collection,name,center,extent,key,*,export=False):
    x,y,z=center; a,b,c=(k/2 for k in extent)
    vertices=[(x+aa*a,y+bb*b,z+cc*c) for cc in (-1,1) for bb in (-1,1) for aa in (-1,1)]
    faces=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
    uv=[(i%2,(i//2)%2) for i in range(8)]
    return mesh(collection,name,vertices,faces,[key],uv,export=export)


def basin_bed(collection):
    center=D["basinCenterZ"]; h=D["basinDepthM"]
    a,b=D["basinBottomRadiiM"]; rx,ry=D["basinSurfaceRadiiM"]
    rings=[(.38*a,.38*b,-h-.02),(a,b,-h),(rx,ry,-.06),(rx+2.25,ry+1.27,.71)]
    verts=[(0,center,-h-.06)]; faces=[]; ids=[]; uv=[(.5,.5)]
    n=96
    for j,(r1,r2,z) in enumerate(rings):
        for i in range(n):
            angle=2*pi*i/n
            px,py=r1*cos(angle),center+r2*sin(angle)
            gate=py>19.83 and abs(px)<OUT_WIDTH*.52
            if gate:
                zz=min(z,-OUT_HEAD)
            else:
                zz=z+(0 if j<2 else (.068+.17*(j==3))*sin(11*angle+1.1))
            verts.append((px,py,zz)); uv.append((px/28+.5,py/28))
    for i in range(n):
        faces.append((0,i+1,(i+1)%n+1)); ids.append(1)
    for j in range(len(rings)-1):
        for i in range(n):
            a=1+j*n+i; b=1+j*n+(i+1)%n
            faces.append((a,a+n,b+n,b))
            ids.append(0 if j==2 else 1)
    obj=mesh(collection,"BasinBed",verts,faces,["StoneGrey","StoneWet"],uv,ids,smooth=True,export=True)
    block(collection,"TailraceSill",(0,21.5,-OUT_HEAD-.27),(OUT_WIDTH,4.0,.54),"StoneWet",export=True)
    return obj


def rock_batch(collection,name,instances,material,detail=2):
    if not instances:
        return
    bm=bmesh.new()
    bmesh.ops.create_icosphere(bm,subdivisions=detail,radius=1)
    bm.verts.ensure_lookup_table()
    bm.verts.index_update()
    seed_mesh=[pt.co.copy() for pt in bm.verts]
    seed_faces=[tuple(p.index for p in f.verts) for f in bm.faces]
    bm.free()
    coords=[]; faces=[]; uv=[]
    for center,scale,shift in instances:
        idx=len(coords)
        for p in seed_mesh:
            warp=1+.22*noise_vector(p*1.93+v((shift,0,1))).z
            local=v((scale[0]*p.x,scale[1]*p.y,scale[2]*p.z))*warp
            ran=Quaternion(Z,shift)
            coords.append(v(center)+ran@local)
            uv.append(((p.x+1)*.5,(p.z+1)*.5))
        faces.extend(tuple(idx+q for q in face) for face in seed_faces)
    return mesh(collection,name,coords,faces,[material],uv)


def ground(collection):
    verts=[]; faces=[]; uv=[]
    n=104; m=75
    rx,ry=D["basinSurfaceRadiiM"]; cy=D["basinCenterZ"]
    for j in range(m+1):
        y=-31+j*85/m
        for i in range(n+1):
            x=-52+i*104/n
            rim=sqrt((x/(rx+1.1))**2+((y-cy)/(ry+.78))**2)
            ridge=1.5+3.18*noise_vector((x*.051,y*.074,1.83)).z
            shoulder=.07*max(0,abs(x)-18)+3.4*max(0.,(-y-3.4)/16)
            base=ridge+shoulder
            z=-3.8+(base+3.8)*min(1.0,max(0.,(rim-.79)/.34))
            if y>=19.62 and abs(x)<OUT_WIDTH*.58:
                z=min(z,-OUT_HEAD-.07)
            if y<-.10:
                z+=11.0*max(0.,min(1.,(-y-1.6)/17))
            verts.append((x,y,z)); uv.append((x/104+.5,(y+31)/85))
    for j in range(m):
        for i in range(n):
            a=j*(n+1)+i
            faces.append((a,a+1,a+n+2,a+n+1))
    return mesh(collection,"Ravine floor and banks",verts,faces,["Ground"],uv,smooth=True)


def conifers(collection):
    twigs={"NeedlesDark":[],"NeedlesLight":[],"NeedlesWarm":[]}
    stems=[]; faces=[]
    spots=[]
    for i in range(52):
        x=RNG.uniform(4.0,44.0)*(-1 if i%2 else 1)
        if i<32:
            y=RNG.uniform(-14.,-.75)
            course=0.0 if abs(x)<6.45 else 1.15 if x<0 else 2.1
            rock_top=H-H0 if course==0 else 30.35 if x<0 else 30.40
            z=rock_top+.42*noise_vector((x*.28,course,rock_top*.21)).z+.16*sin(.62*x)-.19
            x=min(38,max(-38,x))
        else:
            y=RNG.uniform(1.3,20)
            x=(12+abs(x)*.68)*(-1 if i%2 else 1)
            z=1.85+1.1*noise_vector((x*.052,y*.08,0)).z
        spots.append((x,y,z))
    for index,(x,y,z) in enumerate(spots):
        height=RNG.uniform(5.0,12.3)
        sway=RNG.uniform(-.35,.35)
        n=6
        start=len(stems)
        for j in range(7):
            f=j/6
            r=.026*height*(1-f)*.70+.011
            for i in range(n):
                a=2*pi*i/n
                stems.append((x+sway*f*f+r*cos(a),y+r*sin(a),z+height*f))
        for j in range(6):
            for i in range(n):
                a=start+j*n+i; b=start+j*n+(i+1)%n
                faces.append((a,b,b+n,a+n))
        for j in range(8):
            f=.24+j*.092
            r=height*(.18*(1-f)**.75)*RNG.uniform(.81,1.16)
            for i in range(5+j%3):
                angle=2*pi*i/(5+j%3)+j*2.27+RNG.uniform(-.22,.22)
                center=(x+sway*f*f+.57*r*cos(angle),y+.57*r*sin(angle),z+height*f)
                k="NeedlesWarm" if j>4 and (i+index)%7==0 else "NeedlesLight" if (i+j+index)%4==0 else "NeedlesDark"
                twigs[k].append((center,(r*.87,r*.32,height*.078),angle))
                if j<5:
                    center=(center[0]+.43*r*cos(angle),center[1]+.43*r*sin(angle),
                            center[2]+RNG.uniform(-.31,-.06))
                    twigs[k].append((center,(r*.43,r*.24,height*.039),angle+.2))
        twigs["NeedlesLight"].append(((x+sway,y,z+.925*height),(height*.067,height*.062,height*.13),1))
    mesh(collection,"Trunks · forest bench",stems,faces,["Trunk"])
    for key,parts in twigs.items():
        rock_batch(collection,"Needle masses · "+key,parts,key,2)


def flow_shader_banks():
    for key in ("Ground","Ridge"):
        mat=MAT[key]; tree=mat.node_tree; p=tree.nodes["Principled BSDF"]
        co=tree.nodes.new("ShaderNodeTexCoord").outputs["Object"]
        value=noise(tree,co,.77,5)
        colors=[(.12,"394231"),(.47,"58664d"),(.83,"7f8470")]
        wiring(tree,palette(tree,value,colors),p.inputs["Base Color"])


def pulse_mod(tree,time,flight):
    elapsed=math_node(tree,"SUBTRACT",math_node(tree,"SUBTRACT",time,flight),D["pulseStartS"])
    normalized=math_node(tree,"DIVIDE",elapsed,D["pulseDurationS"])
    normalized.node.use_clamp=True
    phase=math_node(tree,"MULTIPLY",normalized,pi)
    window=math_node(tree,"SINE",phase)
    return math_node(tree,"MULTIPLY",window,window)


def particles(collection,name,falling=False):
    count=175 if not falling else 116
    points=[(RNG.uniform(0,2*pi),RNG.uniform(0,1),RNG.uniform(.12,.95)) for _ in range(count)]
    obj=mesh(collection,name,points,[],["Spray"])
    tree=bpy.data.node_groups.new(name,"GeometryNodeTree")
    tree.interface.new_socket(name="Geometry",in_out="INPUT",socket_type="NodeSocketGeometry")
    tree.interface.new_socket(name="Geometry",in_out="OUTPUT",socket_type="NodeSocketGeometry")
    group=tree.nodes.new("NodeGroupInput"); out=tree.nodes.new("NodeGroupOutput")
    position=tree.nodes.new("GeometryNodeInputPosition")
    angle,seed,size=components(tree,position.outputs[0])
    seconds=tree.nodes.new("GeometryNodeInputSceneTime").outputs["Seconds"]
    clock=math_node(tree,"SUBTRACT",seconds,1/D["previewFps"])
    m=lambda op,a,b=None,c=None:math_node(tree,op,a,b,c)
    age=m("FRACT",m("ADD",m("MULTIPLY",clock,.51 if not falling else .66),seed))
    opacity=remap(tree,age,.67,1.,1.,.04)
    if falling:
        first=sqrt(2*20/G)
        flight=m("MULTIPLY_ADD",age,TAU-first,first)
        x=m("MULTIPLY",m("COSINE",angle),m("MULTIPLY_ADD",age,1.32,2.13))
        y=m("MULTIPLY_ADD",flight,U,m("MULTIPLY",size,.36))
        z=m("MULTIPLY_ADD",m("MULTIPLY",flight,flight),-.5*G,H)
        scale=m("MULTIPLY",m("MULTIPLY_ADD",size,.057,.020),opacity)
    else:
        power=pulse_mod(tree,clock,TAU)
        spread=m("MULTIPLY_ADD",size,3.8,1.25)
        radius=m("MULTIPLY",spread,age)
        x=m("MULTIPLY_ADD",m("COSINE",angle),radius,m("MULTIPLY",age,.74))
        y=m("MULTIPLY_ADD",m("SINE",angle),radius,IMPACT)
        z=m("MAXIMUM",.03,m("MULTIPLY",age,m("MULTIPLY_ADD",age,-4.21,
                                                            m("MULTIPLY_ADD",power,1.15,3.91))))
        scale=m("MULTIPLY",m("MULTIPLY_ADD",size,.060,.018),opacity)
    size_attr=tree.nodes.new("GeometryNodeStoreNamedAttribute")
    size_attr.data_type="FLOAT"
    size_attr.domain="POINT"
    size_attr.inputs["Name"].default_value="particle_size"
    wiring(tree,group.outputs[0],size_attr.inputs["Geometry"])
    wiring(tree,scale,size_attr.inputs["Value"])
    stored=tree.nodes.new("GeometryNodeInputNamedAttribute")
    stored.data_type="FLOAT"
    stored.inputs["Name"].default_value="particle_size"
    move=tree.nodes.new("GeometryNodeSetPosition")
    wiring(tree,size_attr.outputs[0],move.inputs["Geometry"])
    wiring(tree,vector(tree,x,y,z),move.inputs["Position"])
    sphere=tree.nodes.new("GeometryNodeMeshIcoSphere")
    sphere.inputs["Subdivisions"].default_value=1
    sphere.inputs["Radius"].default_value=1
    material=tree.nodes.new("GeometryNodeSetMaterial"); material.inputs["Material"].default_value=MAT["Spray"]
    wiring(tree,sphere.outputs["Mesh"],material.inputs["Geometry"])
    inst=tree.nodes.new("GeometryNodeInstanceOnPoints")
    wiring(tree,move.outputs[0],inst.inputs["Points"])
    wiring(tree,material.outputs[0],inst.inputs["Instance"])
    wiring(tree,vector(tree,*([stored.outputs["Attribute"]]*3)),inst.inputs["Scale"])
    wiring(tree,inst.outputs[0],out.inputs[0])
    mod=obj.modifiers.new("Advected droplet trajectories","NODES")
    mod.node_group=tree


def mist(collection):
    extent=D["mistHalfExtentM"]
    cx,cz,cy=D["mistCenterM"]
    size=(2*extent[0],2*extent[2],2*extent[1])
    obj=block(collection,"Impact mist · local volume",(cx,cy,cz),size,"White")
    mat=bpy.data.materials.new("Mist · bounded optical density")
    obj.data.materials[0]=mat
    tree=mat.node_tree
    tree.nodes.remove(tree.nodes["Principled BSDF"])
    tex=tree.nodes.new("ShaderNodeTexCoord")
    x,y,z=components(tree,tex.outputs["Generated"])
    clock=timer(tree)
    m=lambda op,a,b=None,c=None:math_node(tree,op,a,b,c)
    nx=m("SUBTRACT",x,m("MULTIPLY_ADD",z,.055,.47))
    ny=m("SUBTRACT",y,.40)
    nz=m("SUBTRACT",z,.24)
    rr=m("ADD",m("MULTIPLY",m("MULTIPLY",nx,nx),6.1),m("MULTIPLY",m("MULTIPLY",ny,ny),4.8))
    rr=m("ADD",rr,m("MULTIPLY",m("MULTIPLY",nz,nz),2.95))
    coat=remap(tree,rr,.0,1.0,1.0,0.0)
    edge=1.0
    for axis,margin in ((x,.10),(y,.13),(z,.11)):
        edge=m("MULTIPLY",edge,m("MULTIPLY",remap(tree,axis,0,margin,0,1),
                                            remap(tree,axis,1-margin,1,1,0)))
    adv_u=m("SUBTRACT",x,m("MULTIPLY",clock,D["windMps"][0]/size[0]))
    adv_v=m("SUBTRACT",y,m("MULTIPLY",clock,D["windMps"][2]/size[1]))
    adv_w=m("SUBTRACT",z,m("MULTIPLY",clock,.042))
    breakup=noise(tree,vector(tree,adv_u,adv_v,adv_w),5.7,4.2)
    density=m("MULTIPLY",coat,m("MULTIPLY",edge,remap(tree,breakup,.23,.74,0.,.64)))
    density=m("MULTIPLY",density,m("MULTIPLY_ADD",pulse_mod(tree,clock,TAU),.53,1.))
    fog=tree.nodes.new("ShaderNodeVolumeScatter")
    fog.inputs["Color"].default_value=(.85,.94,.96,1)
    fog.inputs["Anisotropy"].default_value=.31
    wiring(tree,density,fog.inputs["Density"])
    wiring(tree,fog.outputs[0],tree.nodes["Material Output"].inputs["Volume"])
    obj["Bornes_m"]=size
    obj["Vent_m_s"]=D["windMps"]
    return obj


def waves(collection):
    # Low, sparse optical crests on the single pool owner.
    for i in range(16):
        a=RNG.uniform(.0,2*pi)
        rx=RNG.uniform(1.1,3.8)
        sy=.6+1.8*RNG.random()
        points=[]; faces=[]
        width=.014 + RNG.uniform(0.,.025)
        for j in range(16):
            turn=a+j*.025
            center=v((rx*cos(turn),IMPACT+sy*sin(turn),.023+.008*sin(j/6)))
            t=sin(pi*j/15)**.67
            drift=v((cos(turn),sin(turn),0))*width*(.32+.67*t)
            points+=(center-drift,center+drift)
            if j:
                faces.append((2*j-2,2*j-1,2*j+1,2*j))
        obj=mesh(collection,f"Foam crest {i+1:02d}",points,faces,["Spray"],smooth=True)
        obj.driver_add("location",2).driver.expression=f"0.013*sin((frame-1)/7+{a:.3f})"


def aim(obj,target):
    obj.rotation_euler=(v(target)-obj.location).to_track_quat("-Z","Y").to_euler()


def camera(collection,name,loc,target,orthographic=None,lens=45):
    data=bpy.data.cameras.new(name)
    obj=put(collection,name,data)
    obj.location=loc
    aim(obj,target)
    if orthographic:
        data.type="ORTHO"
        data.ortho_scale=orthographic
    data.lens=lens
    data.clip_end=3400 if orthographic else 650
    data.passepartout_alpha=1.0
    return obj


def light(collection,name,kind,loc,target,energy,color,size=1):
    data=bpy.data.lights.new(name,kind)
    data.energy=energy
    data.color=color
    if kind=="AREA":
        data.shape="DISK"
        data.size=size
    elif kind=="SUN":
        data.angle=size
    obj=put(collection,name,data)
    obj.location=loc
    aim(obj,target)
    return obj


def scene_settings(scene,sky):
    scene.unit_settings.system="METRIC"
    scene.unit_settings.scale_length=1
    scene.unit_settings.length_unit="METERS"
    scene.render.engine="BLENDER_EEVEE"
    scene.render.fps=D["previewFps"]
    scene.frame_start=1
    scene.frame_end=D["previewSeconds"]*D["previewFps"]
    scene.render.resolution_x=1920
    scene.render.resolution_y=1080
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"
    scene.render.image_settings.color_mode="RGB"
    scene.render.film_transparent=False
    scene.view_settings.view_transform="AgX"
    scene.eevee.taa_render_samples=16
    scene.eevee.volumetric_samples=32
    scene.eevee.shadow_resolution_scale=.56
    scene.world=bpy.data.worlds.new("Sky for "+scene.name)
    scene.world.use_nodes=True
    tree=scene.world.node_tree
    bg=tree.nodes["Background"]
    bg.inputs["Color"].default_value=rgb("d1deea" if sky else "f3f5f7")
    bg.inputs["Strength"].default_value=.44 if sky else 2.1


def scale_mast(collection,view):
    x,y=-7.65,2.4
    block(collection,"Étalon · pied",(x,y,-.17),(.9,.9,.34),"MarkDark")
    for i in range(30):
        block(collection,f"Étalon · m {i+1:02d}",(x,y,i+.5),(.145,.145,1),
              "MarkLight" if (i//5)%2 else "MarkDark")
    for z in (0,10,20,30):
        block(collection,f"Étalon · tiret {z}",(x-.25,y,z),(.64,.13,.06),"MarkDark")
        label=bpy.data.curves.new(f"m_{z}","FONT")
        label.body=f"{z} m"
        label.align_x="RIGHT"
        label.align_y="CENTER"
        label.size=1.03
        label.materials.append(MAT["MarkDark"])
        ob=put(collection,f"Étalon · cote {z}",label)
        ob.location=(x-.64,y+.09,z+.06)
        ob.rotation_euler=(1.571,0,2.54)


def local_data(collection):
    for key,xyz,desc in [
        ("PORT_In",(0,-D["approachM"],H),"Entrée amont, largeur 3,8 m, charge 0,6667 m"),
        ("PORT_Lip",(0,0,H),"Lèvre et pivot vertical, largeur 3,8 m"),
        ("PORT_Impact",(0,IMPACT,0),"Impact du centre balistique"),
        ("PORT_Out",(0,D["outZ"],0),"Sortie aval, largeur 6,5 m, charge 0,7948 m"),
        ("AXIS_1m",(0,1,0),"+1 m aval, repère de conversion"),
    ]:
        ob=put(collection,key,None)
        ob.location=xyz
        ob.empty_display_size=.46
        ob["Controle"]=desc
        EXPORT.append(ob)
    for name,p,size in [
        ("REPERE_LIP",D["lipDomainCenterUnityM"],D["lipDomainM"]),
        ("REPERE_IMPACT",D["impactDomainCenterUnityM"],D["impactDomainM"]),
        ("REPERE_BRUME",D["mistCenterM"],[2*t for t in D["mistHalfExtentM"]]),
    ]:
        ob=block(collection,name,(p[0],p[2],p[1]),(size[0],size[2],size[1]),"MarkDark")
        ob.display_type="WIRE"
        ob.hide_render=True
        ob.hide_set(True)


def add_motion(ob):
    ob.shape_key_add(name="Base SI")
    for phase,key,expr in ((0,"Pulsation A","sin"),(pi/2,"Pulsation B","cos")):
        offset=ob.shape_key_add(name=key)
        offset.slider_min=-1.0
        n=D["lods"][0]["widthSegments"]+1
        m=D["lods"][0]["heightSegments"]+1
        for i,element in enumerate(offset.data):
            f=(i//n%m)/(m-1)
            q=(i%n)/(n-1)
            ease=sin(pi*f)**1.25
            element.co.y+=.078*ease*sin(q*16+f*21+phase)
            element.co.x+=.048*ease*sin(q*7-f*14+phase)
        offset.driver_add("value").driver.expression=f"{expr}((frame-1)*3.1/30)"


def export_fbx(path,objects):
    for ob in bpy.context.selected_objects:
        ob.select_set(False)
    hidden={ob:ob.hide_viewport for ob in objects}
    for ob in objects:
        ob.hide_viewport=False
        ob.select_set(True)
    bpy.ops.export_scene.fbx(filepath=str(path),use_selection=True,
                            axis_forward="-Z",axis_up="Y",apply_unit_scale=True,
                            apply_scale_options="FBX_SCALE_UNITS",bake_anim=False,
                            use_mesh_modifiers=True,mesh_smooth_type="OFF",
                            object_types={"MESH","EMPTY"})
    for ob,value in hidden.items():
        ob.select_set(False)
        ob.hide_viewport=value


def build(path=None):
    if path is None:
        sys.path.insert(0, str(HERE.resolve().parent))
        from evoria_asset_output import rebuild_output
        path = rebuild_output("Water", ROOT, SOURCE / "WAT-057-Grande-chute-verticale.blend")
    elif path.exists():
        raise FileExistsError(path)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    studio=bpy.context.window.scene
    studio.name="01 - Plateau blanc"
    site=bpy.data.scenes.new("02 - Ravin naturel")
    for s,is_site in ((studio,False),(site,True)):
        scene_settings(s,is_site)
        s["Perimetre"]="WAT-057 · démo 30 m · hors V1"
        s["Q_m3_s"]=D["nominalQ"]
        s["Temps_vol_s"]=TAU
        s["Animation"]="Advection + fragmentation géométrique, panache local"
    prototype=col(studio.collection,"WAT-057 · lit et chute")
    site.collection.children.link(prototype)
    solids=col(prototype,"Support d'essai · drainage")
    faces=col(prototype,"Lames éditables · unités SI")
    fx=col(prototype,"Effets bornés")
    pins=col(prototype,"Ports et domaines")
    studio_kit=col(studio.collection,"Plateau et étalon")
    studio_cams=col(studio.collection,"Caméras de contrôle")
    studio_lights=col(studio.collection,"Éclairage plateau")
    site_rock=col(site.collection,"Contexte · relief original")
    site_forest=col(site.collection,"Contexte · forêt originale")
    site_cams=col(site.collection,"Caméras de contrôle · ravin")
    site_lights=col(site.collection,"Éclairage ravin")
    water_materials()
    stone_materials()
    flow_shader_banks()
    sheets=[waterfall(faces,lod,i) for i,lod in enumerate(D["lods"])]
    match_outline(sheets[0],sheets[2])
    channel(faces,"ApproachWater",-D["approachM"],0,H,B,H0,"Approach")
    basin(faces)
    slab(solids,"CrestWall",-6.45,6.45,H-H0,12.4,export=True)
    lip_rails(solids)
    basin_bed(solids)
    local_data(pins)
    particles(fx,"Spray · impact")
    particles(fx,"Drops · lower sheet",True)
    mist(fx)
    waves(fx)
    block(studio_kit,"Plateau blanc mat",(0,0,-3.3),(6400,6400,.3),"White")
    studio.camera=camera(studio_cams,"Studio_3Q",(45,66,40),(0,5.0,13.85),79)
    camera(studio_cams,"Studio_Profil",(78,5.6,19.5),(0,5.6,13.5),72.0)
    camera(studio_cams,"Studio_Dessus",(0,5.0,66),(0,5,0),69)
    scale_mast(studio_kit,studio.camera)
    light(studio_lights,"Diffuse · large softbox","AREA",(18,13,48),(0,5,13),91000,(1,.965,.91),33)
    light(studio_lights,"Remplissage neutre","AREA",(-17,13,22),(0,9,10),33000,(.86,.94,1),30)
    light(studio_lights,"Détourage","AREA",(-6,-18,36),(0,0,18),52000,(.93,.98,1),23)
    light(studio_lights,"Ambiance plateau","SUN",(20,14,60),(0,10,0),1.65,(1,1,1),.43)
    slab(site_rock,"Ravine west extension",-39,-6.37,30.35,22,course=1.15)
    slab(site_rock,"Ravine east extension",6.37,39,30.4,22,course=2.1)
    ground(site_rock)
    rocks=[]
    for i in range(67):
        a=RNG.uniform(0,2*pi)
        x=cos(a)*RNG.uniform(11,14)
        y=10.4+sin(a)*RNG.uniform(9.9,12.1)
        if y>19.65 and abs(x)<4.0:
            continue
        k=RNG.uniform(.36,1.56)
        rocks.append(((x,y,.04),(k,k*RNG.uniform(.72,1.45),k*RNG.uniform(.5,1.1)),a))
    rock_batch(site_rock,"Angular pool blocks",rocks,"StoneGrey",2)
    conifers(site_forest)
    site.camera=camera(site_cams,"Ravin_3Q",(-26,68,23),(-.7,3.8,14.4),lens=32)
    camera(site_cams,"Ravin_Impact",(-11.4,17.1,4.05),(0,7.77,1.62),lens=45)
    camera(site_cams,"Ravin_Lointain",(57,106,38),(0,1,17),lens=46)
    camera(site_cams,"Ravin_Levre",(10,.5,34),(0,-.8,29.3),lens=44)
    light(site_lights,"Soleil · lumière rasante","SUN",(-35,30,51),(0,0,11),3.0,(1,.89,.73),.10)
    light(site_lights,"Ciel diffus","AREA",(19,9,44),(0,3,14),36000,(.63,.8,1),55)
    light(site_lights,"Retour de lumière sur l'eau","AREA",(1,20,23),(0,4,11),8500,(.88,.97,1),22)
    site.world.node_tree.nodes["Background"].inputs["Color"].default_value=rgb("a9c5d5")
    bpy.context.window.scene=studio
    export_fbx(RUNTIME/"WaterfallMeshes.fbx",EXPORT)
    bpy.context.window.scene=site
    export_fbx(RUNTIME/"RavineFixture.fbx",[*site_rock.objects,*site_forest.objects])
    bpy.context.window.scene=studio
    add_motion(sheets[0])
    studio.frame_set(100)
    site.frame_set(100)
    for workspace in bpy.data.workspaces:
        for screen in workspace.screens:
            for area in screen.areas:
                if area.type=="VIEW_3D":
                    area.spaces.active.region_3d.view_perspective="CAMERA"
                    area.spaces.active.region_3d.view_camera_zoom=4
    info=bpy.data.texts.new("WAT-057 · Lecture de la source")
    info.write("WAT-057 Grande chute verticale\n"
               "Prototype hors V1. Deux scènes, unités SI, support et contexte originaux.\n"
               "Le modèle à 30 m et ses ports sont consignés dans Design.json.\n"
               "Les domaines d'essai sont des repères masqués au rendu.\n"
               "Sélectionner la collection Lames éditables pour le mesh et ses clés de forme.\n"
               "Les variantes L1 et L2 sont masquées pour garder un seul propriétaire de la surface.\n"
               "Le panache est local. Pour les limites des calculs consulter le dossier de validation.\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(path))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Chemin de travail du fichier Blender")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    build(args.output)
