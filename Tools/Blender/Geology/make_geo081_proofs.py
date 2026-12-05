"""Lay out studio renders, the full turn and two section planes for GEO-081."""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw
import numpy as np

from make_geo077_proofs import INK, PAPER, RULE, SUBTLE, font


def panel(page, path, rectangle, label, crop=None):
    x, y, width, height = rectangle
    with Image.open(path) as source:
        im = source.convert("RGB")
    if crop is not None:
        im = im.crop(crop)
    im.thumbnail((width, height - 33), Image.Resampling.LANCZOS)
    page.paste(im, (x + (width - im.width) // 2, y + (height - 33 - im.height) // 2))
    ImageDraw.Draw(page).text((x + 12, y + height - 31), label, font=font(22, True), fill=INK)


def title(page, main, sub):
    draw = ImageDraw.Draw(page)
    draw.text((68, 40), main, fill=INK, font=font(57, True))
    draw.text((72, 117), sub, fill=SUBTLE, font=font(24))
    draw.line((70, 165, page.width - 70, 165), fill=RULE, width=2)
    return draw


def studio(folder):
    stage = folder / "Studio"
    page = Image.new("RGB", (2048, 1770), PAPER)
    draw = title(page, "Galet à bande de quartz",
                 "GEO-081  ·  81 × 50 × 36 mm  ·  Filon de quartz dans granite à grain moyen")
    panel(page, stage / "01_Studio_Dry.png", (60, 184, 1160, 737), "Trois quarts · état sec")
    panel(page, stage / "02_Profile_Top.png", (1240, 184, 740, 377), "Dessus · axes a et b")
    panel(page, stage / "03_Profile_Front.png", (1240, 568, 740, 353), "Profil · axes a et c")
    draw.line((70, 950, 1978, 950), fill=RULE, width=2)
    for i, (name, label) in enumerate((
        ("06_Macro_Ruler", "Macro au réglet (mm)"),
        ("07_Clay", "Argile grise"),
        ("08_Wireframe", "Maillage LOD0 · 1 368 triangles"),
    )):
        panel(page, stage / (name + ".png"), (66 + 643 * i, 973, 622, 424), label)
    draw.line((70, 1422, 1978, 1422), fill=RULE, width=2)
    panel(page, stage / "09_Variants.png", (65, 1438, 1318, 282), "Trois variantes sous le même éclairage", (36, 313, 1464, 717))
    for n, label in enumerate(("Oblique traversante", "Bifurcation courte", "Largeur variable")):
        draw.text((1420, 1496 + 45*n), label, font=font(24, True), fill=INK)
    page.save(folder / "GEO081_Studio.png", optimize=True)


def continuity(folder, audit):
    stage, sections = folder / "Studio", folder / "Sections"
    page = Image.new("RGB", (2048, 1910), PAPER)
    draw = title(page, "Continuité du filon",
                 "GEO-081  ·  Tour à 360° et coupes dans la même nappe de quartz")
    refs = [(stage / "01_Studio_Dry.png", 0)]
    refs += [(stage / f"Orbit_{a:03}.png", a) for a in range(45, 360, 45)]
    for i, (path, angle) in enumerate(refs):
        panel(page, path, (65 + (i % 4) * 484, 180 + (i // 4) * 306, 472, 292), f"Azimut {angle}°")
    draw.line((70, 802, 1978, 802), fill=RULE, width=2)
    names = (
        ("Section_Oblique_Unabraded", "Avant abrasion · principe GEO-059"),
        ("Section_Oblique_Z16mm", "Coupe à z = 16 mm · vue du dessus"),
        ("Section_Oblique_Y0mm", "Coupe à y = 0 mm · vue de profil"),
        ("Section_ShortBranch_Z16mm", "Bifurcation · coupe à z = 16 mm"),
    )
    for i, (name, label) in enumerate(names):
        panel(page, sections / (name + ".png"),
              (66 + (i % 2)*967, 819 + (i//2)*488, 938, 466), label)
    ref = audit["audits"][0]
    opening = f"Épaisseur normale du filon principal dans l’échantillon numérique  {ref['normal_width_min_mm']:.2f}–{ref['normal_width_max_mm']:.2f} mm".replace(".",",")
    draw.text((78, 1826), opening, font=font(23), fill=SUBTLE)
    draw.text((78, 1862), "Coupes et tour réalisés à partir du volume GEO-081", font=font(19), fill=SUBTLE)
    page.save(folder / "RG03_Continuite.png", optimize=True)


def support(folder, inventory):
    page = Image.new("RGB", (2048, 655), PAPER)
    draw = title(page, "Appuis du banc GEO-081",
                 "Sections longitudinales sur les meshes importés · milieu du galet · hauteur amplifiée ×1,6")
    names = ("Oblique traversante", "Bifurcation courte", "Largeur variable")
    near, width, baseline = 100, 565, 526
    sx, sy = width / .108, (width / .108) * 1.6
    for i, placement in enumerate(inventory["laboratory_placements"]):
        left = near + i * 658

        def project(p):
            return (left + (.054 + p["x"]) * sx, baseline - p["y"] * sy)

        draw.text((left - 40, 181), "mm", fill=SUBTLE, font=font(16))
        for z in range(0, 41, 10):
            _, y = project({"x": 0, "y": z * .001})
            draw.line((left, y, left + width, y), fill=RULE, width=1)
            draw.text((left - 32, y - 10), str(z), fill=SUBTLE, font=font(16))
        floor = [project(p) for p in placement["support_bed_m"]]
        draw.polygon([*floor, (floor[-1][0], 550), (floor[0][0], 550)], fill="#eee7da")
        for segment in placement["support_profile_m"]:
            draw.line((project(segment["start"]), project(segment["end"])), fill="#4a6871", width=4)
        draw.line(floor, fill="#7e624c", width=4)
        draw.text((left, 575), names[i], fill=INK, font=font(23, True))
        burial = ("Enfouissement maximal %.2f mm" % (1000*placement["deepest_burial_m"])).replace(".",",")
        draw.text((left, 609), burial, fill=SUBTLE, font=font(18))
    page.save(folder / "RG13_SectionsAppui.png", optimize=True)


def lod_plate(folder):
    player = folder / "Player"
    page = Image.new("RGB", (1920, 772), PAPER)
    draw = title(page, "Filon aux trois LOD",
                 "Player HDRP · même cadre à 2,15 m · épaisseur nominale projetée de 1,88 px")
    bounds = (929, 511, 990, 564)
    for i, triangles in enumerate((1368, 400, 168)):
        file = player / f"RG35_Mip_LOD{i}.png"
        with Image.open(file) as raw:
            frame = raw.crop(bounds).resize((488, 424), Image.Resampling.NEAREST)
        left = 74 + i * 631
        page.paste(frame, (left + 35, 202))
        draw.rectangle((left + 34, 201, left + 523, 626), outline=RULE, width=2)
        draw.text((left + 36, 645), f"LOD{i} · {triangles:,} triangles".replace(",", " "),
                  fill=INK, font=font(24, True))
    draw.text((74, 710), "Même atlas et mêmes mips · agrandissement des pixels ×8",
              fill=SUBTLE, font=font(20))
    page.save(folder / "RG35_FilonLOD.png", optimize=True)


def studio_photometry(folder):
    y, x = np.ogrid[:1000, :1500]
    roi = ((x - 747) / 282)**2 + ((y - 453) / 137)**2 <= 1
    results = []
    for name in ("01_Studio_Dry", "10_Studio_Wet", "11_Raking_Dry", "12_Raking_Wet"):
        path = folder / "Studio" / (name + ".png")
        with Image.open(path) as im:
            data = np.asarray(im.convert("RGB"))[roi]
        luma = data @ np.array([.2126, .7152, .0722])
        results.append({
            "frame": path.name, "counts_rgb255": int((data.max(axis=-1) == 255).sum()),
            "p05_p50_p95_luma_srgb_8bit": [round(float(z), 2) for z in np.percentile(luma, (5, 50, 95))],
            "luma_max": round(float(luma.max()), 2),
        })
    payload = {"ellipse_pixel_center_xy": [747, 453], "ellipse_radius_px": [282, 137],
               "sample_count_per_frame": int(roi.sum()), "results": results}
    (folder / "Studio/Photometry.json").write_text(
        json.dumps(payload, indent=2) + "\\n", encoding="utf-8")
    print(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    root = parser.parse_args().root
    folder = root / "docs/art/geology/GEO-081"
    audit = json.loads((root / "ArtSource/Geology/GEO-081/VeinAudit.json").read_text(encoding="utf-8"))
    studio(folder)
    continuity(folder, audit)
    studio_photometry(folder)
    if (folder / "Player/RG35_Mip_LOD0.png").is_file():
        lod_plate(folder)
    evidence = folder / "UnityInventory.json"
    if evidence.is_file():
        support(folder, json.loads(evidence.read_text(encoding="utf-8")))


if __name__ == "__main__":
    main()
