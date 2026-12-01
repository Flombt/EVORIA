"""Assemble the GEO-077 studio views and measured contact section into review plates.

python make_geo077_proofs.py REPOSITORY
Requires Pillow. All images are derived from the delivered Blender or geometry records.
"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


INK = "#263033"
SUBTLE = "#566366"
PAPER = "white"
RULE = "#d6dddb"
FONT_PATH = Path("C:/Windows/Fonts")


def font(size, bold=False):
    return ImageFont.truetype(str(FONT_PATH / ("seguisb.ttf" if bold else "segoeui.ttf")), size)


def studio_plate(folder):
    page = Image.new("RGB", (2048, 1774), PAPER)
    draw = ImageDraw.Draw(page)

    def panel(stem, x, y, w, h, label, crop=None):
        im = Image.open(folder / "Studio" / (stem + ".png")).convert("RGB")
        if crop:
            im = im.crop(crop)
        im.thumbnail((w, h - 40), Image.Resampling.LANCZOS)
        page.paste(im, (x + (w - im.width) // 2, y + (h - 40 - im.height) // 2))
        draw.text((x + 14, y + h - 36), label, font=font(24, True), fill=INK)

    draw.text((70, 47), "Petit galet siliceux", fill=INK, font=font(62, True))
    draw.text((74, 126), "GEO-077  ·  38 × 25 × 17 mm  ·  Quartz laiteux GEO-051",
              fill=SUBTLE, font=font(29))
    draw.line((72, 179, 1976, 179), width=2, fill=RULE)
    panel("01_Studio_Dry", 70, 194, 1100, 756, "Trois quarts · état sec")
    panel("02_Profile_Top", 1198, 194, 778, 373, "Dessus · axes a et b")
    panel("03_Profile_Front", 1198, 576, 778, 374, "Profil · axes a et c")
    draw.line((72, 973, 1976, 973), width=2, fill=RULE)
    for i, (filename, label) in enumerate((
        ("07_Macro_Ruler", "Macro au réglet (mm)"),
        ("09_Clay", "Argile grise"),
        ("10_Wireframe", "Maillage de jeu · 440 triangles"),
    )):
        panel(filename, 70 + 643 * i, 987, 620, 431, label)
    draw.line((72, 1441, 1976, 1441), width=2, fill=RULE)
    panel("08_Variants", 70, 1456, 1180, 268, "Variantes · même échelle de rendu", (20, 295, 1380, 660))
    draw.text((1273, 1510), "Subarrondi avec pan", fill=INK, font=font(26, True))
    draw.text((1273, 1551), "Trapu usé", fill=INK, font=font(26, True))
    draw.text((1273, 1592), "Quartzifère", fill=INK, font=font(26, True))
    draw.text((1273, 1650), "Sculptures et bakes originaux EVORIA", fill=SUBTLE, font=font(23))
    page.save(folder / "GEO077_Studio.png", optimize=True)


def section_plate(section_path, folder):
    data = json.loads(section_path.read_text(encoding="utf-8"))
    width, height = 1720, 486
    page = Image.new("RGB", (width, height), PAPER)
    draw = ImageDraw.Draw(page)
    draw.text((63, 26), "Coupe d’appui du banc GEO-077", fill=INK, font=font(36, True))
    label = f"{len(data['clasts'])} silhouettes coupées · plan à y = {1000 * data['section_y_m']:.1f} mm (Blender) · échelle verticale ×3"
    draw.text((66, 75), label, fill=SUBTLE, font=font(22))
    bed = data["bed_xz_m"]
    left, right, y_zero = 98, 1646, 307
    scale = (right - left) / .62

    def project(p):
        return (left + (.31 + p[0]) * scale, y_zero - p[1] * 3 * scale)

    for z in range(-10, 21, 5):
        _, y = project((0, z / 1000))
        draw.line((left, y, right, y), fill="#e0e5e2", width=1)
        draw.text((32, y - 10), f"{z:+d}", fill=SUBTLE, font=font(16))
    draw.text((31, 126), "z (mm)", fill=SUBTLE, font=font(17, True))
    positions = [project(p) for p in bed]
    draw.polygon([*positions, (right, 399), (left, 399)], fill="#eee7da")

    import bisect
    bed_x = [p[0] for p in bed]
    for clast in data["clasts"]:
        for a, b in clast["segments_xz_m"]:
            midpoint = (a[0] + b[0]) * .5
            z = (a[1] + b[1]) * .5
            index = min(len(bed_x) - 1, bisect.bisect_left(bed_x, midpoint))
            color = "#7f8e98" if z >= bed[index][1] else "#a58367"
            draw.line((project(a), project(b)), fill=color, width=3)
    draw.line(positions, fill="#453e32", width=3)

    x0, _ = project((0, 0))
    x100, _ = project((.1, 0))
    y = 429
    for px in (x0, x100):
        draw.line((px, y - 5, px, y + 5), fill=INK, width=2)
    draw.line((x0, y, x100, y), fill=INK, width=2)
    draw.text(((x0 + x100) / 2 - 30, y + 8), "100 mm", fill=INK, font=font(18))
    draw.text((105, 431), "Trace grise visible · trace brune enfouie · certains appuis sont hors du plan", fill=SUBTLE, font=font(18))
    page.save(folder / "RG13_SupportSection.png", optimize=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    root = parser.parse_args().root
    delivery = root / "docs/art/geology/GEO-077"
    studio_plate(delivery)
    section_plate(root / "ArtSource/Geology/GEO-077/SupportSection.json", delivery)


if __name__ == "__main__":
    main()
