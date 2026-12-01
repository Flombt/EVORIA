"""Local SI reference for WAT-057. Run with Python from the EVORIA checkout."""
from __future__ import annotations

import csv
import json
from math import cos, exp, hypot, pi, sin, sqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "ArtSource/Waterways/WAT-057"
REPORT = ROOT / "docs/art/waterways/WAT-057/Evidence"
RUNTIME = ROOT / "Assets/_Project/Environment/Waterways/Falls/WAT-057"
DESIGN = json.loads((SOURCE / "Design.json").read_text(encoding="utf-8"))
G = DESIGN["gravityMps2"]
H = DESIGN["heightM"]
U = DESIGN["lipSpeedMps"]
B = DESIGN["widthM"]
Q = DESIGN["nominalQ"]
TAU = sqrt(2 * H / G)
H0 = Q / (B * U)
OUT_WIDTH = DESIGN["outletWidthM"]
OUT_C = OUT_WIDTH * DESIGN["outletCoefficient"]
OUT_HEAD = (Q / OUT_C) ** (2 / 3)
IMPACT = U * TAU


def pulse(t):
    x = (t - DESIGN["pulseStartS"]) / DESIGN["pulseDurationS"]
    return sin(pi * x) ** 2 if 0 < x < 1 else 0.0


def discharge(t):
    return Q * (1 + DESIGN["pulseAmplitude"] * pulse(t))


def width(drop):
    q = min(1., max(0., drop / H))
    return B + (DESIGN["impactWidthM"] - B) * q ** 1.65


def section(t, height=H):
    drop = min(height, .5 * G * t * t)
    speed = hypot(U, G * t)
    b = width(drop)
    return (U * t, height - drop, b, Q / (b * speed))


def local_lip(n):
    """1D Saint-Venant, transmissive lip and a shallow local crest obstacle."""
    length = DESIGN["lipDomainM"][2] + .6
    dx = length / n
    xs = [(i + .5) * dx - length for i in range(n)]
    bed = [.021 * exp(-((x + .63) / .32) ** 2) for x in xs]
    slopes = [(bed[min(n-1, i+1)] - bed[max(0, i-1)]) /
              ((min(n-1, i+1) - max(0, i-1)) * dx) for i in range(n)]
    depth = [H0] * n
    flow = [Q / B] * n
    t = vin = vout = 0.0
    before = B * dx * sum(depth)
    results = []
    min_h = H0
    peak_cfl = 0
    while t < 5.0 - 1e-10:
        cfl_speed = max(abs(q / h) + sqrt(G * h) for h, q in zip(depth, flow))
        dt = min(.40 * dx / cfl_speed, 5-t)
        bind_q = discharge(t) / B
        left_h = [bind_q / U, *depth]
        right_h = [*depth, depth[-1]]
        left_q = [bind_q, *flow]
        right_q = [*flow, flow[-1]]
        mass, impulse = [], []
        for hl, hr, ql, qr in zip(left_h, right_h, left_q, right_q):
            c = max(abs(ql / hl) + sqrt(G * hl), abs(qr / hr) + sqrt(G * hr))
            mass.append(.5 * (ql + qr - c * (hr - hl)))
            impulse.append(.5 * (ql * ql / hl + qr * qr / hr + .5 * G * (hl * hl + hr * hr)
                                  - c * (qr - ql)))
        next_h = [h + dt / dx * (mass[i] - mass[i+1]) for i, h in enumerate(depth)]
        next_q = [q + dt / dx * (impulse[i] - impulse[i+1]) - dt * G * depth[i] * slopes[i]
                  for i, q in enumerate(flow)]
        assert min(next_h) > .3, min(next_h)
        min_h = min(min_h, min(next_h))
        peak_cfl = max(peak_cfl, dt * cfl_speed / dx)
        v_app, v_detach = mass[0] * B, mass[-1] * B
        vin += dt * v_app
        vout += dt * v_detach
        t += dt
        results.append((t, v_app, v_detach, next_h[-1]))
        depth, flow = next_h, next_q
    after = B * dx * sum(depth)
    return {"cells":n, "dx_m":dx, "peak_cfl":peak_cfl, "minimum_depth_m":min_h,
            "end_depth_m":depth[-1], "end_q_m3s":flow[-1]*B, "balance_residual_m3":after-before-vin+vout,
            "crest_peak_m3s":max(r[2] for r in results), "data":results}


