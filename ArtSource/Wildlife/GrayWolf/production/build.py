import bpy
import bmesh
import json
import math
import os
import sys
from array import array
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from mathutils import Euler, Matrix, Quaternion, Vector


from reproduction import SOURCE_DIR, work_directory

TMP = work_directory()
OUT = TMP / 'WOLF_GRAY_YELLOWSTONE_01_V1.blend'
FPS = 24
CYCLE = 27.0
STRIDE = .70
FRAMES = 109
TAU = math.tau
COAT_SCALE = float(os.environ.get('WOLF_GROOM_SCALE', '1'))


def smooth(a, b, x):
    t = np.clip((x-a)/(b-a), 0., 1.)
    return t*t*(3.-2.*t)


def blend(a,b,t):
    return a+(b-a)*t


def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1.e-9)


def normalized(v):
    return Vector(v).normalized()


def coord(p):
    x,y,z = p
    cheeks = np.exp(-((y+.708)/.117)**2-((z-.312)/.168)**2)
    shoulder = np.exp(-((y+.228)/.105)**2)*smooth(.26,.43,z)
    belly = np.exp(-((y-.002)/.255)**2)*(1-smooth(-.23,-.025,z))
    very_head = smooth(.53,.74,-y)
    tail = smooth(.52,.9,y)*(1-smooth(.02,.24,z))
    nose = smooth(.67,.935,-y)*(1-smooth(.36,.52,z))
    return np.array([x*.83*(1-.21*cheeks-.07*tail),y*.925-.046*nose,
                     (z+.657)*.782 - .014*shoulder + .038*belly - .048*very_head*smooth(.28,.65,z) - .081*tail])


def vector(p):
    return Vector(coord(p))


def collection(name):
    col=bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def move(obj,col):
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    col.objects.link(obj)


