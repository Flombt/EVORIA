"""Overlapping platelets and short broken seams of mature Norway spruce bark."""

import math

import numpy as np

from cembra_hd_bark import BarkPalette, bark_material, bole_relief
from larch_hd_bark import fracture, smooth, value_noise


PREFIX = "picea"
SCARS = ((5.13, 1.53, .030, .082, .015), (2.43, 2.25, .040, .059, .012))
PALETTE = BarkPalette(
    "665950", ("48352f", "68574f", "81766d", "a49d92"), ("3e352d", "665143", "8c7868"),
    ("645d52", "898879", "aeaca0"), ("31241e", "48352d", "705044"),
    ("594132", "81604a", "a98460"), "463629",
)


def bark_fields(angle, height, maturity, seed):
    rings = 63
    u = angle * rings / math.tau
    v = height / (.049 + .013 * maturity)
    weather = value_noise(angle * 13 / math.tau, height * 3.14, 13, seed)
    course = value_noise(u * 2 / 3, v * .55, 42, seed + 7)
    shiver = value_noise(u * 2, v * 2.12, rings * 2, seed + 13)
    along = u + 1.52 * (course - .5) + .58 * (shiver - .5) + .47 * np.sin(.69*v + 3*angle)
    across = v + 1.23 * (weather - .5) + .57 * (shiver - .5)
    rind = fracture(along, across, rings, seed + 42)
    breaks = (1 - smooth(.012, .18, rind)) * (.45 + .55 * course)
    sheet = smooth(.057, .32, rind)
    flake = fracture(1.7 * along + .37 * course + .3 * u, 2.62 * across, 126, seed + 54)
    lapping = (1 - smooth(.019, .19, flake)) * smooth(.22, .76, shiver)
    seam_phase = angle * 29 / math.tau + 1.5 * (weather - .5) + .56 * (course - .5)
    seam = 1 - smooth(.019, .20, np.abs(seam_phase - np.round(seam_phase)))
    seam *= smooth(.50, .79, value_noise(angle * 29 / math.tau, height * 5.2, 29, seed + 158))
    fibre = value_noise(4 * u, v * 4.7, rings * 4, seed + 194)
    rosettes = value_noise(3 * u, v * 2.5, rings * 3, seed + 321)
    strength = maturity * (.67 + .33 * weather)
    primary = strength * (
        .0054 * (course - .42) + .0034 * sheet * course - .0076 * breaks - .0103 * seam
    )
    secondary = strength * (.0037 * (fibre - .48) - .0045 * lapping)
    fissure = np.maximum(.84 * breaks, np.maximum(.89 * seam, .48 * lapping))
    exposed = .49 * smooth(.59, .87, rosettes) * smooth(.51, .85, weather) * maturity

    for theta, z, width, tall, depth in SCARS:
        axial = (height - z) / tall
        around = np.arctan2(np.sin(angle - theta), np.cos(angle - theta)) * .42 / width
        around += .33 * axial - .22 * np.sin(2.4 * axial) + .19 * (course - .5)
        edge = np.hypot(around, axial)
        scar = np.exp(-(edge / .77) ** 4) * (.79 + .21 * shiver)
        callus = np.exp(-((edge - 1.03) / .30) ** 2) * (.55 + .45 * course)
        split = np.exp(-(around / .16) ** 2 - ((axial + .95) / .49) ** 2)
        primary = primary * (1 - .63 * scar) + depth * (-scar + .49 * callus - .41 * split)
        secondary *= 1 - .71 * scar
        fissure = np.maximum(fissure * (1 - .82 * scar), .63 * split)
        exposed = np.maximum(exposed, np.maximum(.90 * scar, .54 * split))
    return primary, secondary, fissure * (.28 + .72 * maturity), exposed


def apply_relief(obj, leader, neighbours, seed):
    return bole_relief(obj, leader, neighbours, seed, prefix=PREFIX, fields=bark_fields,
                      maturity_range=(1.74, 14.8), tag_regions=True)


def material():
    return bark_material(species="Picea abies", prefix=PREFIX, palette=PALETTE, adjustable=True,
                         smoother_inner=True)
