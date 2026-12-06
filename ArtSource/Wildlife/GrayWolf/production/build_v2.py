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
OUT = TMP / 'WOLF_GRAY_YELLOWSTONE_01.blend'
FPS = 60
STRIDE = .610
FRAMES = 301
STEPS = 4.
STANCE = .640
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
    torso=smooth(-.38,-.16,y)*(1-smooth(.24,.43,y))*smooth(-.09,.05,z)
    ear=smooth(.49,.65,z)*smooth(.54,.65,-y)
    return np.array([x*.83*(1-.27*cheeks-.08*tail-.07*torso),y*.925-.076*nose,
                     (z+.657)*.782-.021*shoulder+.056*belly-.053*very_head*smooth(.28,.65,z)-.098*tail-.029*ear])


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
    for f,v in [(1,0.),(94,0.),(98,.9),(104,0.),(212,0.),(216,.96),(223,0.),(301,0.)]:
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
    tail_axis=float(np.interp(y,[.438,.544,.635,.757,.861,.933],[.262,.151,.019,-.102,-.170,-.210]))
    # The hock is under the tail in profile and belongs entirely to its leg.
    tail_shape=smooth(.423,.565,y)*smooth(tail_axis-.145,tail_axis-.075,z)*(1-smooth(.127,.192,abs(x)))
    tail=blend(tail_shape,1.,smooth(.532,.644,y))
    lower_limb=1-smooth(-.355,-.174,z)
    hind=smooth(.083,.218,y)*(1-smooth(-.18,.181,z))*smooth(.009,.129,abs(x))
    fore=(1-smooth(-.265,-.164,y))*(1-smooth(-.182,.137,z))*smooth(.028,.104,abs(x))*smooth(-.597,-.411,y)
    fore=blend(fore,1-smooth(.014,.110,y),lower_limb)*(1-tail)
    hind=blend(hind,smooth(.014,.110,y),lower_limb)*(1-tail)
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
                level1=1-smooth(-.283,-.106,z);level2=1-smooth(-.556,-.418,z);level3=1-smooth(-.625,-.503,z)
            else:
                level1=1-smooth(-.218,-.044,z);level2=1-smooth(-.461,-.295,z);level3=1-smooth(-.625,-.493,z)
            # The scapula picks up the proximal soft tissue as the humerus swings.
            proximal=.61*smooth(-.224,.09,z) if prefix[0]=='Humerus' else .51*smooth(-.129,.142,z)
            base_bone='Scapula.'+side if prefix[0]=='Humerus' else 'Bassin'
            put(base_bone,total*(1-level1)*proximal)
            put(upper,total*(1-level1)*(1-proximal));put(lower,total*level1*(1-level2))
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
    bone_names=list(groups)
    which={name:i for i,name in enumerate(bone_names)}
    weights=np.zeros((len(raw),len(bone_names)),np.float32)
    for vert,p in zip(body.data.vertices,raw):
        for name,value in weights_for(vert.co,p,mapping).items():
            weights[vert.index,which[name]]=value
        weight=smooth(-.56,-.39,p[2])*(1-smooth(.30,.46,p[2]))*(1-smooth(.51,.68,abs(p[1])))
        if weight>.002: smooth_group.add([vert.index],float(weight),'REPLACE')
    edges=np.array([list(e.vertices) for e in body.data.edges])
    a,b=np.concatenate((edges[:,0],edges[:,1])),np.concatenate((edges[:,1],edges[:,0]))
    incidence=np.maximum(np.bincount(a,minlength=len(raw)),1)[:,None]
    medial=(1-smooth(.051,.132,np.abs(raw[:,0])))*smooth(.114,.27,raw[:,1])*(1-smooth(-.17,.105,raw[:,2]))
    lam=(.38+.14*medial)*smooth(-.620,-.49,raw[:,2])*(1-.62*smooth(.51,.66,-raw[:,1]))
    for i in range(7):
        average=np.zeros_like(weights);np.add.at(average,a,weights[b]);average/=incidence
        weights+=(average-weights)*lam[:,None]
    weights[weights<.002]=0.
    weights/=np.maximum(weights.sum(axis=1,keepdims=True),1.e-10)
    for j,group_name in enumerate(bone_names):
        group=groups[group_name]
        for i in np.flatnonzero(weights[:,j]):
            group.add([int(i)],float(weights[i,j]),'REPLACE')
    mod=body.modifiers.new('Skinning · volumes conservés','ARMATURE')
    mod.object=rig;mod.use_deform_preserve_volume=True
    correct=body.modifiers.new('Lissage local · plis articulaires','CORRECTIVE_SMOOTH')
    correct.factor=.29;correct.iterations=5;correct.vertex_group=smooth_group.name
    soles={}
    for name in ('Pied.Av.G','Pied.Av.D','Pied.Ar.G','Pied.Ar.D'):
        soles[name]=min(v.co.z for v in body.data.vertices if any(g.group==groups[name].index and g.weight>.999 for g in v.groups))
    return soles