def active(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active=obj


def pairs():
    for kind in ('Avant','Arriere'):
        for side,sign in [('G',1.),('D',-1.)]:
            yield kind,side,sign


def geometry():
    bpy.ops.import_scene.gltf(filepath=str(SOURCE_DIR / 'mint.glb'))
    body=next(o for o in bpy.context.scene.objects if o.type=='MESH')
    body.name='Loup · corps, yeux, pieds et truffe'
    move(body,wolf_col)
    active(body)
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    mesh=body.data
    welded=bmesh.new();welded.from_mesh(mesh)
    n_before=len(welded.verts)
    bmesh.ops.remove_doubles(welded,verts=list(welded.verts),dist=.00015)
    bmesh.ops.recalc_face_normals(welded,faces=list(welded.faces))
    print('Maillage après soudure des raccords',n_before,'→',len(welded.verts),
          'arêtes sans paire',sum(not edge.is_manifold for edge in welded.edges),flush=True)
    welded.to_mesh(mesh);welded.free()
    mesh.name='Maillage de base remodelé · Canis lupus'
    raw=np.empty((len(mesh.vertices),3),dtype=np.float64)
    for vert in mesh.vertices:
        raw[vert.index]=vert.co
        vert.co=vector(vert.co)
        eye_zone=np.exp(-((raw[vert.index,1]+.811)/.058)**2-((raw[vert.index,2]-.394)/.062)**2)*smooth(.047,.094,abs(raw[vert.index,0]))
        vert.co.z+=float(.18*(raw[vert.index,2]-.394)*eye_zone)
    mesh.update()
    for poly in mesh.polygons:
        poly.use_smooth=True
    material=mesh.materials[0]
    material.name='Pigmentation de la peau, truffe, coussinets et iris'
    for node in material.node_tree.nodes:
        if node.type=='NORMAL_MAP':
            node.inputs['Strength'].default_value=.21
    body['Base du maillage']='Gray Wolf par Mint · CC0 1.0 · proportions remaniées'
    body.shape_key_add(name='Base',from_mix=False)
    blink=body.shape_key_add(name='Clignement discret',from_mix=False)
    for vert,p in zip(blink.data,raw):
        x,y,z=p
        zone=np.exp(-((y+.817)/.039)**2-((z-.400)/.030)**2)*smooth(.045,.076,abs(x))
        vert.co.z-=float(.012*zone*smooth(.389,.414,z))
    for f,v in [(1,0.),(33,0.),(35,.88),(38,0.),(72,0.),(74,.93),(77,0.),(109,0.)]:
        blink.value=v;blink.keyframe_insert(data_path='value',frame=f)
    return body,raw


def definitions():
    rig={}
    def add(name,a,b,parent=None,raw_space=True):
        rig[name]=(vector(a),vector(b),parent) if raw_space else (Vector(a),Vector(b),parent)
    add('Trajectoire',(0,0,0),(0,0,.24),raw_space=False)
    add('Bassin',(0,.363,.19),(0,.155,.20),'Trajectoire')
    add('Lombaires',(0,.155,.20),(0,-.045,.23),'Bassin')
    add('Thorax',(0,-.045,.23),(0,-.330,.23),'Lombaires')
    add('Cou.01',(0,-.330,.23),(0,-.510,.332),'Thorax')
    add('Cou.02',(0,-.510,.332),(0,-.661,.360),'Cou.01')
    add('Tete',(0,-.661,.360),(0,-.864,.294),'Cou.02')
    add('Mandibule',(0,-.715,.281),(0,-.912,.237),'Tete')
    for side,sg in [('G',1),('D',-1)]:
        add('Oreille.'+side,(sg*.107,-.646,.486),(sg*.144,-.726,.624),'Tete')
    tail=[(0,.438,.262),(0,.544,.151),(0,.635,.019),(0,.757,-.102),(0,.861,-.170),(0,.933,-.210)]
    for i in range(len(tail)-1):
        add('Queue.%02d'%(i+1),tail[i],tail[i+1],'Bassin' if i==0 else 'Queue.%02d'%i)
    for kind,side,sg in pairs():
        if kind=='Avant':
            shoulder=((sg*.142,-.246,.331),(sg*.157,-.391,.079))
            add('Scapula.'+side,*shoulder,'Thorax')
            pivots=[shoulder[1],(sg*.144,-.267,-.177),(sg*.113,-.396,-.490),(sg*.112,-.448,-.614),(sg*.110,-.524,-.631)]
            names=['Humerus','Radius','Metacarpe','Pied.Av']
            parent='Scapula.'+side
        else:
            pivots=[(sg*.123,.357,.161),(sg*.151,.202,-.113),(sg*.121,.463,-.369),(sg*.110,.389,-.606),(sg*.110,.304,-.628)]
            names=['Femur','Tibia','Metatarse','Pied.Ar']
            parent='Bassin'
        for i,name in enumerate(names):
            name+='.'+side
            add(name,pivots[i],pivots[i+1],parent)
            parent=name
    return rig


def make_rig(mapping):
    arm=bpy.data.armatures.new('Squelette · quadrupède')
    rig=bpy.data.objects.new('RIG · marche et déplacement',arm)
    wolf_col.objects.link(rig)
    active(rig)
    bpy.ops.object.mode_set(mode='EDIT')
    for name,(start,end,parent) in mapping.items():
        bone=arm.edit_bones.new(name);bone.head=start;bone.tail=end
        if parent: bone.parent=arm.edit_bones[parent]
        bone.use_deform=name!='Trajectoire'
    bpy.ops.object.mode_set(mode='OBJECT')
    rig.show_in_front=False
    arm.display_type='OCTAHEDRAL'
    for name in mapping:
        rig.pose.bones[name].rotation_mode='QUATERNION'
        group_name = {'Trajectoire':'Déplacement','Bassin':'Tronc','Tete':'Tête'}.get(name)
        if not group_name:
            group_name='Queue' if name.startswith('Queue') else 'Tête' if name.startswith(('Cou','Oreille','Mandibule')) else 'Tronc' if name in ('Thorax','Lombaires') else 'Membres'
        group=arm.collections.get(group_name) or arm.collections.new(group_name)
        group.assign(arm.bones[name])
    return rig


def weights_for(p,r,mapping):
    x,y,z=r
    side='G' if x>=0. else 'D'
    result={}
    def put(name,weight):
        if weight>.0003:
            result[name]=result.get(name,0.)+float(weight)
    tail=smooth(.411,.540,y)*(1-smooth(.112,.175,abs(x)))
    hind=smooth(.126,.226,y)*(1-smooth(-.105,.195,z))*smooth(.027,.088,abs(x))*(1-smooth(.469,.54,y))
    fore=(1-smooth(-.207,-.093,y))*(1-smooth(-.182,.135,z))*smooth(.028,.097,abs(x))*smooth(-.536,-.465,y)
    if z<-.30 and y<.03: fore=1.
    if z<-.28 and .05<y<.56: hind=1.
    fore*=1-tail;hind*=1-tail
    base=max(0.,1-tail-fore-hind)
    if base>.0003:
        head=smooth(.51,.682,-y)*smooth(.05,.219,z)
        ear=smooth(.479,.554,z)*smooth(.045,.100,abs(x))*smooth(.549,.655,-y)
        jaw=smooth(.684,.789,-y)*(1-smooth(.244,.281,z))*smooth(.091,.165,z)
        neck=smooth(.266,.525,-y)*(1-head)
        neck_upper=smooth(.392,.602,-y)
        pelvic=smooth(.03,.321,y)
        chest=(1-smooth(-.155,.128,y))*(1-pelvic)
        remain=(1-head-neck)*base
        put('Oreille.'+side,base*head*ear)
        put('Mandibule',base*head*jaw*(1-ear))
        put('Tete',base*head*(1-ear)*(1-jaw))
        put('Cou.01',base*neck*(1-neck_upper));put('Cou.02',base*neck*neck_upper)
        put('Bassin',remain*pelvic);put('Thorax',remain*chest);put('Lombaires',remain*(1-pelvic-chest))
    if hind>.0003 or fore>.0003:
        for prefix,total in [(('Humerus','Radius','Metacarpe','Pied.Av'),fore),(('Femur','Tibia','Metatarse','Pied.Ar'),hind)]:
            if total<.0003: continue
            upper,lower,pastern,foot=[n+'.'+side for n in prefix]
            if prefix[0]=='Humerus':
                level1=1-smooth(-.251,-.123,z);level2=1-smooth(-.546,-.438,z);level3=1-smooth(-.617,-.562,z)
            else:
                level1=1-smooth(-.199,-.053,z);level2=1-smooth(-.434,-.309,z);level3=1-smooth(-.618,-.547,z)
            put(upper,total*(1-level1));put(lower,total*level1*(1-level2))
            put(pastern,total*level2*(1-level3));put(foot,total*level3)
    if tail>.0003:
        nodes=[.438,.544,.635,.757,.861,.933]; t=float(np.interp(y,nodes,[0,1,2,3,4,4]))
        i=min(4,int(t));f=t-i;put('Queue.%02d'%(i+1),tail*(1-f))
        if i<4:put('Queue.%02d'%(i+2),tail*f)
    if not result: return {'Thorax':1.}
    norm=sum(result.values());return {name:weight/norm for name,weight in result.items()}


def bind(body,raw,rig,mapping):
    groups={n:body.vertex_groups.new(name=n) for n in mapping if n!='Trajectoire'}
    smooth_group=body.vertex_groups.new(name='Correctif · articulations et épaules')
    for vert,p in zip(body.data.vertices,raw):
        for name,value in weights_for(vert.co,p,mapping).items():
            groups[name].add([vert.index],value,'REPLACE')
        weight=smooth(-.57,-.41,p[2])*(1-smooth(.26,.42,p[2]))*(1-smooth(.48,.60,abs(p[1])))
        if weight>.002: smooth_group.add([vert.index],float(weight),'REPLACE')
    mod=body.modifiers.new('Skinning · volumes conservés','ARMATURE')
    mod.object=rig;mod.use_deform_preserve_volume=True
    correct=body.modifiers.new('Lissage local · plis articulaires','CORRECTIVE_SMOOTH')
    correct.factor=.38;correct.iterations=5;correct.vertex_group=smooth_group.name
    soles={}
    for name in ('Pied.Av.G','Pied.Av.D','Pied.Ar.G','Pied.Ar.D'):
        soles[name]=min(v.co.z for v in body.data.vertices if any(g.group==groups[name].index and g.weight>.999 for g in v.groups))
    return soles


def foot_curve(ph):
    contact=.625
    if ph<contact:
        return STRIDE*(contact/2-ph),0.,0.,True
    t=(ph-contact)/(1-contact)
    cubic=t*t*(3-2*t)
    swing=STRIDE*(cubic-.5*contact-(1-contact)*(2*t**3-3*t*t+t))
    lift=.103*(max(0.,math.sin(math.pi*t))**1.55)
    roll=.29*math.sin(2*math.pi*t)*math.sin(math.pi*t)
    return swing,lift,roll,False


def orientation(a,b,bone):
    d0=bone.tail_local-bone.head_local
    d1=b-a
    return Matrix.Translation(a) @ (d0.rotation_difference(d1) @ bone.matrix_local.to_quaternion()).to_matrix().to_4x4()


def matrix_pose(p,q,bone):
    return Matrix.Translation(p) @ (q@bone.matrix_local.to_quaternion()).to_matrix().to_4x4()


def two_bone(origin,end,length1,length2,elbow_sign):
    link=end-origin
    distance=link.length
    distance=max(abs(length1-length2)+.001,min(length1+length2-.0004,distance))
    direction=link.normalized()
    length=(length1*length1+distance*distance-length2*length2)/(2*distance)
    height=math.sqrt(max(0.,length1*length1-length*length))
    pole=Vector((0.,elbow_sign,0.))
    side=(pole-direction*pole.dot(direction)).normalized()
    return origin+direction*length+side*height, origin+direction*distance


def animate(rig,mapping,soles):
    bones=rig.data.bones
    planted={}
    progress={}
    for frame in range(1,FRAMES+1):
        t=(frame-1)/CYCLE
        phase=t*TAU
        bodymove=Vector((0.,-STRIDE*t,0.))
        # A low double oscillation transfers weight between diagonal supports.
        pelvis_pos=Vector((.018*math.sin(phase+.38),.012*math.sin(2*phase-.2),.010*math.sin(2*phase+.3)))+bodymove
        chest_pos=Vector((.012*math.sin(phase-.73),.010*math.sin(2*phase+.4),.012*math.sin(2*phase-.92)))+bodymove
        hipq=Euler((.029*math.cos(2*phase),.041*math.sin(phase),.025*math.cos(phase)),'XYZ').to_quaternion()
        chestq=Euler((.034*math.cos(2*phase-.66),-.043*math.sin(phase-.3),-.041*math.cos(phase)),'XYZ').to_quaternion()
        poses={}
        def place(name,offset,q=None):
            q=q or Quaternion()
            poses[name]=matrix_pose(bones[name].head_local+offset,q,bones[name])
        def point(name,p):
            return poses[name] @ bones[name].matrix_local.inverted() @ p
        def qrelative(name):
            return poses[name].to_quaternion() @ bones[name].matrix_local.to_quaternion().inverted()
        place('Trajectoire',bodymove);place('Bassin',pelvis_pos,hipq)
        place('Lombaires',pelvis_pos.lerp(chest_pos,.48),hipq.slerp(chestq,.50));place('Thorax',chest_pos,chestq)
        for name,turn in [('Cou.01',(-.015,.009,.012)),('Cou.02',(-.021,.008,.013)),('Tete',(.027,.020,.023)),('Mandibule',(.012,0,0))]:
            parent=mapping[name][2];p=bones[name].head_local
            shift=point(parent,p)-p
            q=qrelative(parent) @ Euler(tuple(value*math.sin(phase+i*.8+.724) for i,value in enumerate(turn)),'XYZ').to_quaternion()
            place(name,shift,q)
        for side,sg in [('G',1),('D',-1)]:
            name='Oreille.'+side;p=bones[name].head_local
            ear= .035*math.sin(phase*.55+sg)+.023*math.sin(phase*1.35+sg)
            q=qrelative('Tete') @ Euler((ear*1.2,sg*.014*math.cos(phase*.7),ear*.6),'XYZ').to_quaternion()
            place(name,point('Tete',p)-p,q)
        for i in range(1,6):
            name='Queue.%02d'%i;parent=mapping[name][2];p=bones[name].head_local
            q=qrelative(parent) @ Euler((.024*math.cos(phase-.34*i),.013*math.sin(phase-.51*i),.075*math.sin(phase-.56*i)),'XYZ').to_quaternion()
            place(name,point(parent,p)-p,q)
        planted[frame]={}
        progress[frame]=[bodymove.y]
        for kind,side,sg in pairs():
            if kind=='Avant':
                prefix=('Humerus','Radius','Metacarpe','Pied.Av');phase_offset=.75 if side=='G' else .25;elbow_sign=1
                blade='Scapula.'+side; p=bones[blade].head_local
                qb=chestq @ Quaternion((1,0,0),.09*math.sin(phase+sg*1.55))
                place(blade,point('Thorax',p)-p,qb)
                parent=blade
            else:
                prefix=('Femur','Tibia','Metatarse','Pied.Ar');phase_offset=0 if side=='G' else .5;elbow_sign=-1;parent='Bassin'
            names=[a+'.'+side for a in prefix]
            upper,lower,pastern,foot=[bones[n] for n in names]
            ph=(t+phase_offset)%1.
            fore,lift,roll,on_ground=foot_curve(ph)
            a=point(parent,upper.head_local)
            home=foot.head_local.copy()
            # Closely spaced rear track and a stable, explicit world-space contact.
            vertical=lift-.004-soles[names[3]]
            foot_shift=Vector((.008*sg*math.sin(math.pi*(ph-.625)/.375)**2 if not on_ground else 0.,-fore,vertical))+bodymove
            e=home+foot_shift
            qfoot=Quaternion((1,0,0),roll)
            d=foot.tail_local-foot.head_local
            pas=pastern.head_local-foot.head_local
            flex = .10*math.sin(2*math.pi*(ph-.625)/.375) if not on_ground else 0.
            c0=e+Quaternion((1,0,0),flex)@pas
            # Release target reach toward the interior of the natural knee bend.
            knee,c=two_bone(a,c0,upper.length,lower.length,elbow_sign)
            poses[names[0]]=orientation(a,knee,upper)
            poses[names[1]]=orientation(knee,c,lower)
            poses[names[2]]=orientation(c,e,pastern)
            poses[names[3]]=orientation(e,e+qfoot@d,foot)
            if on_ground:
                planted[frame][names[3]]=list(e)
        for name,(_,_,parent) in mapping.items():
            bone=rig.pose.bones[name]
            base=bones[name].matrix_local
            if parent:
                base=poses[parent] @ bones[parent].matrix_local.inverted() @ base
            bone.matrix_basis=base.inverted() @ poses[name]
            # Keying the calculated poses keeps the underlying armature editable.
            bone.keyframe_insert(data_path='location',frame=frame,group=name)
            bone.keyframe_insert(data_path='rotation_quaternion',frame=frame,group=name)
        if frame%27==1: print('Marche',frame,flush=True)
    action=rig.animation_data.action
    action.name='Marche · quatre temps avec déplacement'
    action.use_fake_user=True
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    for key in fc.keyframe_points: key.interpolation='LINEAR'
    with (TMP/'appuis.json').open('w') as f: json.dump(planted,f)
    return progress


def references(body,raw,mapping):
    col=collection('Repères · anatomie et mesures')
    col.hide_render=True
    markers={'Garrot anatomique':(0,-.175,.392),'Pointe du sternum':(0,-.405,-.090),'Croupe':(0,.335,.329),'Truffe':(0,-.942,.277),'Pointe de queue':(0,.933,-.210)}
    for name,p in markers.items():
        marker=bpy.data.objects.new(name,None);col.objects.link(marker);marker.empty_display_size=.026;marker.location=vector(p)
        marker.hide_set(True)
    for n in ('Garrot anatomique','Truffe','Pointe de queue'):
        print('Repère',n,list(bpy.data.objects[n].location),flush=True)


def simple_material(name,color,rough):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1.);m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*color,1.);bs.inputs['Roughness'].default_value=rough
    return m


