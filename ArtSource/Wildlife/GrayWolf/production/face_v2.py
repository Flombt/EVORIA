import math
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

BLINKS=((1,0.),(94,0.),(98,1.),(104,0.),(212,0.),(216,1.),(223,0.),(301,0.))


def iris_material():
    material=bpy.data.materials.new('Œil · iris ambre, pupille ronde et reflet cornéen')
    material.diffuse_color=(.21,.086,.026,1.)
    material.use_nodes=True
    tree=material.node_tree
    shader=tree.nodes.get('Principled BSDF')
    shader.inputs['Roughness'].default_value=.31
    shader.inputs['Coat Weight'].default_value=.36
    shader.inputs['Coat Roughness'].default_value=.105
    shader.inputs['IOR'].default_value=1.383
    colors=tree.nodes.new('ShaderNodeAttribute');colors.attribute_name='Couleur de l’iris';colors.location=(-250,200)
    tree.links.new(colors.outputs['Color'],shader.inputs['Base Color'])
    return material


def color(u,v):
    distance=math.hypot(u,v)
    azimuth=math.atan2(v,u)
    pupil=math.hypot((u-.04)*1.13,v*.93)
    pup=min(1.,max(0.,(pupil-.29)/.075))
    limb=min(1.,max(0.,(.99-distance)/.13))
    fleck=.67+.18*math.sin(27*azimuth+6*distance)+.084*math.sin(71*azimuth-9*distance)+.07*math.sin(54*distance+azimuth)
    blend=pup*limb*fleck
    return (.007+.25*blend,.003+.095*blend,.0016+.023*blend,1.)


def build(body,rig,col,position):
    shell=BVHTree.FromPolygons([v.co.copy() for v in body.data.vertices],[tuple(p.vertices) for p in body.data.polygons],all_triangles=True)
    material=iris_material()
    for label,sign,raw in [('gauche',1,(.067,-.824,.397)),('droit',-1,(-.072,-.826,.398))]:
        front=Vector((.47*sign,-.88,.075)).normalized()
        source=position(raw)
        center,_,_,_=shell.ray_cast(source+front*.067,-front,.13)
        if center is None:
            raise RuntimeError('La surface de l’œil est inaccessible')
        across=front.cross(Vector((0,0,1.))).normalized()*sign
        up=across.cross(front).normalized()*sign
        vertices=[];shades=[];height=[];count=48;rings=15
        for i in range(rings+1):
            r=.012 if i==0 else i/rings
            for j in range(count):
                theta=math.tau*j/count
                u=r*math.cos(theta);v=r*math.sin(theta)
                v=v*(.90+.10*(1-abs(u)))+.04*u
                point=center+across*(.0111*u)+up*(.0053*v)
                on_skin,normal,_,_=shell.ray_cast(point+front*.037,-front,.075)
                if on_skin is None:on_skin,normal=point,front
                point=on_skin+front*(.00048+.00114*(1-r*r))
                vertices.append(point);shades.append(color(u,v));height.append(up*(.0040*v))
        quads=[tuple(reversed(f)) if sign<0 else f for ri in range(rings) for j in range(count)
               for f in [(ri*count+j,ri*count+(j+1)%count,(ri+1)*count+(j+1)%count,(ri+1)*count+j)]]
        quads.append(tuple(reversed(range(count))) if sign<0 else tuple(range(count)))
        mesh=bpy.data.meshes.new('Cornée et iris '+label);mesh.from_pydata(vertices,[],quads);mesh.update()
        obj=bpy.data.objects.new('Œil '+label+' · surface cornéenne',mesh);col.objects.link(obj)
        mesh.materials.append(material)
        for face in mesh.polygons:face.use_smooth=True
        for target,shade in zip(mesh.attributes.new('Couleur de l’iris','FLOAT_COLOR','POINT').data,shades):target.color=shade
        vg=obj.vertex_groups.new(name='Tete');vg.add(list(range(len(mesh.vertices))),1.,'REPLACE')
        deform=obj.modifiers.new('Mouvement de la tête','ARMATURE');deform.object=rig
        obj.shape_key_add(name='Base',from_mix=False)
        blink=obj.shape_key_add(name='Abaissement sous la paupière',from_mix=False)
        for point,h in zip(blink.data,height):point.co-=front*.007+h
        for frame,value in BLINKS:blink.value=value;blink.keyframe_insert(data_path='value',frame=frame)
        print('Iris',label,tuple(round(p,4) for p in center),flush=True)
