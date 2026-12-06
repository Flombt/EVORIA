import bpy
import json
import math
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reproduction import contact_data, work_directory
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

tmp=work_directory()
scene=bpy.context.scene
rig=bpy.data.objects['RIG · marche et déplacement']
body=bpy.data.objects['Loup · corps, yeux, pieds et truffe']
fur=[o for o in scene.objects if o.type=='CURVES']
feet=['Pied.Av.G','Pied.Av.D','Pied.Ar.G','Pied.Ar.D']
weights={name:[v.index for v in body.data.vertices if any(g.group==body.vertex_groups[name].index and g.weight>.999 for g in v.groups)] for name in feet}
target=json.loads(contact_data('appuis.json').read_text(encoding='utf-8'))
assert sum(len(o.data.curves) for o in fur)==290050
assert len(body.data.polygons)>18000
assert len(rig.data.bones)>=30
assert scene.frame_end==109 and scene.render.fps==24
assert abs(bpy.data.objects['Garrot anatomique'].location.z-.81)<.003
assert 'LIRE_MOI' in bpy.data.texts
assert all(i.packed_file for i in bpy.data.images if i.source=='FILE')

check_frames=(1,9,15,22,28,44,55,82,109)
contact_locations={}
max_floor_delta=0.
contact_drift=0.
deviation=0.
root_error=0.
strand_motion=[]
cam_box=[]
lengths=[]
for frame in range(1,110):
    scene.frame_set(frame)
    dep=bpy.context.evaluated_depsgraph_get()
    obj=body.evaluated_get(dep)
    new_locations={}
    for name,p in target[str(frame)].items():
        evaluated=rig.pose.bones[name].head.copy()
        deviation=max(deviation,(evaluated-Vector(p)).length)
        if name in contact_locations:
            contact_drift=max(contact_drift,(evaluated-contact_locations[name]).length)
        new_locations[name]=evaluated
        minz=min(obj.data.vertices[i].co.z for i in weights[name])
        max_floor_delta=max(max_floor_delta,abs(minz+.005))
    contact_locations=new_locations
    if frame in check_frames:
        lengths.append(rig.pose.bones['Trajectoire'].head.y)
        positions=[world_to_camera_view(scene, scene.camera, obj.matrix_world@v.co) for v in obj.data.vertices]
        frame_range=[c for i in [0,1] for c in (min(p[i] for p in positions),max(p[i] for p in positions))]
        cam_box.append((frame,min(frame_range),max(frame_range)))
    if frame in (1,9,15,22):
        tips=[]
        for hair in fur:
            curves=hair.evaluated_get(dep).data
            at=curves.attributes
            for i in range(0,len(curves.curves),max(1,len(curves.curves)//100)):
                idx=[at['Sommet '+str(k)].data[i].value for k in range(3)]
                a,b,c=[obj.data.vertices[j].co.copy() for j in idx]
                bary=at['Ancrage'].data[i].vector
                root=a*bary[0]+b*bary[1]+c*bary[2]
                first=curves.curve_offset_data[i].value
                offset=curves.position_data[first].vector-root
                root_error=max(root_error,offset.length)
                end=curves.position_data[first+4].vector-root
                tangent=(b-a).normalized()
                normal=(b-a).cross(c-a).normalized()
                side=normal.cross(tangent)
                tips.append(tuple(end.dot(v) for v in (tangent,side,normal)))
        strand_motion.append(tips)

flex=max((math.dist(a,b) for a,b in zip(strand_motion[0],strand_motion[1])),default=0.)
print('Dérive entre images consécutives, pieds en appui (m)',contact_drift,flush=True)
print('Écart du point de contact de semelle au sol (m)',max_floor_delta,flush=True)
print('Écart max des racines à leur triangle (m)',root_error,flush=True)
print('Variation des pointes dans leur repère local (m)',flex,flush=True)
print('Translation de la racine (m)',lengths[-1]-lengths[0],flush=True)
print('Enveloppe dans la caméra',cam_box,flush=True)
print('Textures empaquetées',[(i.name,bool(i.packed_file)) for i in bpy.data.images if i.source=='FILE'],flush=True)
assert deviation < .008, deviation
assert contact_drift < .01, contact_drift
assert max_floor_delta<.004,max_floor_delta
assert 0<root_error<.001,root_error
assert flex>.0005,flex
assert all(lo>.03 and hi<.97 for _,lo,hi in cam_box),cam_box
assert abs(lengths[0]-lengths[-1]-2.8)<.001, lengths

scene.render.resolution_percentage=36
scene.cycles.samples=6
scene.render.image_settings.file_format='PNG'
for frame in range(1,28):
    scene.frame_set(frame)
    scene.render.filepath=str(tmp / ('cycle_rendu_%03d.png'%frame))
    bpy.ops.render.render(write_still=True)
scene.frame_set(9)
scene.render.resolution_percentage=100
scene.cycles.samples=34
scene.render.filepath=str(tmp/'essai_final.png')
bpy.ops.render.render(write_still=True)
