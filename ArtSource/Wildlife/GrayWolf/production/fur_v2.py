import bpy
import numpy as np
import math


def smooth(a,b,x):
    t=np.clip((x-a)/(b-a),0.,1.)
    return t*t*(3.-2.*t)


def unit(v):
    return v / np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1.e-9)


class GroomNodes:
    def __init__(self,body):
        tree=bpy.data.node_groups.new('Pelage · ancrage et inertie de marche','GeometryNodeTree')
        self.tree=tree
        self.links=tree.links
        tree.interface.new_socket(name='Géométrie',in_out='INPUT',socket_type='NodeSocketGeometry')
        tree.interface.new_socket(name='Géométrie',in_out='OUTPUT',socket_type='NodeSocketGeometry')
        tree.color_tag='GEOMETRY'
        inp=self.node('NodeGroupInput',(-980,680));out=self.node('NodeGroupOutput',(1230,600))
        info=self.node('GeometryNodeObjectInfo',(-980,300),'Surface skinnée')
        info.transform_space='RELATIVE';info.inputs['Object'].default_value=body
        position=self.node('GeometryNodeInputPosition',(-960,-180))
        coords=[]
        for i in range(3):
            attr=self.attr('Sommet '+str(i),'INT',(-960,-340-180*i))
            sample=self.node('GeometryNodeSampleIndex',(-700,310-235*i),'Sommet évalué '+str(i))
            sample.data_type='FLOAT_VECTOR';sample.domain='POINT'
            self.wire(info.outputs['Geometry'],sample.inputs['Geometry'])
            self.wire(position.outputs[0],sample.inputs['Value'])
            self.wire(attr,sample.inputs['Index']);coords.append(sample.outputs['Value'])
        bary=self.separate(self.attr('Ancrage','FLOAT_VECTOR',(-710,-620)),(-490,-620))
        weighted=[self.vector('SCALE',p,w,(-275,400-i*140)) for i,(p,w) in enumerate(zip(coords,bary))]
        root=self.vector('ADD',self.vector('ADD',weighted[0],weighted[1],(-60,380)),weighted[2],(140,380))
        ab=self.vector('SUBTRACT',coords[1],coords[0],(-475,105))
        ac=self.vector('SUBTRACT',coords[2],coords[0],(-475,-85))
        tangent=self.vector('NORMALIZE',ab,None,(-280,80))
        normal=self.vector('NORMALIZE',self.vector('CROSS_PRODUCT',ab,ac,(-280,-110)),None,(-70,-110))
        binormal=self.vector('CROSS_PRODUCT',normal,tangent,(130,30))
        offsets=self.separate(self.attr('Forme locale','FLOAT_VECTOR',(-490,-380)),(-285,-380))
        flex=self.attr('Souplesse','FLOAT_VECTOR',(-470,-815))
        strengths=self.separate(flex,(-265,-815))
        time=self.node('GeometryNodeInputSceneTime',(-280,-1020))
        speed=self.math('MULTIPLY',time.outputs['Seconds'],math.tau*.8,(-45,-850))
        wave=self.math('ADD',speed,strengths[1],(120,-785))
        impulse=self.node('ShaderNodeValue',(-65,-1130),'Impulsion animée du thorax')
        self.impulse=impulse.outputs[0]
        secondary=self.math('MULTIPLY',self.impulse,75.,(130,-1145))
        signal=self.math('ADD',self.math('SINE',wave,None,(285,-760)),secondary,(380,-648))
        amplitude_y=self.math('MULTIPLY',signal,strengths[0],(465,-675))
        amplitude_x=self.math('MULTIPLY',self.math('COSINE',wave,None,(285,-940)),strengths[2],(440,-890))
        dir_a=self.math('ADD',offsets[0],amplitude_x,(630,-520))
        dir_b=self.math('ADD',offsets[1],amplitude_y,(630,-670))
        off_a=self.vector('SCALE',tangent,dir_a,(480,80))
        off_b=self.vector('SCALE',binormal,dir_b,(480,-130))
        off_c=self.vector('SCALE',normal,offsets[2],(480,-320))
        offset=self.vector('ADD',self.vector('ADD',off_a,off_b,(670,130)),off_c,(840,120))
        viewport=self.node('GeometryNodeIsViewport',(-735,850))
        preview_scale=self.node('GeometryNodeSwitch',(650,395),'Longueurs d’aperçu');preview_scale.input_type='FLOAT'
        self.wire(viewport.outputs[0],preview_scale.inputs['Switch']);preview_scale.inputs['False'].default_value=1.;preview_scale.inputs['True'].default_value=.79
        offset=self.vector('SCALE',offset,preview_scale.outputs[0],(820,120))
        newpos=self.vector('ADD',root,offset,(1000,350))
        idx=self.node('GeometryNodeInputIndex',(-940,1010))
        repeat=self.math('FLOORED_MODULO',idx.outputs[0],29.,(-730,1030))
        omit=self.math('GREATER_THAN',repeat,.5,(-540,1030))
        viewport_omit=self.node('FunctionNodeBooleanMath',(-350,910));viewport_omit.operation='AND'
        self.wire(omit,viewport_omit.inputs[0]);self.wire(viewport.outputs[0],viewport_omit.inputs[1])
        reduce=self.node('GeometryNodeDeleteGeometry',(-140,700),'Densité réduite en vue 3D')
        reduce.domain='CURVE'
        self.wire(inp.outputs[0],reduce.inputs['Geometry']);self.wire(viewport_omit.outputs[0],reduce.inputs['Selection'])
        setpos=self.node('GeometryNodeSetPosition',(1080,620),'Racines et courbure animées')
        self.wire(reduce.outputs[0],setpos.inputs['Geometry']);self.wire(newpos,setpos.inputs['Position'])
        settings=self.node('GeometryNodeSwitch',(1090,930),'Épaisseur selon le mode');settings.input_type='FLOAT'
        self.wire(viewport.outputs[0],settings.inputs['Switch']);settings.inputs['False'].default_value=1.;settings.inputs['True'].default_value=.52
        radius=self.attr('radius','FLOAT',(1260,400))
        radius=self.math('MULTIPLY',radius,settings.outputs[0],(1440,390))
        draw=self.node('GeometryNodeSetCurveRadius',(1600,590),'Rayon fin en vue 3D')
        self.wire(setpos.outputs[0],draw.inputs['Curve']);self.wire(radius,draw.inputs['Radius']);self.wire(draw.outputs[0],out.inputs[0])
        out.location=(1810,590)

    def node(self,key,at,label=''):
        node=self.tree.nodes.new(key);node.location=at
        if label:node.label=label
        return node

    def wire(self,value,target):
        if isinstance(value,bpy.types.NodeSocket):self.links.new(value,target)
        else:target.default_value=value

    def attr(self,name,kind,at):
        n=self.node('GeometryNodeInputNamedAttribute',at,name);n.data_type=kind;n.inputs['Name'].default_value=name
        return n.outputs['Attribute']

    def separate(self,vec,at):
        n=self.node('ShaderNodeSeparateXYZ',at);self.wire(vec,n.inputs[0]);return list(n.outputs)

    def vector(self,operation,a,b,at):
        n=self.node('ShaderNodeVectorMath',at);n.operation=operation;self.wire(a,n.inputs[0]);
        if b is not None:self.wire(b,n.inputs['Scale'] if operation=='SCALE' else n.inputs[1])
        return n.outputs[0]

    def math(self,operation,a,b,at):
        n=self.node('ShaderNodeMath',at);n.operation=operation;self.wire(a,n.inputs[0]);
        if b is not None:self.wire(b,n.inputs[1])
        return n.outputs[0]