def foot_curve(ph):
    contact=STANCE
    if ph<contact:
        return STRIDE*(contact/2-ph),0.,0.,True
    t=(ph-contact)/(1-contact)
    interpolation=.70*t*t*(3.-2.*t)+.30*t*t*t*(10.+t*(-15.+6.*t))
    swing=STRIDE*(-.5*contact+interpolation-(1.-contact)*t)
    arc=math.sin(math.pi*t)**2
    lift=.072*arc*(1.12-.18*t)
    roll=.15*arc*math.sin(2*math.pi*t)
    return swing,lift,roll,False


def progress(frame):
    r=(frame-1)/(FRAMES-1)
    return STEPS*(r+.048*math.sin(math.pi*r)-.021*math.sin(TAU*r))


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


def reachable_joint(origin,foot,desired,length,max_reach):
    direction=foot-origin
    distance=direction.length
    axis=-direction/max(distance,1.0e-8)
    candidate=desired.normalized()
    align=candidate.dot(axis)
    bound=(distance*distance+length*length-max_reach*max_reach)/(2.*max(distance,1.e-6)*length)
    # Start to rotate the distal segment before the knee reaches extension.
    offset=max(0.,bound-align+.059)
    cap=min(.995,align+offset*float(smooth(0.,.118,offset)))
    if cap>align:
        side=candidate-axis*align
        if side.length_squared<1.0e-9:side=axis.cross(Vector((1,0,0)))
        candidate=(axis*cap+side.normalized()*math.sqrt(1.-cap*cap)).normalized()
    return foot+candidate*length


