"""Reopen, audit, and render the WAT-047 native Blender source."""
import argparse
import csv
import json
import math
from pathlib import Path
import sys
import bpy
import bpy_extras.object_utils
from mathutils import Vector

SOURCE=Path(__file__).resolve().parent
P=json.loads((SOURCE/'WAT-047.hydraulics.json').read_text(encoding="utf-8"))
FPS=P['previewFps']
S='01 · WAT-047 — Studio'
N='02 · WAT-047 — Contexte naturel'
L='03 · WAT-047 — Étiage'

SHOTS={
    'studio':(S,'Studio · trois quarts aval',32,2400,1600),
    'cote':(S,'Studio · côté fixe',27,2048,1152),
    'profil':(S,'Studio · coupe rapprochée',28,2048,1365),
    'dessus':(S,'Studio · dessus',34,1700,1700),
    'rasant':(S,'Studio · rasant',32,1920,1080),
    'gris':(S,'Studio · trois quarts aval',32,1500,1000),
    'contexte':(N,'Contexte · trois quarts',36,2400,1600),
    'etiage':(L,'Studio · trois quarts aval',32,1920,1280),
    'jour-a':(N,'Contexte · trois quarts',32,1536,1024),
    'jour-b':(N,'Contexte · trois quarts',32,1536,1024),
    'jour-c':(N,'Contexte · angle optique B',32,1536,1024),
    'nuit':(N,'Contexte · trois quarts',32,1536,1024),
    'jour-sans-soleil':(N,'Contexte · trois quarts',32,1536,1024),
    'vue-b-sans-soleil':(N,'Contexte · angle optique B',32,1536,1024),
}


def find(scene,prefix):
    return next(x for x in scene.objects if x.name.startswith(prefix))


def branch(scene,prefix):
    return next(x for x in scene.collection.children if x.name.startswith(prefix))


def select(scene_name, camera_prefix):
    scene=bpy.data.scenes[scene_name]
    bpy.context.window.scene=scene
    scene.camera=find(scene,camera_prefix)
    return scene


def camera_px(scene, xyz):
    v=bpy_extras.object_utils.world_to_camera_view(scene,scene.camera,Vector(xyz))
    return [v.x,v.y]


def cycles(scene,samples,force_cpu=False):
    scene.render.engine='CYCLES'
    scene.cycles.samples=samples
    scene.cycles.adaptive_threshold=.055 if samples>=32 else .095
    scene.cycles.use_denoising=True
    if not force_cpu:
        prefs=bpy.context.preferences.addons['cycles'].preferences
        for api in ('OPTIX','CUDA'):
            try:
                prefs.compute_device_type=api
                prefs.refresh_devices()
                devices=[d for d in prefs.devices if d.type==api and 'NVIDIA' in d.name.upper()]
                if devices:
                    for d in prefs.devices:
                        d.use = d in devices
                    scene.cycles.device='GPU'
                    print('CYCLES DEVICE',api,[(d.name,d.use) for d in prefs.devices],flush=True)
                    return
            except (TypeError,RuntimeError) as error:
                print(api,error,flush=True)
    scene.cycles.device='CPU'


def engine(scene, args):
    if args.eevee:
        scene.render.engine='BLENDER_EEVEE'
        scene.eevee.taa_render_samples=args.samples
        scene.eevee.use_raytracing=True
    else:
        cycles(scene,args.samples,args.cpu)
    scene.render.use_persistent_data=True


def render_image(scene, destination):
    destination.parent.mkdir(exist_ok=True,parents=True)
    scene.render.filepath=str(destination)
    bpy.ops.render.render(write_still=True,scene=scene.name)


