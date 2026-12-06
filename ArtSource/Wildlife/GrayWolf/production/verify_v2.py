import bpy, json, math, time, numpy as np
from mathutils import Vector
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reproduction import contact_data, work_directory
from bpy_extras.object_utils import world_to_camera_view

tmp=work_directory()
scene=bpy.context.scene
rig=bpy.data.objects['RIG · marche et déplacement']
body=bpy.data.objects['Loup · corps, yeux, pieds et truffe']
grooms=[o for o in scene.objects if o.type=='CURVES']
assert len(body.data.polygons)>=19000
assert sum(len(o.data.curves) for o in grooms)==290050
assert (scene.frame_end,scene.render.fps,scene.sync_mode)==(301,60,'FRAME_DROP')
assert all(im.packed_file for im in bpy.data.images if im.source=='FILE')
assert len([o for o in scene.objects if o.name.startswith('Œil ')])==2
gravel=bpy.data.objects['Graviers · bords de piste'].data
assert len(gravel.polygons)>900
assert all(len(set(p.vertices))==3 for p in gravel.polygons)
feet=['Pied.Av.G','Pied.Av.D','Pied.Ar.G','Pied.Ar.D']
weights={name:[v.index for v in body.data.vertices if any(g.group==body.vertex_groups[name].index and g.weight>.999 for g in v.groups)] for name in feet}
fixed=json.loads(contact_data('appuis_v2.json').read_text(encoding='utf-8'))
root_error=0.;anchor_error=0.;ground_error=0.;flex=0.
last_tips=None;rotations={};rot_max=0.;drift=0.;last_contact={}
edge_max=0.;bad_edges=0;z_min=0.;framing=[];times=[]
mesh=body.data
rest=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',rest);rest=rest.reshape(-1,3)
edges=np.empty(len(mesh.edges)*2,np.int32);mesh.edges.foreach_get('vertices',edges);edges=edges.reshape(-1,2)
ea,eb=edges.T;rest_length=np.linalg.norm(rest[eb]-rest[ea],axis=1)
stride_start=None;stride_end=None
guide_count=0

for sample in range(1201):
    frame=1+sample//4; frac=(sample%4)*.25
    begin=time.monotonic()
    scene.frame_set(frame,subframe=frac)
    dep=bpy.context.evaluated_depsgraph_get()
    obj=body.evaluated_get(dep)
    hair=[o.evaluated_get(dep).data for o in grooms]
    times.append(time.monotonic()-begin)
    pts=np.empty_like(rest);obj.data.vertices.foreach_get('co',pts.ravel())
    lengths=np.linalg.norm(pts[eb]-pts[ea],axis=1)
    edge_max=max(edge_max,float(lengths.max()))
    bad_edges=max(bad_edges,int(np.count_nonzero((lengths>.045)&(lengths>2*rest_length))))
    z_min=min(z_min,float(pts[:,2].min()))
    if not frac:
        contact={}
        for name,p in fixed[str(frame)].items():
            hit=rig.pose.bones[name].head.copy()
            root_error=max(root_error,(hit-Vector(p)).length)
            if name in last_contact:drift=max(drift,(hit-last_contact[name]).length)
            contact[name]=hit
            ground_error=max(ground_error,abs(float(pts[weights[name],2].min())+.005))
        last_contact=contact
        for pb in rig.pose.bones:
            q=pb.rotation_quaternion.normalized()
            if pb.name in rotations:
                signed_dot=q.dot(rotations[pb.name]);assert signed_dot>0
                rot_max=max(rot_max,math.degrees(2*math.acos(min(1.,signed_dot))))
            rotations[pb.name]=q
        if frame==1:stride_start=rig.pose.bones['Trajectoire'].head.y
        if frame==301:stride_end=rig.pose.bones['Trajectoire'].head.y
        if frame in (1,19,26,72,137,207,301):
            v=[world_to_camera_view(scene,scene.camera,obj.matrix_world@Vector(p)) for p in pts]
            framing.extend((min(p[i] for p in v),max(p[i] for p in v)) for i in [0,1])
        if frame in (1,26,40,59,137,300):
            loc=[];guide_count=sum(len(c.curves) for c in hair)
            for c in hair:
                attrs=c.attributes
                for i in range(0,len(c.curves),max(1,len(c.curves)//60)):
                    a,b,d=[Vector(pts[attrs['Sommet '+str(k)].data[i].value]) for k in range(3)]
                    w=attrs['Ancrage'].data[i].vector
                    root=a*w[0]+b*w[1]+d*w[2]
                    offset=c.curve_offset_data[i].value
                    root_pos=c.position_data[offset].vector
                    anchor_error=max(anchor_error,(root_pos-root).length)
                    tip=c.position_data[offset+4].vector-root_pos
                    tangent=(b-a).normalized();normal=(b-a).cross(d-a).normalized()
                    loc.append(tuple(tip.dot(axis) for axis in (tangent,normal.cross(tangent),normal)))
            if last_tips:flex=max(flex,max(math.dist(a,b) for a,b in zip(last_tips,loc)))
            last_tips=loc

stats={'distance':stride_start-stride_end,'dérive en appui':drift,'écart appui sol':ground_error,
       'écart racines':anchor_error,'variation relative des pointes':flex,'rotation image':rot_max,
       'arête max':edge_max,'arêtes tirées':bad_edges,'point le plus bas':z_min,
       'brins en vue 3D':guide_count,'évaluation p95 ms':1000*np.percentile(times,95)}
print(stats,flush=True)
assert abs(stride_start-stride_end-2.44)<.001 and root_error<.002 and drift<.004
assert ground_error<.004 and z_min>-.017
assert 0<anchor_error<.001 and flex>.0005
assert rot_max<10. and edge_max<.074 and bad_edges==0
assert guide_count<11500 and all(a>.035 and b<.98 for a,b in framing)
(tmp/'verifications-v2.json').write_text(json.dumps(stats))