def material():
    mat=bpy.data.materials.new('Pelage · pigments agoutis, gris et sépia')
    mat.diffuse_color=(.105,.09,.072,1)
    mat.use_nodes=True
    tree=mat.node_tree;tree.nodes.clear()
    output=tree.nodes.new('ShaderNodeOutputMaterial');output.location=(420,0)
    bs=tree.nodes.new('ShaderNodeBsdfHairPrincipled');bs.location=(100,0)
    bs.parametrization='COLOR';bs.inputs['Roughness'].default_value=.48
    if bs.inputs.get('Radial Roughness'):bs.inputs['Radial Roughness'].default_value=.52
    if bs.inputs.get('IOR'):bs.inputs['IOR'].default_value=1.53
    att=tree.nodes.new('ShaderNodeAttribute');att.location=(-180,0);att.attribute_name='Pigment'
    tree.links.new(att.outputs['Color'],bs.inputs['Color']);tree.links.new(bs.outputs[0],output.inputs['Surface'])
    return mat


def attr(data,name,dtype,domain,values,member='value'):
    a=data.attributes.get(name) or data.attributes.new(name,dtype,domain)
    a.data.foreach_set(member,np.ascontiguousarray(values).ravel())


def colored(p,rng,variation=True):
    x,y,z=p.T
    head=smooth(.515,.72,-y)*smooth(.085,.24,z)
    face=smooth(.682,.855,-y)*smooth(.048,.108,np.abs(x))
    forehead=smooth(.283,.46,z)*head
    low=1-smooth(-.21,.090,z)
    bib=np.exp(-((y+.443)/.182)**2-((z+.069)/.29)**2)*.58
    limb=(1-smooth(-.354,-.165,z))*.75
    light=np.clip(low*.63+bib+limb*.47+face*.49-forehead*.19,0,1)
    back=smooth(.015,.31,z)*(1-head*.78)*smooth(-.53,-.213,y)
    tip=smooth(.72,.915,y)*.86
    dark=np.clip(back*.92+forehead*.45+tip,0,1)
    xnoise=np.cos(x*47+y*31+z*28)*np.sin(x*63-y*41+z*32)
    blend_range=np.clip(.55 + .17*xnoise + .13*np.sin(9*y+13*z+8*x),.16,.83)
    warm=np.array([.182,.130,.081]);os=np.array([.142,.125,.103]);light_color=np.array([.43,.352,.249]);dark_color=np.array([.022,.021,.019])
    color=warm[None,:]*(1-blend_range[:,None])+os[None,:]*blend_range[:,None]
    color=color*(1-light[:,None])+light_color[None,:]*light[:,None]
    color=color*(1-dark[:,None])+dark_color[None,:]*dark[:,None]
    varying=np.clip(rng.lognormal(mean=-.04,sigma=.25,size=len(p)),.37,1.63) if variation else np.ones(len(p))
    return color*varying[:,None],dark,light


