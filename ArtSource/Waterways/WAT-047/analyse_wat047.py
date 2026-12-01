"""Make metric figures and the Blender proof summary from observations of the reopened file."""
import argparse
import csv
import json
import math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, FuncFormatter
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC=Path(__file__).resolve().parent
P=json.loads((SRC/'WAT-047.hydraulics.json').read_text(encoding="utf-8"))
G=P['gravityMps2']
LIP=P['lipZM']
RELEASE=P['firstReleaseS']
FOAM=P['foamDelayS']
NAVY='#152b32'
NEUTRAL='#60717a'
PALETTE=['#127d81','#b66a3a']
plt.rcParams.update({
    'font.family':'DejaVu Sans','axes.labelcolor':NAVY,'axes.edgecolor':'#cbd7d7',
    'text.color':NAVY,'xtick.color':NEUTRAL,'ytick.color':NEUTRAL,'axes.spines.top':False,
    'axes.spines.right':False,'axes.grid':True,'grid.alpha':.56,'grid.color':'#dce4e4','axes.axisbelow':True
})


def csv_rows(file):
    with file.open(newline='',encoding='utf-8') as f:
        return [{k:float(v) for k,v in row.items()} for row in csv.DictReader(f)]


def values(p):
    drop=p['lipStageM']-p['outletStageM']
    time=math.sqrt(2*drop/G)
    depth=[p[k]-port['bedM'] for k,port in zip(('approachStageM','outletStageM'),P['ports'])]
    widths=[p['portWidthM']]*2
    q=p['dischargeM3S']
    speeds=[q/(z*w) for z,w in zip(depth,widths)]
    lip_speed=p['lipSpeedMps']
    zimpact=LIP+lip_speed*time
    plume=(q/(lip_speed*p['lipWidthM']),q/(math.hypot(lip_speed,G*time)*p['lipWidthM']))
    width=np.array([v['widthM']*p['basinWidthFactor'] for v in P['basinSections']])
    width[-1]=p['portWidthM']
    z=np.array([v['zM'] for v in P['basinSections']])
    area=float(np.trapezoid(width,z))
    xx=np.r_[zimpact,z[z>zimpact]]
    wet=float(np.trapezoid(np.interp(xx,z,width),xx))
    basin_time=wet*depth[-1]/q
    arrival=RELEASE+time
    return {'state':p['id'],'dropM':drop,'travelS':time,'impactZ':zimpact,'theoryEventsS':[RELEASE-2*LIP/(speeds[0]+lip_speed),RELEASE,arrival,arrival+FOAM,arrival+basin_time],
            'approachSpeedMps':speeds[0],'outletSpeedMps':speeds[1],'nominalThicknessM':list(plume),'basinAreaM2':area,
            'prismaticVolumeM3AtDatum':area*depth[-1],'basinTransitS':basin_time,'qM3S':q,'portDepthM':depth,'activeLipM':p['lipWidthM']}


def check_mesh(audit, flow, expected, rows):
    pos_error=[]
    h_error=[]
    for f in audit['measurements']:
        speed=flow['lipSpeedMps']
        t=expected['travelS']*f['row']/52
        dz=f['topDepthM']-(LIP+speed*t)
        dy=f['topStageM']-(flow['lipStageM']-.5*G*t*t)
        pos_error.append(math.hypot(dz,dy))
        h_error.append(abs(flow['dischargeM3S']/(flow['lipWidthM']*math.hypot(speed,G*t))-f['normalThicknessM']))
    T=expected['theoryEventsS']
    actual=[
        next(r['time_s'] for r in rows if r['trace_1_scale']>=.0105),
        next(r['time_s'] for r in rows if r['time_s']>T[0] and r['trace_1_z']>=LIP-.001),
        next(r['time_s'] for r in rows if r['time_s']>T[1] and r['trace_1_h']<=flow['outletStageM']+.014),
        next(r['time_s'] for r in rows if T[2] <= r['time_s'] < T[3]+.20 and r['lead_foam_scale']>=.205),
        next(r['time_s'] for r in rows if r['time_s']>T[2] and r['trace_1_z']>=P['outletZM']-.0015),
    ]
    droplet=next(r['time_s'] for r in rows if r['time_s']>T[2] and r['lead_impact_droplet_scale']>.0013)
    expected.update(observedEventsS=actual, observedDropletS=droplet,maxCentreErrorM=max(pos_error),maxThicknessErrorM=max(h_error),
                    maxChronologyErrorS=max(abs(u-v) for u,v in zip(actual,T)))
    assert expected['maxCentreErrorM'] < P['tolerances']['trajectoryM']
    assert expected['maxThicknessErrorM'] < P['tolerances']['thicknessM']
    assert expected['maxChronologyErrorS'] < P['tolerances']['referenceTimingS']
    return expected


