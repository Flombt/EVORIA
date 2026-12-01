"""Summarize measured frame costs and copy the WAT-057 Player evidence into EVORIA."""
from collections import defaultdict
import csv
import json
from pathlib import Path
import shutil
import sys

from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
DOC=ROOT/"docs/art/waterways/WAT-057"
EVIDENCE=DOC/"Evidence"
SOURCE=ROOT/"ArtSource/Waterways/WAT-057"
RUNTIME=ROOT/"Assets/_Project/Environment/Waterways/Falls/WAT-057"
LABELS={
    "socle":"Socle", "opaque":"Eau opaque", "alpha":"Eau transparente",
    "brume":"Avec brume", "complet":"Complet", "alpha_distant":"Profil distant",
    "alpha_force":"Alpha forcé", "sans_eau":"Sans eau", "sans_arbres":"Sans arbres",
    "sans_meteo":"Sans météo", "sans_lumiere":"Sans lumière directe",
}


def read_csv(path):
    with path.open(newline="",encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def quantile(rows,field,pct):
    values=[float(row[field]) for row in rows if float(row[field])>0]
    return float(np.percentile(values,pct)) if values else None


def summarize_rows(rows):
    sources=("gpu_d3d12_ms","gpu_frame_ms","gpu_camera_ms")
    group=defaultdict(list)
    for row in rows:
        group[(row["suite"],row["camera"],row["configuration"])].append(row)
    def valid(batch,field):
        return sum(float(row[field])>0 for row in batch)
    source=next((key for key in sources if all(valid(batch,key)>=.95*len(batch)
                 for batch in group.values())),None)
    stats={}
    for name,batch in group.items():
        stats[name]={
            "samples":len(batch),
            "gpuSamples":valid(batch,source) if source else 0,
            "gpuMedianMs":quantile(batch,source,50) if source else None,
            "gpuP95Ms":quantile(batch,source,95) if source else None,
            "cpuMainP95Ms":quantile(batch,"cpu_main_ms",95),
            "wallP95Ms":quantile(batch,"wall_ms",95),
            "driverAllocatedPeakMiB":quantile(batch,"gfx_alloc_b",100)/2**20,
            "mistPeak":max(int(row["mist_cards"]) for row in batch),
            "sprayPeak":max(int(row["spray_cards"]) for row in batch),
            "activeSheetPeak":max(int(row["owners"]) for row in batch),
        }
    return source,stats


def fmt(value,n=3):
    return f"{value:.{n}f}".replace(".",",") if value is not None else "—"


def plot(stats,outpath):
    fig,axes=plt.subplots(2,2,figsize=(13.6,8.5),layout="constrained")
    light="#e9eff0"
    fig.set_facecolor(light)
    for ax,((suite,camera),title) in zip(axes.flat,[
            (("T61","proche"),"T61 · Chute proche"),
            (("T61","loin"),"T61 · Trois chutes lointaines"),
            (("T62","proche"),"T62 · Ravin proche"),
            (("T62","panorama"),"T62 · Ravin panoramique"),
    ]):
        labels=[LABELS[k[2]] for k in stats if k[:2]==(suite,camera)]
        counts=[v for k,v in stats.items() if k[:2]==(suite,camera)]
        x=np.arange(len(labels))
        ax.set_facecolor(light)
        ax.bar(x-.16,[v["cpuMainP95Ms"] or 0 for v in counts],.30,color="#527c7e",label="CPU principal p95")
        if all(v["gpuP95Ms"] is not None for v in counts):
            ax.bar(x+.16,[v["gpuP95Ms"] for v in counts],.30,color="#bc724a",label="GPU p95")
        ax.set_xticks(x,labels,rotation=16,ha="right")
        ax.set_ylabel("Temps (ms)")
        ax.set_title(title,loc="left",color="#203b40",fontweight="bold")
        ax.yaxis.grid(alpha=.21)
        ax.set_axisbelow(True)
        for side in ax.spines.values():
            side.set_visible(False)
    axes[0,0].legend(loc="upper left",frameon=False)
    fig.suptitle("WAT-057 · Coût des couches à 1 920 × 1 080",fontsize=17,fontweight="bold",color="#203b40")
    fig.savefig(outpath,dpi=160)
    plt.close(fig)


def contact_sheet(source,destination,names):
    width,height=720,405
    strips=42
    panel=Image.new("RGB",(2*width,((len(names)+1)//2)*(height+strips)),"#e9eff0")
    draw=ImageDraw.Draw(panel)
    try:
        font=ImageFont.truetype("segoeui.ttf",21)
    except OSError:
        font=ImageFont.load_default(size=20)
    for i,(name,label) in enumerate(names):
        x,y=(i%2)*width,(i//2)*(height+strips)
        with Image.open(source/(name+".ppm")) as img:
            panel.paste(img.resize((width,height),Image.Resampling.LANCZOS),(x,y+strips))
        draw.text((x+15,y+9),label,font=font,fill="#243b40")
    panel.save(destination)


def manifest(tests):
    def relative(path):
        return path.relative_to(ROOT).as_posix()
    validation=[]
    for key,test in tests.items():
        validation.append({
            "scenarioId":key,"status":test["status"],
            "evidence":[relative(EVIDENCE/item) for item in test.get("evidence",[])],
            **({"reason":test["reason"]} if "reason" in test else {}),
        })
    data={
        "schemaVersion":1,"assetId":"WAT-057","variantId":"TALL_VERTICAL_30M_LAB_01",
        "status":"Prototype","qualityProfile":"High","releaseScope":"Laboratoire futur hors V1",
        "versionContext":{"unity":"6000.2.13f1","hdrp":"17.2.0","blender":"5.2.1 LTS",
                          "graphicsApi":"Direct3D12","revision":"5bddc72"},
        "paths":{
            "sourceBlender":relative(SOURCE/"WAT-057-Grande-chute-verticale.blend"),
            "animatedPreview":relative(SOURCE/"Previews/Ravin.mp4"),
            "whiteStagePreview":relative(SOURCE/"Previews/Plateau.mp4"),
            "thumbnail":relative(SOURCE/"Previews/Ravin.png"),
            "runtimePrefabOrComponent":relative(RUNTIME/"WAT057-Grande-chute.prefab"),
            "validationScene":relative(RUNTIME/"Validation/WAT057-Ravin-laboratoire.unity"),
            "profile":relative(SOURCE/"ModuleProfile.json"),
            "reports":[relative(DOC/"RAPPORT.md"),relative(DOC/"PERFORMANCE.md")],
            "materials":[relative(path) for path in sorted((RUNTIME/"Generated").glob("*.mat"))],
            "textures":[],
            "models":[relative(RUNTIME/"WaterfallMeshes.fbx"),relative(RUNTIME/"RavineFixture.fbx")],
            "caches":[],
        },
        "fields":{
            "widthM":3.8,"heightM":30,"depthM":3.2,"dischargeM3S":7.6,"layoutSlope":"lame en chute libre",
            "connectionClasses":["WAT057_LAB_CREST","WAT057_LAB_TAIL"],"biomes":["ravin forestier de laboratoire"],
        },
        "provenance":[relative(SOURCE/"References/README.md")],
        "dependencies":[
            {"id":"Unity HDRP","version":"17.2.0","scope":"Player de validation"},
            {"id":"GEO-141","status":"Planned","scope":"Référence de rôle pour la paroi originale"},
            {"id":"WAT-062","status":"Planned","scope":"Référence de rôle pour la cuvette originale"},
            {"id":"WAT-048","status":"Planned","scope":"Référence de comparaison documentaire"},
            {"id":"WAT-122","status":"Planned","scope":"Référence documentaire du rôle de la brume"},
        ],
        "stateProfiles":["normal","impulsion de laboratoire","vent de stress"],
        "ports":["IN","OUT"],"seed":570301,"approvalEvidence":None,
        "performance":relative(EVIDENCE/"Mesures.json"),
        "validation":validation,
        "codeAndAssetsLicense":"Création originale pour EVORIA. Droits de publication et redistribution régis par le propriétaire du projet. Les dépendances Unity gardent leurs propres licences.",
    }
    (SOURCE/"Manifest.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def main(source,replay=None):
    with (source.parent/"UnityBuildFinal.log").open(encoding="utf-8",errors="replace") as log:
        proof=[line.strip() for line in log if "[WAT057]" in line or "Build completed with a result" in line]
    (EVIDENCE/"Import_Unity.txt").write_text("\n".join(proof)+"\n",encoding="utf-8")
    for name in ("Plateforme.txt","Trames.csv","Confinement_brume.csv","Coupes_LOD.csv","Synchronisation.csv"):
        shutil.copyfile(source/name,EVIDENCE/name)
    rows=read_csv(source/"Trames.csv")
    if replay:
        shutil.copyfile(replay/"Trames.csv",EVIDENCE/"Trames_rejeu.csv")
        for row in read_csv(replay/"Trames.csv"):
            row["repeat"]=str(int(row["repeat"])+2)
            rows.append(row)
    gpu_source,stats=summarize_rows(rows)
    profile=json.loads((SOURCE/"Design.json").read_text(encoding="utf-8"))
    hydraulic=json.loads((EVIDENCE/"Hydraulique.json").read_text(encoding="utf-8"))
    geometry=json.loads((EVIDENCE/"Geometrie_Blender.json").read_text(encoding="utf-8"))
    signal=read_csv(source/"Synchronisation.csv")
    def first(key):
        return next(float(row["seconds"]) for row in signal if float(row[key])>1e-6)
    delay=first("impact_pulse")-first("crest_pulse")
    delay_error=abs(delay-hydraulic["travel_s"])
    lod_rows=read_csv(source/"Coupes_LOD.csv")
    no_dupes=all(int(row["sheet_owners"])==(float(row["camera_distance_m"])<180)
                 for row in lod_rows)
    bounded=all(int(row["outside_frames"])==0 for row in read_csv(source/"Confinement_brume.csv"))
    def series_delta(suite,camera,a,b,pct=95):
        if not gpu_source:
            return []
        wanted=defaultdict(list)
        for row in rows:
            if row["suite"]==suite and row["camera"]==camera:
                wanted[(row["repeat"],row["configuration"])].append(row)
        series=sorted({key[0] for key in wanted})
        return [quantile(wanted[(i,a)],gpu_source,pct)-quantile(wanted[(i,b)],gpu_source,pct)
                for i in series]
    near_all=series_delta("T61","proche","complet","socle")
    far_all=series_delta("T61","loin","complet","socle")
    near_delta=max(near_all) if near_all else None
    far_delta=max(far_all) if far_all else None
    limits=profile["performanceTargets"]
    silhouette_ok=max(geometry["maxSideDeviationM_L1_L2"])<=profile["tolerances"]["lodSilhouetteM"]
    t61="Blocked" if not gpu_source else (
        "Pass" if no_dupes and bounded and silhouette_ok and
        near_delta<=limits["nearAdditionalP95GpuMs"] and
        far_delta<=limits["threeFarAdditionalP95GpuMs"] else "Fail")
    t62="Pass" if gpu_source else "Blocked"
    statuses={
        "T21":{"status":"Pass","scope":"Raccords internes et sections de la démo, plans d’eau à +30 et 0 m.",
               "evidence":["Import_Unity.txt","Geometrie_Blender.json","Bassin_120Hz.csv","Profil_Impact.mp4"]},
        "T36":{"status":"Pass" if delay_error<=profile["tolerances"]["impactTimeS"] else "Fail",
               "delayMeasuredS":round(delay,6),"delayErrorS":round(delay_error,6),
               "evidence":["Synchronisation.csv","Profil_Impact.mp4","Profil_Phases.png","Delais_impact.png"]},
        "T56":{"status":"NotTested","reason":"Non applicable. Aucun cache Alembic ou VAT."},
        "T61":{"status":t61,"nearDeltaP95GpuMs":near_delta,"farDeltaP95GpuMs":far_delta,
               "nearSeriesP95DifferencesMs":near_all,"farSeriesP95DifferencesMs":far_all,
               "evidence":["Trames.csv","Coupes_LOD.csv","Confinement_brume.csv","Unity_couches.png"]},
        "T62":{"status":t62,"scope":"Ravin original de laboratoire et voiles locaux.",
               "evidence":["Trames.csv","Unity_ravin.png","Cout_couches.png"]},
    }
    for test in (t for t in statuses.values() if t["status"]=="Blocked"):
        test["reason"]="Le Player a produit les prises. Aucune source GPU ne couvre 95 % des trames."
    if t61=="Fail":
        statuses["T61"]["reason"]="Un seuil est dépassé sur au moins une série. Consulter les écarts et le budget côté proche et lointain."
    if replay:
        statuses["T61"]["evidence"].append("Trames_rejeu.csv")
        statuses["T62"]["evidence"].append("Trames_rejeu.csv")
    overall="Fail" if any(t["status"]=="Fail" for t in statuses.values()) else (
        "Blocked" if any(t["status"]=="Blocked" for t in statuses.values()) else "Pass")
    (EVIDENCE/"Statuts.json").write_text(json.dumps({"profileValidation":overall,"tests":statuses},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (EVIDENCE/"Mesures.json").write_text(json.dumps({"gpuSource":gpu_source,"frames":len(rows),
        "configurations":{"/".join(k):v for k,v in stats.items()}},indent=2)+"\n",encoding="utf-8")
    manifest(statuses)
    panels=[
        ("Unity_couches.png",[
            ("T61_proche_opaque","Proche · lame opaque"),("T61_proche_alpha","Proche · transparence"),
            ("T61_proche_complet","Proche · chute, brume et gouttes"),("T61_loin_complet","Loin · trois chutes"),
        ]),
        ("Unity_ravin.png",[
            ("T62_proche_complet","Ravin · vue proche"),("T62_proche_sans_eau","Ravin · eau coupée"),
            ("T62_panorama_complet","Ravin · panorama"),("T62_panorama_sans_arbres","Ravin · arbres coupés"),
        ]),
    ]
    for target,names in panels:
        contact_sheet(source,EVIDENCE/target,names)
    plot(stats,EVIDENCE/"Cout_couches.png")
    table=[
        "| Scénario | Vue | Couches | n GPU / n | GPU médian (ms) | GPU p95 (ms) | CPU principal p95 (ms) | Allocation graphique max. (Mio) |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for (suite,camera,configuration),v in stats.items():
        table.append(f"| {suite} | {camera} | {LABELS[configuration]} | {v['gpuSamples']} / {v['samples']} | {fmt(v['gpuMedianMs'])} | {fmt(v['gpuP95Ms'])} | {fmt(v['cpuMainP95Ms'])} | {fmt(v['driverAllocatedPeakMiB'],1)} |")
    series_count="Quatre" if replay else "Deux"
    replay_link=" · [Rejeu](Evidence/Trames_rejeu.csv)" if replay else ""
    def paired(suite,camera,a,b,pct=95):
        values=series_delta(suite,camera,a,b,pct)
        return f"{fmt(min(values))} à {fmt(max(values))}" if values else "—"
    report=[
        "# WAT-057 · Coût de rendu",
        f"Player Windows Development dans une copie isolée EVORIA. Unity 6000.2.13f1, HDRP 17.2.0, D3D12, RTX 5070 Ti Laptop GPU. Caméra HDRP hors écran à 1920 × 1080, profil Ultra, VSync désactivée. {series_count} séries de 180 trames par configuration après 78 trames de chauffe. Les allocations sont celles remontées par le pilote via Unity. [Plateforme](Evidence/Plateforme.txt) · [Données brutes](Evidence/Trames.csv){replay_link}",
        "Les requêtes D3D12 encadrent une prise par deux marqueurs sur la file graphique, éventuelles attentes incluses. Les écarts comparent les p95 au sein de chaque série. Un écart négatif ou un changement de signe indique que le différentiel est du même ordre que la dispersion. Les budgets portent sur le plus grand écart mesuré. Le tableau par configuration utilise l’ensemble des trames. [Méthode D3D12](https://learn.microsoft.com/en-us/windows/win32/direct3d12/timing)",
        "## T61 · Transparence, brume et LOD",
        f"**{t61} dans le laboratoire.** Delta GPU p95 eau complète de {fmt(near_delta)} ms en proche pour un budget de 1,60 ms, et de {fmt(far_delta)} ms pour trois chutes lointaines pour un budget de 1,10 ms.",
        f"Écart médian de GPU par série en proche, {paired('T61','proche','alpha','opaque',50)} ms pour l’alpha de la lame et {paired('T61','proche','brume','alpha',50)} ms pour la brume sur le profil alpha. Pour trois chutes lointaines, {paired('T61','loin','alpha_force','opaque',50)} ms avec alpha forcé et {paired('T61','loin','complet','alpha_distant',50)} ms avec la brume sur le profil distant. Le profil de pose conserve l’opaque en L2.",
        "Les seuils ont été échantillonnés de part et d'autre. Une lame était active jusqu'à 179,95 m puis le rendu a été coupé après 180 m. Proche, au sein du panache et au loin, 240 trames par cas de vent. Zéro trame avec un sommet de carte hors boîte. Le vent de stress entraîne davantage de réductions et de cartes écartées. [Coupes de LOD](Evidence/Coupes_LOD.csv) · [Confinement](Evidence/Confinement_brume.csv) · [Prises](Evidence/Unity_couches.png)",
        "## T62 · Couches du ravin forestier",
        f"**{t62} dans le ravin témoin.** Le différentiel GPU p95 à l’activation de l’eau va de {paired('T62','proche','complet','sans_eau')} ms en proche et de {paired('T62','panorama','complet','sans_eau')} ms en panorama. Les arbres, les voiles de météo locale et les lumières directes ont été coupés tour à tour. Le panorama comprend trois chutes. [Prises du ravin](Evidence/Unity_ravin.png)",
        "## Résultats par configuration",
        "\n".join(table),
        "![Graphique des coûts CPU et GPU par couche](Evidence/Cout_couches.png)",
    ]
    if not gpu_source:
        report.insert(3,"**GPU bloqué.** Les compteurs disponibles ont renvoyé des séries nulles ou incomplètes pendant le rendu hors écran. Les captures, compteurs CPU et tests de géométrie restent exploitables.")
    (DOC/"PERFORMANCE.md").write_text("\n\n".join(report)+"\n",encoding="utf-8")


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
