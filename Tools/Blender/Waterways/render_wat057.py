"""Reopen the delivered source to render plates and real-time-speed sequences."""
from pathlib import Path
import csv
import json
from math import sqrt
import sys
import bpy
from mathutils import Vector

HERE=Path(__file__).parent
sys.path.insert(0,str(HERE))
from wat057_hydraulics import DESIGN, G, H, H0, IMPACT, OUT_HEAD, REPORT as EVIDENCE, SOURCE, TAU
from produce_wat057 import interpolate_span, sheet_spans

STUDIO="01 - Plateau blanc"
SITE="02 - Ravin naturel"
SHOTS={
    "Plateau":(STUDIO,"Studio_3Q",100),
    "Profil":(STUDIO,"Studio_Profil",101),
    "Dessus":(STUDIO,"Studio_Dessus",100),
    "Ravin":(SITE,"Ravin_3Q",105),
    "Impact":(SITE,"Ravin_Impact",115),
    "Lointain":(SITE,"Ravin_Lointain",115),
    "Levre":(SITE,"Ravin_Levre",40),
}


def shot(name, width, samples):
    scene_name,cam,frame=SHOTS[name]
    scene=bpy.data.scenes[scene_name]
    bpy.context.window.scene=scene
    scene.camera=bpy.data.objects[cam]
    scene.render.resolution_x=width
    scene.render.resolution_y=width*9//16
    scene.eevee.taa_render_samples=samples
    scene.eevee.volumetric_samples=24 if width<=960 else 48
    scene.frame_set(frame)
    return scene


def audit():
    studio=bpy.context.window.scene
    assert studio.name==STUDIO and studio.camera.name=="Studio_3Q"
    assert studio.unit_settings.system=="METRIC" and studio.unit_settings.scale_length==1
    assert abs(bpy.data.objects["PORT_Lip"].location.z-30)<1e-6
    assert bpy.data.objects["WaterSheet_L0"].data.shape_keys is not None
    assert sum(not bpy.data.objects[f"WaterSheet_L{i}"].hide_render for i in range(3))==1
    source={
        "version":bpy.app.version_string,
        "scenes":sorted(bpy.data.scenes.keys()),
        "openingScene":studio.name,
        "openingCamera":studio.camera.name,
        "units":studio.unit_settings.system,
        "lengthScale":studio.unit_settings.scale_length,
        "fps":studio.render.fps,
        "visibleOwners":1,
        "shapeKeys":list(bpy.data.objects["WaterSheet_L0"].data.shape_keys.key_blocks.keys()),
        "ports":{o.name:list(o.location) for o in bpy.data.objects if o.name.startswith("PORT_")},
        "meshes":{o.name:{"vertices":len(o.data.vertices),"polygons":len(o.data.polygons),
                         "dimensionsM":list(o.dimensions),"missingSections":o["Cellules_retires"]}
                  for o in [bpy.data.objects[f"WaterSheet_L{i}"] for i in range(3)]},
        "externalFiles":[image.filepath for image in bpy.data.images
                         if image.source=="FILE" and image.packed_file is None],
    }
    (EVIDENCE/"Source_Blender.json").write_text(json.dumps(source,indent=2)+"\n",encoding="utf-8")
    geometry()