def shoot(args):
    for name in args.shots:
        spec=SHOTS[name]
        scene=select(spec[0],spec[1])
        engine(scene,args)
        scene.render.resolution_x,scene.render.resolution_y=spec[3:]
        scene.render.resolution_percentage=args.percent
        scene.frame_set(spec[2])
        if name=='gris':
            find(scene,'Carte grise').hide_render=False
        if name=='profil':
            branch(scene,'SUPPORTS_LAB').hide_render=True
            branch(scene,'FX ·').hide_render=True
        if name in ('jour-a','jour-b','jour-c','nuit','jour-sans-soleil','vue-b-sans-soleil'):
            sun=find(scene,'Soleil')
            moon=find(scene,'Lune')
            sun.hide_render=name in ('nuit','jour-sans-soleil','vue-b-sans-soleil')
            moon.hide_render=name!='nuit'
            eye=find(scene,'Contexte · trois quarts').location
            hit=Vector((-.20,1.09,-.50) if name in ('jour-a','nuit','jour-sans-soleil') else (.04,1.32,-.50))
            ray=eye-hit
            toward=Vector((-ray.x,-ray.y,ray.z)).normalized()
            sun.rotation_euler=(-toward).to_track_quat('-Z','Y').to_euler()
            sun.data.angle=.14
            sun.data.energy=3.0
            offset=(scene.camera.location.z + .50)*toward
            predicted=scene.camera.location+Vector((offset.x/toward.z,offset.y/toward.z,-scene.camera.location.z-.50))
            scene.world.node_tree.nodes.get('Background').inputs[1].default_value=.024 if name=='nuit' else .17
            scene.view_settings.exposure=.35
        render_image(scene,args.output/f'{name}.png')
        if name in ('jour-a','jour-b','jour-c','nuit','jour-sans-soleil','vue-b-sans-soleil'):
            centre=camera_px(scene,(0,1.2,-.50))
            with (args.output/f'{name}-optique.json').open('w',encoding='utf-8') as f:
                json.dump({'camera':list(scene.camera.location),'sunDirection':list(sun.matrix_world.to_quaternion() @ Vector((0,0,-1))),
                           'sunEnabled':not sun.hide_render,'moonEnabled':not moon.hide_render,'exposureEV':scene.view_settings.exposure,
                           'outletStageM':-.50,'poolCentreUv':centre,
                           'specularPredictionUv':camera_px(scene,predicted),'specularPredictionLocalM':list(predicted)},f)
        if name=='profil':
            row={}
            for key,point in {'levre':(0,.40,0),'impact':(0,.894876,-.50),'ligneIN':(0,0,.115),'ligneOUT':(0,1.8,-.5),
                              'faceL':(.3,.4,0),'dosL':(.3,.4,-.06/.60/1.55),'cote':(0,.74,-.255)}.items():
                row[key]=camera_px(scene,point)
            (args.output/'profil-projection.json').write_text(json.dumps(row,indent=2),encoding='utf-8')
        if name=='gris':
            find(scene,'Carte grise').hide_render=True
            centers={'gris':(.76,.965,-.797),'blanc':(.78,.97,-.803),'blanc_comparaison':(.83,1.32,-.803)}
            coords={k: camera_px(scene,p) for k,p in centers.items()}
            (args.output/'gris_projection.json').write_text(json.dumps(coords,indent=2),encoding='utf-8')
        if name=='profil':
            branch(scene,'SUPPORTS_LAB').hide_render=False
            branch(scene,'FX ·').hide_render=False


def frame_sequence(args):
    targets={'blanc':(S,'Studio · côté fixe',True),'nature':(N,'Contexte · trois quarts',False),
             'ralenti':(S,'Studio · côté fixe',True)}
    spec=targets[args.sequence]
    scene=select(*spec[:2])
    if spec[2]:
        tr=branch(scene,'VALIDATION')
        tr.hide_render=False
        tr.hide_viewport=False
    scene.render.resolution_x,scene.render.resolution_y=args.width,args.height
    scene.render.resolution_percentage=100
    scene.render.image_settings.compression=42
    engine(scene,args)
    for i in range(args.count):
        time=args.start+i/(FPS*args.slow)
        f=1+time*FPS
        scene.frame_set(int(f),subframe=f-int(f))
        render_image(scene,args.output/f'{i+1:04d}.png')