def density(p,normal):
    x,y,z=p.T
    nose=(y<-.896)&(z>.218)&(z<.325)
    eye=(((y+.821)/.053)**2+((z-.398)/.023)**2<1.)&(np.abs(x)>.045)
    lip=(((y+.858)/.082)**2+((z-.216)/.017)**2<1.)&(np.abs(x)>.041)
    toes=(z<-.585)&(normal[:,2]<-.04)
    ears=smooth(.44,.62,z)*smooth(.50,.67,-y)
    return np.where(nose|eye|lip|toes,0.,1-.42*ears)


def build_layer(body,raw,col,group,mat,name,count,is_guard,seed,whiskers=False):
    rng=np.random.default_rng(seed)
    mesh=body.data
    mesh.calc_loop_triangles()
    triangle=np.empty(3*len(mesh.loop_triangles),np.int32)
    mesh.loop_triangles.foreach_get('vertices',triangle)
    triangle=triangle.reshape(-1,3)
    verts=np.empty(3*len(mesh.vertices),np.float32);mesh.vertices.foreach_get('co',verts);verts=verts.reshape(-1,3)
    normals=np.empty_like(verts);mesh.vertices.foreach_get('normal',normals.ravel())
    positions=verts[triangle]
    cross=np.cross(positions[:,1]-positions[:,0],positions[:,2]-positions[:,0]);norm=np.linalg.norm(cross,axis=1)
    surf_normal=unit(cross)
    centers=raw[triangle].mean(axis=1)
    if whiskers:
        x,y,z=centers.T
        muzzle = (((y+.836)/.044)**2+((z-.263)/.026)**2<1.) & (np.abs(x)>.035) & (np.abs(surf_normal[:,0])>.52)
        chance=norm*muzzle
    else:
        chance=norm*density(centers,surf_normal)
    probabilities=chance/chance.sum()
    idx=rng.choice(len(triangle),count,p=probabilities)
    poly=triangle[idx]
    seed_coords=rng.random((count,2))
    root=np.sqrt(seed_coords[:,0]);bb=seed_coords[:,1]
    bary=np.column_stack((1-root,root*(1-bb),root*bb)).astype(np.float32)
    roots=np.einsum('ij,ijk->ik',bary,verts[poly]);anatomy=np.einsum('ij,ijk->ik',bary,raw[poly])
    triang_normal=surf_normal[idx]
    smoothed=unit(np.einsum('ij,ijk->ik',bary,normals[poly]))
    normal=unit(.76*smoothed+.24*triang_normal)
    ab=verts[poly[:,1]]-verts[poly[:,0]];tangent=unit(ab)
    binormal=np.cross(triang_normal,tangent)
    x,y,z=anatomy.T
    ruff=np.exp(-((y+.455)/.21)**2-((z-.09)/.47)**2)*smooth(.355,.62,y+.96)
    tail=smooth(.415,.66,y)*(1-smooth(.118,.23,np.abs(x)))
    cheek=smooth(.49,.65,-y)*(1-smooth(.72,.848,-y))*np.exp(-((z-.28)/.16)**2)
    hq=smooth(.167,.425,y)*np.exp(-((z+.012)/.37)**2)*(1-tail)
    head=smooth(.49,.723,-y)*smooth(.08,.27,z)
    distal=(1-smooth(-.45,-.22,z))*(1-tail)
    ear=smooth(.443,.554,z)*smooth(.524,.654,-y)
    sgn=np.sign(x)
    body_flow=np.column_stack((.08*sgn,np.full(count,1.),-.24-.37*smooth(.04,.17,np.abs(x))))
    neck_flow=np.column_stack((.39*sgn,np.full(count,.60),-.57+.43*smooth(.14,.37,z)))
    tail_flow=np.column_stack((.14*sgn,np.full(count,.67),np.full(count,-.77)))
    leg_flow=np.column_stack((.027*sgn,np.full(count,.10),np.full(count,-1.)))
    ear_flow=np.column_stack((.19*sgn,np.full(count,.14),np.full(count,1.)))
    flow=body_flow*(1-ruff[:,None])+neck_flow*ruff[:,None]
    flow=flow*(1-tail[:,None])+tail_flow*tail[:,None]
    flow=flow*(1-distal[:,None])+leg_flow*distal[:,None]
    flow=flow*(1-ear[:,None])+ear_flow*ear[:,None]
    projected=flow-normal*np.einsum('ij,ij->i',flow,normal)[:,None]
    tuft_phase=.59*np.sin(x*62+y*79+z*43)*np.cos(y*56-z*62)+.41*np.sin(x*131-y*71+z*105)
    tangent_flow=unit(projected+np.cross(normal,rng.standard_normal((count,3)))*.15+np.cross(normal,projected)*tuft_phase[:,None]*.17)
    if whiskers:
        length=rng.uniform(.016,.040,count)
        radius=rng.uniform(.000105,.000155,count)
        tangent_flow=unit(.64*tangent_flow + np.column_stack((.44*sgn,np.full(count,.18),np.full(count,-.48))))
    elif is_guard:
        length=(.020+.032*ruff+.040*tail+.014*hq+.013*cheek)*(1-.69*distal)*(1-.59*head)*(1-.48*ear)
        length=np.maximum(.0038,length*(.85+.22*tuft_phase)*rng.uniform(.72,1.40,count))
        radius=rng.uniform(.000115,.000235,count)
    else:
        length=(.012+.019*ruff+.020*tail+.008*hq+.007*cheek)*(1-.62*distal)*(1-.58*head)*(1-.46*ear)
        length=np.maximum(.0028,length*(.9+.17*tuft_phase)*rng.uniform(.75,1.26,count))
        radius=rng.uniform(.000105,.000198,count)
    t=np.array([0.,.20,.46,.74,1.],dtype=np.float32)
    bend=np.sin(t*math.pi*.55)**1.11
    rise=.57*t+.17*np.sin(np.pi*t/1.39)
    roll=np.cross(normal,tangent_flow)
    sine_shift=np.sin(np.pi*t)*t
    shape=tangent_flow[:,None,:]*(length[:,None,None]*bend[None,:,None]*.76)
    shape+=normal[:,None,:]*(length[:,None,None]*rise[None,:,None])
    shape+=roll[:,None,:]*(length[:,None,None]*(rng.standard_normal(count)*(.16 if is_guard else .24))[:,None,None]*sine_shift[None,:,None])
    shape+=triang_normal[:,None,:]*.00043
    offset=np.stack([np.einsum('ijk,ik->ij',shape,axis) for axis in (tangent,binormal,triang_normal)],axis=-1)
    flex_amp=(.00028+.0045*ruff+.007*tail+.0014*hq)*(1-.78*distal)*(1-.62*head)*(.55 if not is_guard else 1.)
    flex_amt=flex_amp[:,None]*(t[None,:]**2)
    flex_phase=np.broadcast_to((2.7*y+.43*sgn+.19*tuft_phase)[:,None],flex_amt.shape)
    flex=np.stack((flex_amt,flex_phase,flex_amt*.64),axis=-1)
    colors,dark,light=colored(anatomy,rng)
    bands=np.array([.72,.94,1.02,.92,.44]) if is_guard else np.array([.74,.90,1.02,1.10,1.13])
    color_steps=np.clip(colors[:,None,:]*bands[None,:,None],.007,.82)
    if whiskers:
        color_steps[:,:,:]=np.array([.022,.017,.013])
    if is_guard:
        guard_tip=np.clip(.46+.22*dark-.34*light+(.14*rng.standard_normal(count)),.12,.95)
        color_steps[:,-1,:]*=guard_tip[:,None]*1.5
    rgba=np.ones((count,5,4),np.float32);rgba[:,:,:3]=color_steps
    taper=np.array([1.,.92,.74,.50,.12],dtype=np.float32)
    data=bpy.data.hair_curves.new(name)
    data.add_curves([5]*count)
    data.materials.append(mat)
    attr(data,'position','FLOAT_VECTOR','POINT',(roots[:,None,:]+shape).astype(np.float32),'vector')
    attr(data,'radius','FLOAT','POINT',(radius[:,None]*taper[None,:]).astype(np.float32))
    for i in range(3):attr(data,'Sommet '+str(i),'INT','CURVE',poly[:,i].astype(np.int32))
    attr(data,'Ancrage','FLOAT_VECTOR','CURVE',bary,'vector')
    attr(data,'Forme locale','FLOAT_VECTOR','POINT',offset.astype(np.float32),'vector')
    attr(data,'Souplesse','FLOAT_VECTOR','POINT',flex.astype(np.float32),'vector')
    attr(data,'Pigment','FLOAT_COLOR','POINT',rgba,'color')
    obj=bpy.data.objects.new(name,data);col.objects.link(obj)
    mod=obj.modifiers.new('Racines sur la peau · mouvement secondaire','NODES');mod.node_group=group.tree
    obj['Brins']=count
    print(name,count,len(data.points),flush=True)
    return obj,mod