def animate(rig,mapping,soles):
    bones=rig.data.bones
    planted={}
    previous={}
    for frame in range(1,FRAMES+1):
        t=progress(frame)
        phase=t*TAU
        bodymove=Vector((0.,-STRIDE*t,0.))
        # A low double oscillation transfers weight between diagonal supports.
        pelvis_pos=Vector((.016*math.sin(phase+.38),.010*math.sin(2*phase-.2),-.019+.010*math.sin(2*phase+.3)))+bodymove
        chest_pos=Vector((.010*math.sin(phase-.73),.009*math.sin(2*phase+.4),-.022+.011*math.sin(2*phase-.92)))+bodymove
        hipq=Euler((.029*math.cos(2*phase),.032*math.sin(phase),.018*math.cos(phase)),'XYZ').to_quaternion()
        chestq=Euler((.028*math.cos(2*phase-.66),-.032*math.sin(phase-.3),-.026*math.cos(phase)),'XYZ').to_quaternion()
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
            slow=frame/FPS
            waves=tuple(value*math.sin(phase+i*.8+.724) for i,value in enumerate(turn))
            if name=='Tete':waves=(waves[0]*.63,waves[1]*.70,waves[2]*.75+.022*math.sin(1.7*slow+1.1))
            q=qrelative(parent) @ Euler(waves,'XYZ').to_quaternion()
            place(name,shift,q)
        for side,sg in [('G',1),('D',-1)]:
            name='Oreille.'+side;p=bones[name].head_local
            ear= .035*math.sin(phase*.55+sg)+.023*math.sin(phase*1.35+sg)
            q=qrelative('Tete') @ Euler((ear*1.2,sg*.014*math.cos(phase*.7),ear*.6),'XYZ').to_quaternion()
            place(name,point('Tete',p)-p,q)
        for i in range(1,6):
            name='Queue.%02d'%i;parent=mapping[name][2];p=bones[name].head_local
            q=qrelative(parent) @ Euler((.018*math.cos(phase-.34*i),.011*math.sin(phase-.51*i),.050*math.sin(phase-.56*i)),'XYZ').to_quaternion()
            place(name,point(parent,p)-p,q)
        planted[frame]={}
        for kind,side,sg in pairs():
            if kind=='Avant':
                prefix=('Humerus','Radius','Metacarpe','Pied.Av');phase_offset=.755 if side=='G' else .255;elbow_sign=1
                blade='Scapula.'+side; p=bones[blade].head_local
                qb=chestq @ Quaternion((1,0,0),.075*math.sin(phase+sg*1.55))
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
            home.y+=.047 if kind=='Avant' else -.016
            # Closely spaced rear track and a stable, explicit world-space contact.
            vertical=lift-.004-soles[names[3]]
            swing=(ph-STANCE)/(1.-STANCE)
            foot_shift=Vector((.008*sg*math.sin(math.pi*swing)**2 if not on_ground else 0.,-fore,vertical))+bodymove
            e=home+foot_shift
            qfoot=Quaternion((1,0,0),roll)
            d=foot.tail_local-foot.head_local
            pas=pastern.head_local-foot.head_local
            flex = .11*math.sin(TAU*swing)*(math.sin(math.pi*swing)**2) if not on_ground else 0.
            extension_limit=upper.length+lower.length-.018
            c0=reachable_joint(a,e,Quaternion((1,0,0),flex)@pas,pastern.length,extension_limit)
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
            basis=base.inverted() @ poses[name]
            q=basis.to_quaternion().normalized()
            if name in previous and q.dot(previous[name])<0.:
                q.negate()
            bone.location=basis.to_translation()
            bone.rotation_quaternion=q
            previous[name]=q.copy()
            # Keying the calculated poses keeps the underlying armature editable.
            bone.keyframe_insert(data_path='location',frame=frame,group=name)
            bone.keyframe_insert(data_path='rotation_quaternion',frame=frame,group=name)
        if frame%75==1: print('Marche',frame,flush=True)
    action=rig.animation_data.action
    action.name='Marche · quatre temps avec déplacement'
    action.use_fake_user=True
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    for key in fc.keyframe_points: key.interpolation='LINEAR'
    with (TMP/'appuis_v2.json').open('w') as f: json.dump(planted,f)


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


def trail_stones():
    rng=np.random.default_rng(42)
    template=bmesh.new();bmesh.ops.create_icosphere(template,subdivisions=2,radius=1.)
    template.verts.ensure_lookup_table()
    coordinates=np.array([list(v.co) for v in template.verts]);indices=[tuple(v.index for v in p.verts) for p in template.faces]
    template.free()
    verts=[];faces=[];slots=[]
    for i in range(165):
        x=float(rng.uniform(.22,2.0))*(-1 if i%2 else 1)
        y=float(rng.uniform(-4.3,1.3));size=float(rng.uniform(.008,.04))
        if i<9:
            x=float(rng.uniform(-2.2,-.63));size=float(rng.uniform(.047,.105))
        stretch=rng.uniform(.65,1.28,3);stretch[2]*=.48
        points=(coordinates*stretch)*(size*rng.uniform(.69,1.19,(len(coordinates),1)))
        pivot=float(rng.uniform(0.,math.tau));c,s=math.cos(pivot),math.sin(pivot)
        points=points@np.array([[c,-s,0],[s,c,0],[0,0,1.]])+np.array([x,y,.11*size-.004])
        offset=len(verts);verts.extend(points.tolist());faces.extend(tuple(offset+j for j in f) for f in indices)
        slots.extend([i%3]*len(indices))
    mesh=bpy.data.meshes.new('Graviers et ardoises · dépôt irrégulier');mesh.from_pydata(verts,[],faces);mesh.update()
    gravel=bpy.data.objects.new('Graviers · bords de piste',mesh);studio_col.objects.link(gravel)
    for name,color in [('Schiste',(.067,.080,.086)),('Galet froid',(.16,.149,.124)),('Lichen minéral',(.11,.119,.099))]:
        mesh.materials.append(simple_material(name,color,.9))
    for f,idx in zip(mesh.polygons,slots):f.material_index=idx;f.use_smooth=False