def volume(eta):
    depth = DESIGN["basinDepthM"]
    a0, b0 = DESIGN["basinBottomRadiiM"]
    a1, b1 = DESIGN["basinSurfaceRadiiM"]
    a, b = (a1 - a0) / depth, (b1 - b0) / depth
    h = max(0.0, depth + eta)
    return pi * (a0*b0*h + .5*(a0*b+b0*a)*h*h + a*b*h**3/3)


def stage(v):
    lo, hi = -.34, .34
    assert volume(lo) <= v <= volume(hi)
    for _ in range(32):
        mid = (lo + hi) / 2
        if volume(mid) > v:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def basin(rate, initial=0.0):
    """Control volume from two linear side slopes, with an open rating curve."""
    dt = 1 / rate
    state = volume(initial)
    initial_volume = state
    accum_in = accum_out = 0.0
    rows = []
    for frame in range(round(12*rate)+1):
        t = frame*dt
        z = stage(state)
        q_in = discharge(t-TAU)
        q_out = OUT_C * max(0., OUT_HEAD+z)**1.5
        rows.append((t, discharge(t), q_in, q_out, z))
        if frame < 12*rate:
            state += dt * (q_in-q_out)
            accum_in += dt*q_in
            accum_out += dt*q_out
    return {"updates_hz":rate, "peak_stage_m":max(x[4] for x in rows), "final_stage_m":rows[-1][4],
            "balance_residual_m3":state-initial_volume-accum_in+accum_out, "data":rows}


def parcel(height, start_depth, drag, step):
    """Integrate drops emitted from the core at an assigned breakup depth."""
    t0 = sqrt(2*min(start_depth, height)/G)
    vz0 = G*t0
    z = min(start_depth,height)
    t = t0
    vz = vz0
    while z < height:
        if drag:
            target_speed = G/drag
            e = exp(-drag*step)
            dz = target_speed*step+(vz-target_speed)*(1-e)/drag
            next_v = target_speed+(vz-target_speed)*e
        else:
            dz = vz*step+.5*G*step**2
            next_v = vz+G*step
        if z+dz >= height:
            fraction=(height-z)/dz
            return t+step*fraction, vz+(next_v-vz)*fraction
        z += dz
        vz = next_v
        t += step
    return t, vz