def tint_skin(body,raw):
    c,shade,light=colored(raw,np.random.default_rng(16),False)
    tone=np.clip(c.mean(axis=1),.01,.5)
    # Pigment under the hair follows the same back-to-flank transition.
    value=np.minimum(.85,.30+1.65*tone)
    ruby=raw[:,2]
    char=smooth(.027,.29,ruby)*smooth(-.46,-.20,raw[:,1])
    value*=1.-.43*char
    rgb=np.column_stack((value,value*.915,value*.764))
    bare=1-density(raw,np.tile(np.array([[0,0,-1.]]),(len(raw),1)))
    rgb=rgb*(1-bare[:,None])+np.column_stack((.94*np.ones(len(raw)),.89*np.ones(len(raw)),.84*np.ones(len(raw))))*bare[:,None]
    rgba=np.ones((len(raw),4),np.float32);rgba[:,:3]=rgb
    attr(body.data,'Teinte de peau','FLOAT_COLOR','POINT',rgba,'color')
    material=body.data.materials[0];tree=material.node_tree
    bs=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
    base=bs.inputs['Base Color'].links[0].from_socket
    tone=tree.nodes.new('ShaderNodeAttribute');tone.attribute_name='Teinte de peau';tone.location=(-400,430);tone.label='Robes du dos, des flancs et de la face'
    mix=tree.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1.;mix.location=(-120,430)
    tree.links.new(base,mix.inputs[1]);tree.links.new(tone.outputs['Color'],mix.inputs[2]);tree.links.new(mix.outputs[0],bs.inputs['Base Color'])
    nose=(1-smooth(-.932,-.901,raw[:,1]))*smooth(.208,.247,raw[:,2])*(1-smooth(.292,.346,raw[:,2]))
    attr(body.data,'Humidité truffe','FLOAT','POINT',nose.astype(np.float32))
    mask=tree.nodes.new('ShaderNodeAttribute');mask.attribute_name='Humidité truffe';mask.location=(-530,-360)
    gloss=tree.nodes.new('ShaderNodeMapRange');gloss.inputs['To Min'].default_value=.79;gloss.inputs['To Max'].default_value=.28;gloss.location=(-320,-360)
    tree.links.new(mask.outputs['Fac'],gloss.inputs['Value']);tree.links.new(gloss.outputs[0],bs.inputs['Roughness'])


def groom(body,raw,col,scale,rig):
    tint_skin(body,raw)
    group=GroomNodes(body)
    mat=material()
    driver=group.impulse.driver_add('default_value').driver
    driver.type='AVERAGE'
    var=driver.variables.new();var.name='thorax';var.type='SINGLE_PROP'
    var.targets[0].id=rig;var.targets[0].data_path='pose.bones["Thorax"].location[0]'
    for name,count,guard,seed,whiskers in [('Sous-poil · bourre dense',int(190000*scale),False,1939,False),
                                          ('Poils de garde · robes et pointes',int(100000*scale),True,767,False),
                                          ('Vibrisses',50,True,72,True)]:
        build_layer(body,raw,col,group,mat,name,count,guard,seed,whiskers)