def studio():
    scene=bpy.context.scene
    bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,-.005))
    stage=bpy.context.object;stage.name='Sol · piste de gravier et givre';move(stage,studio_col)
    m=simple_material('Piste · terre froide et givre',(.118,.131,.126),.94);stage.data.materials.append(m)
    nt=m.node_tree; link=nt.links.new
    bs=nt.nodes.get('Principled BSDF');tex=nt.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=2.7;tex.inputs['Detail'].default_value=6.0;tex.inputs['Roughness'].default_value=.67
    coord_node=nt.nodes.new('ShaderNodeTexCoord');link(coord_node.outputs['Object'],tex.inputs['Vector'])
    ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.28;ramp.color_ramp.elements[0].color=(.038,.050,.054,1);ramp.color_ramp.elements[1].position=.69;ramp.color_ramp.elements[1].color=(.25,.285,.289,1)
    mid=ramp.color_ramp.elements.new(.53);mid.color=(.107,.12,.116,1)
    link(tex.outputs['Fac'],ramp.inputs[0]);
    fine=nt.nodes.new('ShaderNodeTexNoise');fine.inputs['Scale'].default_value=136.;fine.inputs['Detail'].default_value=3.1;link(coord_node.outputs['Object'],fine.inputs['Vector'])
    pigment=nt.nodes.new('ShaderNodeMixRGB');pigment.blend_type='MULTIPLY';pigment.inputs[0].default_value=.53
    link(ramp.outputs[0],pigment.inputs[1]);link(fine.outputs['Fac'],pigment.inputs[2]);link(pigment.outputs[0],bs.inputs['Base Color'])
    bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.44;bump.inputs['Distance'].default_value=.013;link(fine.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
    trail_stones()
    scene.world=bpy.data.worlds.new('Ciel neutre');scene.world.use_nodes=True
    world=scene.world.node_tree.nodes['Background'];world.inputs['Color'].default_value=(.23,.279,.31,1);world.inputs['Strength'].default_value=.32
    data=bpy.data.cameras.new('Caméra · suivi de marche');cam=bpy.data.objects.new('Caméra · suivi de marche',data);studio_col.objects.link(cam);scene.camera=cam
    data.lens=50;data.clip_end=700;data.dof.use_dof=False
    fixed_data=bpy.data.cameras.new('Caméra fixe · trajectoire complète');fixed_data.type='ORTHO';fixed_data.ortho_scale=5.8;fixed_data.clip_end=700
    fixed=bpy.data.objects.new('Caméra fixe · trajectoire complète',fixed_data);studio_col.objects.link(fixed)
    fixed.location=(5.4,-1.7,1.66);track(fixed,(0.,-1.42,.51))
    lights=[create_light('Lumière principale', (2.,-2.30,2.65),(0,0,.44),276,1.85,(1.,.875,.73)),
            create_light('Remplissage',(-2.,-1.6,1.5),(0,0,.44),112,2.5,(.73,.85,1.)),
            create_light('Contre-jour',(-.8,1.60,2.6),(0,0,.44),245,1.57,(.91,.955,1.))]
    light_rest=[l.location.copy() for l in lights]
    for frame in range(1,FRAMES+1,6):
        t=(frame-1)/(FRAMES-1); y=-STRIDE*progress(frame)
        cam.location=(blend(2.63,2.91,t),y+blend(-1.95,-1.28,t),blend(1.30,1.23,t))
        track(cam,(0.,y+blend(-.225,.015,t),.48));cam.keyframe_insert(data_path='location',frame=frame);cam.keyframe_insert(data_path='rotation_euler',frame=frame)
        for obj,rest in zip(lights,light_rest):
            obj.location=rest+Vector((0,y,0));track(obj,(0,y,.48));obj.keyframe_insert(data_path='location',frame=frame);obj.keyframe_insert(data_path='rotation_euler',frame=frame)


def documentation(body,rig):
    t=bpy.data.texts.new('LIRE_MOI')
    t.write('''LOUP GRIS · MARCHE

Blender 5.3.0 · 60 images/s · images 1–301 · quatre foulées · 2,44 m.
Espace lance la lecture. Le fichier s’ouvre en caméra et en mode Solide
texturé pour la lecture. Une caméra fixe permet d’inspecter la trajectoire.
Masquer la collection de studio isole l’animal.

RIG
L’armature porte les poses quadrupèdes modifiables. L’action « Marche » anime
la trajectoire, les contacts de quatre pieds, le tronc, la tête, les oreilles,
la mandibule et la queue. Les clignements ont leur propre clé de forme.
La collection de repères indique 80,6 cm au garrot en géométrie de référence.
Les influences de la queue et des pattes sont bornées dans leurs volumes.
Les articulations de la marche ont été recalculées avec des transitions
continues entre levée et appui et des quaternions de signe cohérent.
Les yeux incluent une cornée en géométrie et un iris ambré.
La démonstration choisie est la marche en ligne droite demandée pour l’essai.

PELAGE
290 000 brins en deux couches de courbes, plus les vibrisses. Les racines
échantillonnent le maillage déformé et chaque brin suit le repère du triangle
qui le porte. La flexion secondaire procédurale est pilotée par la foulée et
le mouvement du thorax. Elle est plus visible sur la collerette et la queue.
Les 290 050 brins sont évalués dans Cycles au rendu. La vue 3D utilise
environ 10 000 brins plus courts et plus fins pour la lecture.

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
    scene.sync_mode='FRAME_DROP'
    scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.use_denoising=True
    scene.cycles.preview_samples=8
    scene.cycles.use_preview_denoising=True
    if hasattr(scene.render,'use_motion_blur'):
        scene.render.use_motion_blur=True;scene.render.motion_blur_shutter=.34
    scene.cycles.adaptive_threshold=.026;scene.cycles.max_bounces=6
    scene.render.image_settings.file_format='PNG';scene.render.filepath='//rendu-loup/'
    scene.render.resolution_x=1440;scene.render.resolution_y=920;scene.render.resolution_percentage=100
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    for frame,label in [(1,'Marche'),(72,'Foulée 2'),(141,'Foulée 3'),(214,'Foulée 4')]:
        scene.timeline_markers.new(label,frame=frame)
    scene.frame_set(26)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active
                space.region_3d.view_perspective='CAMERA';space.region_3d.view_camera_zoom=3.
                space.shading.type='SOLID';space.shading.color_type='TEXTURE'
                space.shading.show_cavity=True;space.shading.cavity_type='WORLD'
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
    import face_v2
    face_v2.build(body,rig,wolf_col,vector)
    if COAT_SCALE:
        import fur_v2
        fur_v2.groom(body,raw,groom_col,COAT_SCALE,rig)
    studio();setup();documentation(body,rig)
    active(body)
    bpy.ops.file.pack_all()
    output=TMP/'rough_v2.blend' if COAT_SCALE!=1. else OUT
    bpy.ops.wm.save_as_mainfile(filepath=str(output),compress=True)