def geometry():
    spans_by_lod=[]
    studio_by_lod=[]
    for i,params in enumerate(DESIGN["lods"]):
        ob=bpy.data.objects[f"WaterSheet_L{i}"]
        rows,cols=params["heightSegments"],params["widthSegments"]
        spans_by_lod.append(sheet_spans(ob,rows,cols))
        ob.data.calc_loop_triangles()
        studio_by_lod.append({"name":ob.name,"triangles":len(ob.data.loop_triangles)})

    maximum=[0.,0.]
    with (EVIDENCE/"Silhouettes_lame.csv").open("w",encoding="utf-8",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(["drop_m","lod0_left_m","lod0_right_m","lod1_left_m","lod1_right_m",
                         "lod2_left_m","lod2_right_m"])
        for i in range(121):
            drop=H*i/120
            sections=[interpolate_span(limits,sqrt(2*drop/G)/TAU) for limits in spans_by_lod]
            for j in range(2):
                maximum[j]=max(maximum[j],*(abs(a-b) for a,b in zip(sections[0],sections[j+1])))
            writer.writerow([f"{drop:.4f}",*(f"{x:.5f}" for section in sections for x in section)])

    def span_at(obj,y):
        points=[v.co for v in obj.data.vertices if abs(v.co.y-y)<.00015]
        return max(p.x for p in points)-min(p.x for p in points)

    water=bpy.data.objects
    axis=water["AXIS_1m"].location.y
    assert abs(axis-1)<1e-6
    in_width=span_at(water["ApproachWater"],-12)
    near_lip=span_at(water["ApproachWater"],0)
    out_width=span_at(water["Tailrace"],23)
    mouth_width=span_at(water["BasinWater"],19.93)
    crest_width=spans_by_lod[0][0][1]-spans_by_lod[0][0][0]
    assert abs(in_width-3.8)<.03 and abs(crest_width-near_lip)<.03
    assert abs(mouth_width-out_width)<.03
    assert abs(water["PORT_Impact"].location.y-IMPACT)<.02
    opening_gap=min(v.co.y for v in water["ApproachWater"].data.vertices
                    if v.co.z>H-.002 and abs(v.co.y)<.002)
    air=[]
    studio=bpy.data.scenes[STUDIO]
    studio.frame_set(100)
    depsgraph=bpy.context.evaluated_depsgraph_get()
    for z in (29.2,28,24,16,8,2):
        for x in (-1.20,0.,1.20):
            rear=water["WaterSheet_L0"].ray_cast(Vector((x,-8,z)),Vector((0,1,0)),depsgraph=depsgraph)
            wall=water["CrestWall"].ray_cast(Vector((x,85,z)),Vector((0,-1,0)),depsgraph=depsgraph)
            if rear[0] and wall[0]:
                air.append((x,z,rear[1].y-wall[1].y))
    with (EVIDENCE/"Ventilation.csv").open("w",encoding="utf-8",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(["x_m","height_m","rear_sheet_to_cliff_m"])
        writer.writerows((f"{x:.3f}",f"{z:.3f}",f"{gap:.5f}") for x,z,gap in air)
    result={
        "triangleCounts":studio_by_lod,"maxSideDeviationM_L1_L2":maximum,
        "sampleCount":121,"heightM":H,"lipHeadM":H0,"outletHeadM":OUT_HEAD,
        "inletWidthM":in_width,"crestWidthM":crest_width,"approachEndWidthM":near_lip,
        "basinExitWidthM":mouth_width,"tailraceWidthM":out_width,
        "approachEndGapM":abs(opening_gap),"downstreamMarkerM":axis,
        "ventSamples":len(air),"minVentClearanceM":min(gap for _,_,gap in air),
    }
    (EVIDENCE/"Geometrie_Blender.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")


def main(argv):
    mode=argv[0]
    names=argv[1:] or ("Plateau","Ravin")
    if mode=="audit":
        return
    if mode in ("delivery","videos","controls"):
        if mode=="delivery":
            main(["still",*SHOTS])
        names=("Profil","Impact") if mode=="controls" else ("Plateau","Ravin")
        for name in names:
            width="896" if mode=="controls" else "1280"
            main(["video",name,"1","240",str(Path("D:/EVORIA_Work/WAT-057-20261201")/name),width])
        return
    if mode in ("draft","still"):
        for name in names:
            scene=shot(name,864 if mode=="draft" else 1920,12 if mode=="draft" else 64)
            path=Path("D:/EVORIA_Work/WAT-057-20261201") if mode=="draft" else (
                SOURCE/"Previews" if name in ("Ravin","Plateau") else EVIDENCE)
            scene.render.filepath=str(path/(name+".png"))
            bpy.ops.render.render(write_still=True)
        return
    name,first,last,dest,*opts=names
    width=int(opts[0]) if opts else 1280
    step=int(opts[1]) if len(opts)>1 else 1
    output=Path(dest)
    output.mkdir(parents=True,exist_ok=True)
    scene=shot(name,width,12 if width>960 else 8)
    scene.frame_start=int(first)
    scene.frame_end=int(last)
    scene.frame_step=step
    scene.render.filepath=str(output/"WAT057_")
    bpy.ops.render.render(animation=True)


if __name__=="__main__":
    audit()
    main(sys.argv[sys.argv.index("--")+1:])
