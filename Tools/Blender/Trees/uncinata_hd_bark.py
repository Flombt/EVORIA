"""Short, interrupted scales and graphite-grey periderm for Pinus uncinata."""

import math

import numpy as np

from cembra_hd_bark import BarkPalette, bark_material, bole_relief
from larch_hd_bark import fracture, smooth, value_noise


PREFIX = "uncinata"
SCARS = ((5.30, 1.24, .034, .108, .027), (2.31, 1.86, .048, .057, .018))
PALETTE = BarkPalette(
    "544b43", ("383537", "524d47", "767472", "93948e"), ("39322d", "5a4640", "7c6559"),
    ("5e5c55", "84847d", "a7aaa0"), ("242020", "392d2b", "5b4840"), ("3c2b25", "644838", "8b6a51"),
    "2d2927",
)


def bark_fields(angle, height, maturity, seed):
    """Break axial furrows into short plates under smaller angular scales."""
    circumference = math.tau
    u = angle * 31 / circumference
    v = height / .095
    tissue = value_noise(u * 7 / 31, height * 2.8, 7, seed)
    pinch = value_noise(u, v * .48, 31, seed + 13)
    fray = value_noise(u * 3, v * 2.26, 93, seed + 17)
    run = angle * 18 / circumference
    bend = value_noise(run, height * 1.91, 18, seed + 33)
    wobble = value_noise(run * 3, height * 8.3, 54, seed + 40)
    drift = run + 1.60 * (bend - .5) + .47 * (wobble - .5)
    distance = drift - np.round(drift)
    segment = smooth(.18, .77, value_noise(run, height * 3.2, 18, seed + 63))
    crevice = (1 - smooth(.016, .12 + .075 * wobble, np.abs(distance))) * segment
    ledge = np.exp(-((distance + .19) / .145) ** 2) * segment

    lateral = u + 1.32 * (tissue - .5) + .96 * (pinch - .5) + .76 * (fray - .5)
    axial = v + 1.19 * (pinch - .5) + .34 * np.sin(angle * 5 + v * .64)
    plate_edge = fracture(lateral, axial, 31, seed + 24)
    continuity = .22 + .78 * smooth(.14, .80, value_noise(u * 2, v, 62, seed + 28))
    breaks = (1 - smooth(.021, .19 + .041 * tissue, plate_edge)) * continuity
    split = fracture(2.0 * lateral + .44 * fray, 2.9 * axial, 62, seed + 72)
    lamellae = (1 - smooth(.027, .27, split)) * (.17 + .83 * smooth(.24, .82, fray))
    ripple = value_noise(u * 5, v * 6.8 + .6 * pinch, 155, seed + 79)
    layers = (1 - smooth(.016, .24, np.abs(ripple - .48))) * smooth(.39, .87, pinch)
    strength = maturity * (.49 + .51 * smooth(.13, .85, tissue))
    primary = strength * (
        .013 * (pinch - .46) + .0098 * ledge - (.012 + .010 * pinch) * breaks
        - (.021 + .014 * tissue) * crevice
    )
    secondary = strength * (.0085 * (fray - .45) - .0100 * lamellae - .0032 * layers)
    fissure = np.maximum(.96 * crevice, np.maximum(.78 * breaks, .51 * lamellae))
    exposed = np.zeros_like(height)
    for theta, z, width, tall, depth in SCARS:
        axial_distance = (height - z) / tall
        side = np.arctan2(np.sin(angle - theta), np.cos(angle - theta)) * .24 / width
        side += .25 * axial_distance + .18 * np.sin(3.2 * axial_distance) + .16 * (fray - .5)
        edge = np.hypot(side, axial_distance)
        cavity = np.exp(-(edge / .77) ** 4) * (.78 + .22 * pinch)
        callus = np.exp(-((edge - 1.0) / .27) ** 2) * (.53 + .47 * tissue)
        tear = np.exp(-(side / .18) ** 2 - ((axial_distance + .95) / .66) ** 2)
        primary = primary * (1 - .61 * cavity) + depth * (-cavity + .39 * callus - .29 * tear)
        secondary *= 1 - .55 * cavity
        exposed = np.maximum(exposed, np.maximum(.80 * cavity, .45 * tear))
    return primary, secondary, fissure * (.28 + .72 * maturity), exposed


def apply_relief(obj, leader, neighbours, seed):
    return bole_relief(obj, leader, neighbours, seed, prefix=PREFIX, fields=bark_fields,
                      maturity_range=(1.34, 8.75))


def material():
    return bark_material(species="Pinus uncinata", prefix=PREFIX, palette=PALETTE, adjustable=True)