def create_light(name,where,focus,power,size,color):
    l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;l.color=color
    obj=bpy.data.objects.new(name,l);studio_col.objects.link(obj);obj.location=where;track(obj,focus)
    return obj


def track(obj,focus):
    obj.rotation_euler=(Vector(focus)-obj.location).to_track_quat('-Z','Y').to_euler()


def studio():
    scene=bpy.context.scene
    bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,-.005))
    stage=bpy.context.object;stage.name='Sol · ardoise et neige tassée';move(stage,studio_col)
    m=simple_material('Sol de contrôle · schiste mat',(.103,.116,.118),.83);stage.data.materials.append(m)
    nt=m.node_tree; link=nt.links.new
    bs=nt.nodes.get('Principled BSDF');tex=nt.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=4.5;tex.inputs['Detail'].default_value=5.0
    coord_node=nt.nodes.new('ShaderNodeTexCoord');link(coord_node.outputs['Object'],tex.inputs['Vector'])
    ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.16;ramp.color_ramp.elements[0].color=(.027,.033,.036,1);ramp.color_ramp.elements[1].position=.86;ramp.color_ramp.elements[1].color=(.127,.145,.151,1)
    link(tex.outputs['Fac'],ramp.inputs[0]);link(ramp.outputs[0],bs.inputs['Base Color'])
    fine=nt.nodes.new('ShaderNodeTexNoise');fine.inputs['Scale'].default_value=117.;fine.inputs['Detail'].default_value=2.;link(coord_node.outputs['Object'],fine.inputs['Vector'])
    bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.37;bump.inputs['Distance'].default_value=.014;link(fine.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
    scene.world=bpy.data.worlds.new('Ciel neutre');scene.world.use_nodes=True
    world=scene.world.node_tree.nodes['Background'];world.inputs['Color'].default_value=(.23,.279,.31,1);world.inputs['Strength'].default_value=.32
    data=bpy.data.cameras.new('Caméra · suivi de marche');cam=bpy.data.objects.new('Caméra · suivi de marche',data);studio_col.objects.link(cam);scene.camera=cam
    data.lens=50;data.clip_end=700;data.dof.use_dof=False
    fixed_data=bpy.data.cameras.new('Caméra fixe · trajectoire complète');fixed_data.type='ORTHO';fixed_data.ortho_scale=5.8;fixed_data.clip_end=700
    fixed=bpy.data.objects.new('Caméra fixe · trajectoire complète',fixed_data);studio_col.objects.link(fixed)
    fixed.location=(5.4,-1.7,1.66);track(fixed,(0.,-1.42,.51))
    lights=[create_light('Lumière principale', (2.,-2.2,2.65),(0,0,.44),230,2.1,(1.,.909,.82)),
            create_light('Remplissage',(-2.,-1.6,1.5),(0,0,.44),129,2.5,(.77,.87,1.)),
            create_light('Contre-jour',(-.8,1.60,2.6),(0,0,.44),255,1.72,(1.,.95,.84))]
    light_rest=[l.location.copy() for l in lights]
    for frame in range(1,FRAMES+1,3):
        t=(frame-1)/(FRAMES-1); y=-STRIDE*(frame-1)/CYCLE
        cam.location=(blend(2.63,2.91,t),y+blend(-1.95,-1.28,t),blend(1.30,1.23,t))
        track(cam,(0.,y+blend(-.225,.015,t),.48));cam.keyframe_insert(data_path='location',frame=frame);cam.keyframe_insert(data_path='rotation_euler',frame=frame)
        for obj,rest in zip(lights,light_rest):
            obj.location=rest+Vector((0,y,0));track(obj,(0,y,.48));obj.keyframe_insert(data_path='location',frame=frame);obj.keyframe_insert(data_path='rotation_euler',frame=frame)


def documentation(body,rig):
    t=bpy.data.texts.new('LIRE_MOI')
    t.write('''LOUP GRIS · MARCHE

Blender 5.3.0 · 24 images/s · images 1–109 · 4 foulées · déplacement 2,80 m.
Appuyer sur Espace pour lire la marche. Pavé numérique 0 pour la caméra.
La collection de studio peut être masquée pour isoler l’animal.
Une caméra fixe permet également de contrôler le déplacement sur la scène.

RIG
L’armature porte les poses quadrupèdes modifiables. L’action « Marche » anime
la trajectoire, les contacts de quatre pieds, le tronc, la tête, les oreilles,
la mandibule et la queue. Les clignements ont leur propre clé de forme.
La collection de repères donne 81,1 cm au garrot en géométrie de référence.
La démonstration choisie est la marche en ligne droite demandée pour l’essai.

PELAGE
290 000 brins en deux couches de courbes, plus les vibrisses. Les racines
échantillonnent le maillage déformé et chaque brin suit le repère du triangle
qui le porte. La flexion secondaire procédurale est pilotée par la foulée et
le mouvement du thorax. Elle est plus visible sur la collerette et la queue.
Les brins sont complets au rendu, allégés en vue 3D.

RÉFÉRENCES ET CRÉDITS
Maillage statique et textures de départ : Gray Wolf, Mint, CC0 1.0.
https://mint.gg/free-3d-models/gray-wolf
Adaptation de la silhouette, armature, cycle, ancrage et toilettage réalisés
pour ce fichier. Les réglages de volume et de couleur s’inspirent du loup
gris de Yellowstone au pelage d’hiver.
https://www.nps.gov/yell/learn/nature/wolf.htm
https://commons.wikimedia.org/wiki/File:Wolf_in_the_road_near_Artist_Paint_Pots_(38401270711).jpg
https://commons.wikimedia.org/wiki/File:Wolf_portrait_taken_from_a_vehicle_in_a_pullout_(38346221956).jpg
https://www.nps.gov/yell/learn/photosmultimedia/vl_wolf.htm
https://wdfw.wa.gov/sites/default/files/2021-10/trackingwolves.pdf#page=2

Le maillage de tête conserve des détails de surface de sa base texturée.
Cette version utilise un pelage procédural et des poses de marche calculées.
Le contenu prêt à lire se trouve dans ce fichier et ses textures intégrées.
''')


def setup():
    scene=bpy.context.scene
    scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1.
    scene.frame_start=1;scene.frame_end=FRAMES;scene.render.fps=FPS
    scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.use_denoising=True
    scene.cycles.adaptive_threshold=.026;scene.cycles.max_bounces=6
    scene.render.image_settings.file_format='PNG';scene.render.filepath='//rendu-loup/'
    scene.render.resolution_x=1440;scene.render.resolution_y=920;scene.render.resolution_percentage=100
    scene.view_settings.view_transform='AgX'
    for frame,label in [(1,'Marche'),(28,'Foulée 2'),(55,'Foulée 3'),(82,'Foulée 4')]:
        scene.timeline_markers.new(label,frame=frame)
    scene.frame_set(9)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active
                space.region_3d.view_perspective='CAMERA';space.region_3d.view_camera_zoom=3.
                space.shading.color_type='TEXTURE'
                space.overlay.show_overlays=False
    bpy.context.preferences.filepaths.save_version=0


if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    wolf_col=collection('Loup gris · modèle et armature')
    groom_col=collection('Pelage · sous-poil et poils de garde')
    studio_col=collection('Studio · scène de test')
    body,raw=geometry()
    skeleton=definitions();rig=make_rig(skeleton)
    soles=bind(body,raw,rig,skeleton)
    animate(rig,skeleton,soles)
    references(body,raw,skeleton)
    if COAT_SCALE:
        import fur
        fur.groom(body,raw,groom_col,COAT_SCALE,rig)
    studio();setup();documentation(body,rig)
    active(body)
    bpy.ops.file.pack_all()
    output=TMP/'rough.blend' if COAT_SCALE!=1. else OUT
    bpy.ops.wm.save_as_mainfile(filepath=str(output),compress=True)
