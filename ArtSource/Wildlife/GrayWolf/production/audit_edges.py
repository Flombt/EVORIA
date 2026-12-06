import bpy, numpy as np, time, sys

scene=bpy.context.scene
body=next(o for o in scene.objects if o.type=='MESH' and o.name.startswith('Loup · corps'))
rig=next(o for o in scene.objects if o.type=='ARMATURE')
mesh=body.data
rest=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',rest);rest=rest.reshape(-1,3)
edges=np.empty(len(mesh.edges)*2,np.int32);mesh.edges.foreach_get('vertices',edges);edges=edges.reshape(-1,2)
start,end=edges.T
rest_lengths=np.linalg.norm(rest[end]-rest[start],axis=-1)
names={g.index:g.name for g in body.vertex_groups}
report=[];turns=[];rotation_changes=[];previous={};t0=time.monotonic()
for frame in np.arange(1,scene.frame_end+.26,.25):
 if frame>scene.frame_end: break
 scene.frame_set(int(frame),subframe=float(frame%1))
 if frame%1==0:
  for pb in rig.pose.bones:
   q=pb.rotation_quaternion.copy()
   if pb.name in previous:
    dot=q.normalized().dot(previous[pb.name].normalized())
    rotation_changes.append((frame,pb.name,2*np.degrees(np.arccos(np.clip(abs(dot),0,1)))))
    if dot<.95:turns.append((frame,pb.name,dot))
   previous[pb.name]=q
 obj=body.evaluated_get(bpy.context.evaluated_depsgraph_get());vs=np.empty_like(rest);obj.data.vertices.foreach_get('co',vs.ravel())
 lengths=np.linalg.norm(vs[end]-vs[start],axis=-1)
 stretch=lengths/np.maximum(rest_lengths,1e-5)
 i=int(np.argmax(lengths))
 bad=(lengths>.045)&(stretch>2.0)
 report.append((float(frame),float(lengths[i]),float(rest_lengths[i]),int(start[i]),int(end[i]),int(bad.sum()),float(vs[:,2].min())))
print('configuration',scene.render.fps,scene.sync_mode,'evaluations sec',time.monotonic()-t0,flush=True)
print('quaternion jumps',len(turns),sorted(turns,key=lambda x:x[2])[:22],flush=True)
print('rotation maximale par image (°)',max(rotation_changes,key=lambda x:x[2]),flush=True)
print('arêtes longues',sorted(report,key=lambda x:-x[1])[:14],flush=True)
print('déformation',sorted(report,key=lambda x:-x[5])[:14],flush=True)
for a,b in {(p[3],p[4]) for p in sorted(report,key=lambda x:-x[1])[:18]}:
 for i in [a,b]: print(i,rest[i],[(names[g.group],round(g.weight,3)) for g in mesh.vertices[i].groups],flush=True)