def audit(args):
    out=args.output
    out.mkdir(exist_ok=True,parents=True)
    data={'file':bpy.data.filepath,'version':bpy.app.version_string,'openingScene':bpy.context.scene.name,
          'openingCamera':bpy.context.scene.camera.name, 'externalImages':[i.filepath for i in bpy.data.images if i.source=='FILE' and i.filepath],
          'modes':[]}
    for scene,profile in zip((bpy.data.scenes[S],bpy.data.scenes[L]),P['states']):
        bpy.context.window.scene=scene
        assert scene.unit_settings.scale_length==1
        sheet=find(scene,'Lame 3D')
        approach=find(scene,'Approche')
        basin=find(scene,'Bassin · réception')
        props={'regime':profile['id'],'units':scene.unit_settings.system,'fps':scene.render.fps,
               'meshObjects':[{'name':o.name,'vertices':len(o.data.vertices),'faces':len(o.data.polygons),
                               'shapeKeys':len(o.data.shape_keys.key_blocks),'uvSlots':len(o.data.uv_layers)}
                              for o in (approach,sheet,basin)],
               'ports':[],'impact':list(find(scene,'Impact de référence').location)}
        for config in P['ports']:
            obj=find(scene,config['id'])
            row={'id':config['id'],'localBlenderM':list(obj.location),'widthM':obj['largeur_m'],'bedM':obj['fond_m']}
            props['ports'].append(row)
        top=branch(scene,'VALIDATION')
        top.hide_viewport=False
        trace=[find(scene,f"Traceur d'essai {i}") for i in range(1,4)]
        drop=find(scene,'Embrun · 01')
        foam=find(scene,'Ecume · filament 01')
        n,m=52,64
        pts=(n+1)*(m+1)
        measurements=[]
        with (out/('blender-timeline-'+profile['id']+'.csv')).open('w',newline='',encoding='utf-8') as f:
            w=csv.writer(f)
            w.writerow(['time_s','trace_1_z','trace_1_h','trace_1_scale','trace_2_z','trace_2_h','trace_2_scale',
                        'trace_3_z','trace_3_h','trace_3_scale','lead_impact_droplet_scale','lead_foam_scale'])
            for i in range(0,P['durationS']*120+1):
                t=i/120
                fr=1+t*FPS
                scene.frame_set(int(fr),subframe=fr-int(fr))
                w.writerow([f'{t:.6f}',*[f'{v:.6f}' for obj in trace for v in (obj.location.y,obj.location.z,obj.scale.x)],f'{drop.scale.x:.7f}',f'{foam.scale.x:.7f}'])
        for fr in (1,13,28,44,117,270):
            scene.frame_set(fr)
            dg=bpy.context.evaluated_depsgraph_get()
            mesh=sheet.evaluated_get(dg).data
            for i in (0,13,26,39,52):
                vert=mesh.vertices[i*(m+1)+m//2]
                below=mesh.vertices[pts+vert.index]
                measurements.append({'frame':fr,'row':i,'topDepthM':vert.co.y,'topStageM':vert.co.z,
                                     'normalThicknessM':(vert.co-below.co).length})
            if fr==28:
                from collections import Counter
                counts=Counter(tuple(sorted((poly.vertices[j-1], poly.vertices[j]))) for poly in mesh.polygons for j in range(len(poly.vertices)))
                assert all(n==2 for n in counts.values()),'The closed water sheet has a loose/internal edge'
                outside=Counter()
                for poly in mesh.polygons:
                    for j in range(len(poly.vertices)):
                        a,b=poly.vertices[j-1],poly.vertices[j]
                        outside[(a,b)]+=1
                assert all(outside[(a,b)]==outside[(b,a)] for a,b in outside),'Inconsistent sheet winding'
                props['sheetBoundaryEdges']=sum(v!=2 for v in counts.values())
        # The source sections are measured from actual mesh vertices, independently of the markers.
        for i, port in enumerate(props['ports']):
            surface=approach if i==0 else basin
            d=port['localBlenderM'][1]
            section=[v.co for v in surface.data.vertices if abs(v.co.y-d)<.00001]
            port['meshWidthM']=max(v.x for v in section)-min(v.x for v in section)
            port['meshStageErrorM']=max(abs(v.z-port['localBlenderM'][2]) for v in section)
            solid=find(scene,'LAB_GEO143' if i==0 else 'LAB_POOL')
            bed=[v.co.z for v in solid.data.vertices if abs(v.co.y-d)<.00001 and abs(v.co.x)<.21]
            port['bedSectionVertices']=len(bed)
            port['bedErrorM']=max(abs(y-port['bedM']) for y in bed)
            assert abs(port['meshWidthM']-port['widthM'])<P['tolerances']['widthM']
            assert port['meshStageErrorM']<P['tolerances']['stageM']
            assert port['bedErrorM']<P['tolerances']['bedM']
        props['measurements']=measurements
        props['moduleWaterSet']=[o.name for o in branch(scene,'WATER_SURFACE').objects]
        props['sceneObjects']=len(scene.objects)
        data['modes'].append(props)
    assert data['openingScene']==S and data['openingCamera']=='Studio · trois quarts aval'
    assert not data['externalImages']
    with (out/'blender-audit.json').open('w',encoding='utf-8') as f:
        json.dump(data,f,indent=2,ensure_ascii=False)
    print('AUDIT_OK',flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--samples',type=int,default=36)
    parser.add_argument('--percent',type=int,default=100)
    parser.add_argument('--cpu',action='store_true')
    parser.add_argument('--eevee',action='store_true')
    parser.add_argument('--shots',nargs='*',choices=SHOTS)
    parser.add_argument('--audit',action='store_true')
    parser.add_argument('--sequence',choices=['blanc','nature','ralenti'])
    parser.add_argument('--start',type=float,default=0)
    parser.add_argument('--slow',type=float,default=1)
    parser.add_argument('--count',type=int,default=270)
    parser.add_argument('--width',type=int,default=960)
    parser.add_argument('--height',type=int,default=540)
    args=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    if args.audit:
        audit(args)
    if args.shots:
        shoot(args)
    if args.sequence:
        frame_sequence(args)


if __name__=='__main__':
    main()