def decimal_fr(x):
    return str(x).replace('.',',')


def event_plot(out, result, traces):
    fig=plt.figure(figsize=(12.8,8.0),facecolor='white',layout='constrained')
    gs=fig.add_gridspec(2,2,height_ratios=[1,1.22])
    a,b,c=fig.add_subplot(gs[0,0]),fig.add_subplot(gs[0,1]),fig.add_subplot(gs[1,:])
    fig.suptitle("WAT-047   Cascade basse sur seuil\nVol de la lame et chronologie de l’impact",x=.025,ha='left',size=19,weight='semibold')
    H=np.linspace(.25,.75,210)
    a.plot(H,np.sqrt(2*H/G)*1000,color=NAVY,lw=2,label='Chute libre théorique')
    for s,col,dx,dy in zip(result,PALETTE,(-.234,.043),(13,-28)):
        d=s['dropM']
        o=s['observedEventsS']
        measured=(o[2]-o[1])*1000
        a.scatter(d,measured,c=col,s=58,zorder=3)
        a.annotate(('Nominal' if s['state']=='nominal' else 'Étiage')+f'  {measured:.0f} ms',
                   xy=(d,measured),xytext=(d+dx,measured+dy),color=col,fontsize=9,
                   arrowprops={'arrowstyle':'-','color':col,'lw':1.1})
    a.set(xlim=(.24,.76),ylim=(210,415),xlabel='Hauteur de chute (m)',ylabel='Délai lèvre → impact (ms)')
    a.legend(frameon=False,loc='upper left',fontsize=8)
    a.xaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:.2f}'.replace('.',',')))
    for i,(s,col) in enumerate(zip(result,PALETTE)):
        names=['Lèvre','Impact','Écume']
        base=list(s['theoryEventsS'][1:4])
        obs=list(s['observedEventsS'][1:4])
        for j,(role,theory,sensed) in enumerate(zip(names,base,obs)):
            y=2*i+(j-1)*.52
            b.plot([.5,1.025],[y,y],color='#e4eaeb',lw=1,solid_capstyle='round')
            b.vlines(theory,y-.17,y+.17,color=NAVY,lw=1)
            b.scatter(sensed,y,color=col,s=43,zorder=3)
            b.text(.50,y+.12,role,size=8,color=NEUTRAL)
            b.text(min(sensed+.015,.982),y-.10,f'{sensed*1000:.0f} ms',size=8,va='top',color=col)
    b.set(xlim=(.485,1.025),ylim=(-.87,2.95),yticks=[],xlabel='Temps écoulé dans la prise (s)',title='Images mesurées et repères théoriques')
    b.xaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:.2f}'.replace('.',',')))
    for idx, row in enumerate(traces[0][:]):
        if not idx:
            continue
    for i,col in enumerate((PALETTE[0],PALETTE[1],'#4758a0'),start=1):
        field=f'trace_{i}_z'
        rows=[r for r in traces[0] if .13<r['time_s']<4.2 and r[f'trace_{i}_scale']>=.0115]
        c.plot([r['time_s'] for r in rows],[r[field] for r in rows],label=f'Traceur {i}',color=col,lw=2)
    s=result[0]
    c.axhspan(LIP,s['impactZ'],color='#eaf3f3',alpha=.7)
    for y,name in [(0,'IN'),(LIP,'Lèvre'),(s['impactZ'],'Pied de lame'),(P['outletZM'],'OUT')]:
        c.axhline(y,color=NEUTRAL,lw=.8,ls='--')
        c.text(4.0,y+.031,name,fontsize=9,ha='right',color=NEUTRAL)
    c.set(xlim=(0,4.14),ylim=(-.07,1.95),xlabel='Temps écoulé dans la prise nominale (s)',ylabel='Distance vers l’aval (m)')
    c.xaxis.set_major_locator(MultipleLocator(.5))
    c.xaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:.1f}'.replace('.',',')))
    c.legend(frameon=False,ncol=3,loc='upper left',fontsize=9)
    fig.savefig(out/'courbes-impact.png',dpi=180)
    plt.close(fig)