def save_csv(path, labels, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer=csv.writer(f)
        writer.writerow(labels)
        writer.writerows(rows)


def make_profile():
    template = (ROOT / ".agents/skills/evoria-advanced-waterways-engineering/assets/examples/WAT-047-low-fall.json")
    profile = json.loads(template.read_text(encoding="utf-8"))
    tolerances = {"positionM":.02,"normalAngleDeg":2,"tangentAngleDeg":2,"stageM":.015,"bedM":.015,
                  "widthM":.03,"areaM2":.04,"depthM":.015,"fluxM3S":.03,"speedMps":.05}
    ports=[]
    sections=[]
    for name,y,z,head,w,q in [
        ("IN", H, -DESIGN["approachM"], H0,B,-Q),
        ("OUT", 0.0, DESIGN["outZ"], OUT_HEAD,OUT_WIDTH,Q),
    ]:
        bed=y-head
        area=w*head
        code=f"WAT057_{name}_RECT_01"
        ports.append({"id":name,"role":"inlet" if q<0 else "outlet",
                      "connectionClass":"WAT057_LAB_CREST" if q<0 else "WAT057_LAB_TAIL",
                      "crossSectionId":code,"positionM":[0,y,z],"outwardNormal":[0,0,-1 if q<0 else 1],
                      "flowTangent":[0,0,1],"widthM":w,"bedYM":bed,"waterYM":y,"depthM":head,
                      "sectionAreaM2":area,"outwardDischargeM3S":q,"outwardMeanSpeedMps":q/area,
                      "fluxRangeM3S":sorted([q,q*(1+DESIGN["pulseAmplitude"])]),"tolerances":tolerances})
        sections.append({"id":code,"orderedOffsetsAndBedYM":[[-w/2,bed],[0,bed],[w/2,bed]]})
    profile.update({
        "assetId":DESIGN["id"],"variantId":DESIGN["variant"],"status":"Prototype",
        "verticalDatumId":"WAT057-pool-normal-zero","evidenceClass":"Illustrative",
        "lengthM":DESIGN["outZ"]+DESIGN["approachM"],"ports":ports,"crossSections":sections,
        "operatingRanges":{"lengthM":[35,35],"widthM":[B,B],"depthM":[H0,H0],
                           "slopeRatio":[30/35,30/35],"dischargeM3S":[Q,Q*1.14],"curvaturePerM":[0,0]},
        "boundaryConditions":"Prototype à 30 m. Approche imposée et exutoire ouvert à cote nominale. Impulsion de test +14 % à la lèvre.",
        "terrainFit":"Paroi et bassin originaux de laboratoire, rôles GEO-141 et WAT-062. Hauteur de pose 30 m ± 0,05 m.",
        "geometry":{"surfaceMethod":"Une lame loftée d’épaisseur SI, transitions locales",
                    "solidAssetIds":[],"collisionMethod":"Sections solides du seuil et de la cuvette hors fluide",
                    "footprint":"X ± 11,8 m autour du bassin, Z -12 à +23 m",
                    "anchors":["IN","LIP","IMPACT","OUT"]},
        "dependencies":[],
        "runtimeMethod":"Maillages mutuellement exclusifs par LOD. Horloge partagée, écume, projections et cartes bornées.",
        "qualityBudgetNote":"Profil de laboratoire Windows, budgets à juger sur trames et rapport.",
        "preview":{"status":"NotProduced","durationS":DESIGN["previewSeconds"],"fps":DESIGN["previewFps"],"loop":"Transient"},
        "validation":{"status":"NotTested","scenarioIds":["T21","T36","T56","T61","T62"]},
        "impact":{"linkedWaterbodyId":"WAT-062","centerM":[0,0,IMPACT],
                  "halfExtentM":[2.45,.28,1.30],"dropM":H,"inflowM3S":Q,
                  "representation":"Bassin version de laboratoire. L’impact relie lame et bassin, l’export n’a qu’une surface de réception."},
    })
    profile["physics"].update({"densityKgM3":DESIGN["densityKgM3"],
        "model":"Saint-Venant local à la lèvre, chute balistique, gouttes à traînée, stockage du bassin et loi de seuil.",
        "calibration":f"Chute idéale {TAU:.6f} s, portée {IMPACT:.6f} m et épaisseur initiale {H0:.6f} m."})
    media=SOURCE/"Previews"/"Ravin.mp4"
    if media.is_file():
        profile["preview"].update(status="Produced",evidence=media.relative_to(ROOT).as_posix())
    verified=REPORT/"Statuts.json"
    if verified.is_file():
        audit=json.loads(verified.read_text(encoding="utf-8"))
        profile["validation"].update(status=audit["profileValidation"],evidence=verified.relative_to(ROOT).as_posix())
    (SOURCE/"ModuleProfile.json").write_text(json.dumps(profile,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    runtime=dict(DESIGN)
    runtime["impactS"]=TAU
    runtime["impactZ"]=IMPACT
    runtime["outletHeadM"]=OUT_HEAD
    runtime["ports"]=ports
    (RUNTIME/"RuntimeProfile.json").write_text(json.dumps(runtime,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def plot(lips, pools, heights):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, panels = plt.subplots(1, 3, figsize=(14.4,4.4), layout="constrained")
    fig.patch.set_facecolor("#f6f7f4")
    primary = "#28656c"
    for ax in panels:
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(axis="y", alpha=.20)
    t, lip, qin, qout, z = zip(*pools[-1]["data"])
    panels[0].plot(t, lip,label="Émission lèvre",color="#9e6138",lw=1.5)
    panels[0].plot(t, qin,label="Arrivée au bassin",color=primary,lw=2)
    panels[0].plot(t,qout,label="Sortie du bassin",color="#566648",ls="--")
    panels[0].set(xlim=(0,7),xlabel="Temps (s)",ylabel="Débit (m³/s)",title="Onde de débit et impact")
    panels[0].annotate(f"{TAU:.3f} s".replace(".",","),((.8+TAU)/2+.4,8.48),ha="center",color=primary)
    panels[0].legend(frameon=False, loc="upper right", fontsize=8)
    for idx, label in enumerate(["Cœur de lame","Filet dès 8 m","Gouttes dès 20 m"]):
        panels[1].plot([r[0] for r in heights if r[1]==idx], [r[2] for r in heights if r[1]==idx],
                       "o-",lw=1.6,label=label)
    panels[1].set(xlabel="Hauteur (m)",ylabel="Délai idéal ou avec traînée (s)",title="Sensibilité à la hauteur")
    panels[1].legend(frameon=False,fontsize=8)
    for trial,label in zip(lips,["48 cellules","96 cellules"]):
        tr, _, qr, _ = zip(*trial["data"])
        panels[2].plot(tr,qr,lw=1.7,label=label)
    panels[2].set(xlabel="Temps (s)",ylabel="Débit à la crête (m³/s)",title="Domaine local de lèvre")
    panels[2].legend(frameon=False,fontsize=8)
    fig.suptitle("WAT-057   •   Délai de chute et réponse du bassin",fontsize=16,x=.045,ha="left",color="#253e3b")
    fig.savefig(REPORT/"Delais_impact.png",dpi=154)
    plt.close(fig)


def run():
    REPORT.mkdir(exist_ok=True,parents=True)
    make_profile()
    lips=[local_lip(n) for n in (48,96)]
    pools=[basin(n) for n in (30,60,120)]
    heights=[]
    for height in DESIGN["heightSensitivityM"]:
        for model, (start, drag) in enumerate([(0,0),(8,.18),(20,.52)]):
            t0, v0 = parcel(height,start,drag,1/60)
            t1, v1 = parcel(height,start,drag,1/120)
            heights.append((height,model,t1,v1,abs(t0-t1)))
    assert abs(parcel(H,0,0,1/120)[0]-TAU)<.00003
    assert max(abs(x["balance_residual_m3"]) for x in lips+pools) < DESIGN["tolerances"]["flowClosureM3"]
    assert abs(lips[0]["crest_peak_m3s"]-lips[1]["crest_peak_m3s"]) < .15
    assert abs(pools[0]["peak_stage_m"]-pools[-1]["peak_stage_m"]) < .00004
    for series in lips:
        save_csv(REPORT/f"Levre_{series['cells']}.csv",("t_s","q_in_m3s","q_lip_m3s","depth_lip_m"),series["data"])
    stable=pools[-1]
    save_csv(REPORT/"Bassin_120Hz.csv",("t_s","q_lip_m3s","q_impact_m3s","q_out_m3s","stage_m"),stable["data"])
    save_csv(REPORT/"Retard_hauteur.csv",("height_m","model_0core_1filament_2drops","time_s","velocity_z_mps","delta_60_120_s"),heights)
    save_csv(REPORT/"Sections_lame.csv",("flight_s","downstream_m","height_m","width_m","thickness_m"),
             [(TAU*i/120,*section(TAU*i/120)) for i in range(121)])
    plot(lips,pools,heights)
    trimmed=lambda rows:[{k:v for k,v in row.items() if k!="data"} for row in rows]
    metrics={"height_m":H,"gravity_mps2":G,"q_nominal_m3s":Q,"depth_at_lip_m":H0,
             "froude_lip":U/sqrt(G*H0),"travel_s":TAU,"impact_z_m":IMPACT,
             "impact_vertical_mps":G*TAU,"impact_total_mps":hypot(U,G*TAU),
             "impact_thickness_m":section(TAU)[3],"outfall_head_m":OUT_HEAD,
             "basin_volume_m3":volume(0),"impact_pulse_start_s":DESIGN["pulseStartS"]+TAU,
             "nominal_impact_power_w":DESIGN["densityKgM3"]*Q*G*H,
             "lip":trimmed(lips),"basin":trimmed(pools),"height_sensitivity":heights}
    (REPORT/"Hydraulique.json").write_text(json.dumps(metrics,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(metrics,indent=2,ensure_ascii=False))


if __name__=="__main__":
    run()