def profile_image(incoming, out, summary):
    source=Image.open(incoming/'profil.png').convert('RGB')
    width,height=source.size
    canvas=Image.new('RGB',(width,height+250),'white')
    canvas.paste(source,(0,150))
    draw=ImageDraw.Draw(canvas)
    font=str(Path(matplotlib.get_data_path())/"fonts"/"ttf"/"DejaVuSans.ttf")
    main=ImageFont.truetype(font,52)
    medium=ImageFont.truetype(font,30)
    note=ImageFont.truetype(font,24)
    draw.text((50,39),"WAT-047   Profil de la lame",font=main,fill=NAVY)
    draw.text((53,108),"Nominal   ·   Écoulement de gauche à droite   ·   Vue orthographique",font=note,fill=NEUTRAL)
    proj=json.loads((incoming/'profil-projection.json').read_text())
    def place(coords):
        return (round(width*coords[0]),round(height*(1-coords[1])+150))
    points={k:place(v) for k,v in proj.items()}
    for key in ('levre','impact'):
        x,y=points[key]
        draw.ellipse((x-8,y-8,x+8,y+8),fill=PALETTE[0],outline='white',width=2)
    lip,impact=points['levre'],points['impact']
    draw.line([lip,(lip[0]-93,lip[1]-73),(lip[0]-250,lip[1]-73)],fill=PALETTE[0],width=3)
    draw.text((lip[0]-252,lip[1]-151),"Lèvre",font=medium,fill=NAVY)
    draw.text((lip[0]-252,lip[1]-110),f"Épaisseur  {summary['nominalThicknessM'][0]*1000:.1f} mm".replace('.',','),font=note,fill=NEUTRAL)
    draw.line([impact,(impact[0]+103,impact[1]-86),(impact[0]+274,impact[1]-86)],fill=PALETTE[0],width=3)
    draw.text((impact[0]+106,impact[1]-166),"Impact",font=medium,fill=NAVY)
    draw.text((impact[0]+106,impact[1]-127),f"Épaisseur  {summary['nominalThicknessM'][1]*1000:.1f} mm".replace('.',','),font=note,fill=NEUTRAL)
    dim_x=int(width*.89)
    draw.line([(dim_x,lip[1]),(dim_x,impact[1])],fill=NAVY,width=3)
    for y in (lip[1],impact[1]):
        draw.line([(dim_x-12,y),(dim_x+12,y)],fill=NAVY,width=3)
    draw.text((dim_x-42,(lip[1]+impact[1])//2-26),"0,500 m",anchor='rm',font=medium,fill=NAVY)
    x,y=55,canvas.height-62
    length=width*.20/1.12
    draw.line([(x,y),(x+length,y)],fill=NAVY,width=4)
    for z in (x,x+length):
        draw.line([(z,y-9),(z,y+9)],fill=NAVY,width=4)
    draw.text((x+length+21,y),"0,20 m",anchor='lm',font=note,fill=NEUTRAL)
    canvas.save(out/'coupe-cotee.png')


def luma(srgb):
    a=srgb.astype(float)/255
    linear=np.where(a<.04045,a/12.92,((a+.055)/1.055)**2.4)
    return linear@np.array([.2126,.7152,.0722])


def optical(incoming):
    file=incoming/'gris_projection.json'
    gray=None
    if file.exists():
        card=np.array(Image.open(incoming/'gris.png').convert('RGB'))
        h,w=card.shape[:2]
        positions=json.loads(file.read_text())
        def patch(uv):
            x,y=int(uv[0]*w),int((1-uv[1])*h)
            return card[y-9:y+10,x-9:x+10]
        g=patch(positions['gris'])
        p=patch(positions['blanc_comparaison'])
        gray={'greyMedianRGB':np.median(g,axis=(0,1)).tolist(),'whiteMedianRGB':np.median(p,axis=(0,1)).tolist(),
              'greyWhiteLinearRatio':float(np.median(luma(g))/np.median(luma(p)))}
    data={}
    for name in ('jour-a','jour-b','jour-c','nuit'):
        p=incoming/(name+'-optique.json')
        if not p.exists():
            continue
        meta=json.loads(p.read_text())
        ref='vue-b-sans-soleil' if name=='jour-c' else 'jour-sans-soleil'
        day=np.array(Image.open(incoming/(name+'.png')).convert('RGB'))
        base=np.array(Image.open(incoming/(ref+'.png')).convert('RGB')) if (incoming/(ref+'.png')).exists() else day
        H,W=day.shape[:2]
        uu,vv=meta['specularPredictionUv']
        x,y=uu*W,(1-vv)*H
        l= luma(day)
        delta=l-luma(base)
        yy,xx=np.ogrid[:H,:W]
        roi=(xx-x)**2+(yy-y)**2 < (W*.064)**2
        heat=np.maximum(delta,0)*roi
        cutoff=np.quantile(heat[roi],.91)
        heat=np.where(heat>max(.025,cutoff),heat,0)
        if heat.sum()>0:
            center=[float((heat*xx).sum()/heat.sum()/W),float(1-(heat*yy).sum()/heat.sum()/H)]
        else:
            center=None
        meta.update(measuredResponseUv=center, responsePeak=float(heat.max()),
                    roiLuma95=float(np.quantile(luma(day)[roi],.95)),
                    roiMeanLuma=float(np.mean(l[roi])))
        data[name]=meta
    return {'t39':gray,'opticalTests':data}


def summarize_player(player):
    if not player.is_dir() or not (player/'t61-player.csv').exists():
        return None
    data=csv_rows(player/'t61-player.csv')
    blocks=[]
    for mask in (1,3,7):
        for view in sorted({int(item['view']) for item in data}):
            select=[r for r in data if r['layer_mask']==mask and r['view']==view]
            if not select: continue
            row={'mask':mask,'view':view,'frames':len(select)}
            for k in ('frame_ms','submit_ms','complete_ms','main_ms','render_ms','gpu_ms','camera_cpu_ms','camera_gpu_ms'):
                readings=[r[k] for r in select if r.get(k,0)>0]
                row[k]=[float(np.percentile(readings,q)) for q in (50,95)] if readings else None
            for k in ('draws','triangles','near_m','near_sheet_triangles','far_sheet_triangles','droplets','mist_quads','mist_weight','droplet_weight'):
                row[k]=max(r[k] for r in select)
            blocks.append(row)
    return blocks


def reflection_evidence(player, out):
    if not (player/'t45-ssr.csv').exists():
        return None
    with (player/'t45-ssr.csv').open(newline='',encoding='utf-8') as stream:
        timeline=list(csv.DictReader(stream))
    rows=[]
    for r in timeline:
        u,v=float(r['mirror_u']),float(r['mirror_v'])
        center_out=float(r['marker_min_v'])>1
        if not (.05<u<.95 and .08<v<.92):
            continue
        name=f"{int(r['frame']):02d}.png"
        on=np.array(Image.open(player/'t45-ssr'/name).convert('RGB'))
        off=np.array(Image.open(player/'t45-repli'/name).convert('RGB'))
        w,h=on.shape[1],on.shape[0]
        x,y=round(u*w),round((1-v)*h)
        rx,ry=round(w*.031),round(h*.051)
        on=on[y-ry:y+ry+1,x-rx:x+rx+1]
        off=off[y-ry:y+ry+1,x-rx:x+rx+1]
        delta=luma(on)-luma(off)
        red=(on[...,0].astype(float)-on[...,1])-(off[...,0].astype(float)-off[...,1])
        rows.append({'frame':int(r['frame']),'markerOutside':center_out,'mirrorPositionUv':[u,v],
                     'probeActive':r['probe_active']=='True','p95AbsLumaDifference':float(np.quantile(np.abs(delta),.95)),
                     'p99RedChannelDelta':float(np.quantile(red,.99)),
                     'meanLumaWithSSR':float(luma(on).mean()),'meanLumaProbeOnly':float(luma(off).mean())})
    if not rows:
        return None
    data={'roiRadiusUv':[.031,.051],'rows':rows}
    poses=[row for row in rows if row['markerOutside']]
    if poses:
        data['firstMarkerOutside']=poses[0]['frame']
        data['offscreenP95Max']=max(r['p95AbsLumaDifference'] for r in poses)
        data['probeActiveOffscreen']=all(r['probeActive'] for r in poses)
    data['visibleRedDeltaMax']=max((r['p99RedChannelDelta'] for r in rows if not r['markerOutside']),default=None)
    (out/'t45-mesures.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return {k:v for k,v in data.items() if k!='rows'}


def performance_plot(out, groups):
    if not groups:
        return
    selected=[r for r in groups if r['mask']==7 and r['view']<5]
    x=[r['near_m'] for r in selected]
    fig,ax=plt.subplots(1,2,figsize=(11.2,4.4),facecolor='white',layout='constrained')
    fig.suptitle("WAT-047   Distance et coût de rendu du banc",x=.025,ha='left',size=16,weight='bold')
    left,right=ax
    left.plot(x,[r['droplets'] for r in selected],'-o',color=PALETTE[0],label='Gouttes actives au pic')
    left.plot(x,[r['mist_quads'] for r in selected],'-o',color=PALETTE[1],label='Quads de brume au pic')
    left.set(xlabel='Distance à la lame (m)',ylabel="Nombre d’éléments",ylim=(-.5,40))
    left.legend(frameon=False,fontsize=8)
    for prop,label,col in [('frame_ms','Trame entière (P95)',PALETTE[0]),
                           ('complete_ms','Soumission et attente (P95)',PALETTE[1]),
                           ('camera_gpu_ms','Intervalle GPU caméra (P95)','#495e9c')]:
        points=[(t,r[prop][1]) for t,r in zip(x,selected) if r.get(prop)]
        if points:
            right.plot(*zip(*points),'-o',color=col,label=label)
    right.axhline(1000/60,ls='--',lw=1,color=NEUTRAL,label='16,67 ms / 60 i/s')
    right.set(xlabel='Distance à la lame (m)',ylabel='Temps (ms)',ylim=(0,19))
    right.legend(frameon=False,fontsize=8)
    fig.savefig(out/'detail-distance.png',dpi=180)
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('blender',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--player',type=Path,default=Path('missing'))
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    reopened=json.loads((args.blender/'blender-audit.json').read_text(encoding='utf-8'))
    traces=[csv_rows(args.blender/('blender-timeline-'+s['id']+'.csv')) for s in P['states']]
    states=[check_mesh(a,flow,values(flow),rows) for a,flow,rows in zip(reopened['modes'],P['states'],traces)]
    performance=summarize_player(args.player)
    result={'variants':states,**optical(args.blender),'t61':performance,'t45':reflection_evidence(args.player,args.out)}
    performance_plot(args.out,performance)
    (args.out/'mesures.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    event_plot(args.out,states,traces)
    profile_image(args.blender,args.out,states[0])
    with (args.out/'sensibilite.csv').open('w',newline='',encoding='utf-8') as dst:
        w=csv.writer(dst)
        w.writerow(('drop_m','impact_delay_s','foam_delay_from_lip_s','flight_run_nominal_lip_speed_m'))
        for h in P['limits']['sensitivityDropM']:
            time=math.sqrt(2*h/G)
            w.writerow((h,f'{time:.6f}',f'{time+FOAM:.6f}',f'{time*P["states"][0]["lipSpeedMps"]:.6f}'))


if __name__=='__main__':
    main()
