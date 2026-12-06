"""Exfoliating sycamore bark with warped plate boundaries and separate tissue ages."""

import math

import numpy as np

from cembra_hd_bark import BarkPalette, bark_material, bole_relief
from larch_hd_bark import fracture, noise_hash, smooth, value_noise


PREFIX = "maple_bark"
SCARS = ((5.09, 1.54, .066, .118, .032), (2.36, 2.71, .052, .083, .022))
PALETTE = BarkPalette(
    "696456", ("454641", "646054", "848278", "a7a194"), ("55554b", "746f61", "969082"),
    ("64654d", "818170", "a5aa97"), ("302b25", "4b4134", "675648"), ("614838", "9c785c", "be9e79"),
    "393c32",
)


def plates(u, v, period, seed):
    """Return warped plate boundaries and a stable age value for each plate."""
    i, j = np.floor(u), np.floor(v)
    closest = np.full(u.shape, np.inf)
    second = closest.copy()
    age = np.zeros_like(u)
    offset = age.copy()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            x, y = i+dx, j+dy
            px = x + .08 + .84 * noise_hash(x % period, y, seed)
            py = y + .08 + .84 * noise_hash(x % period, y, seed+19)
            distance = (u-px)**2 + (v-py)**2
            use = distance < closest
            age[use] = noise_hash(x[use] % period, y[use], seed+63)
            offset[use] = v[use] - py[use]
            second = np.minimum(second, np.maximum(closest, distance))
            closest = np.minimum(closest, distance)
    return np.sqrt(second) - np.sqrt(closest), age, offset


def surface_fields(angle, height, maturity, seed):
    u = angle * (22/math.tau)
    v = height / .169
    rough = value_noise(3.0*u, 2.7*v, 66, seed+17)
    sweep = value_noise(9*u/22, v*.34, 9, seed+23)
    twist = value_noise(2*u, v*.46, 44, seed+49)
    a = u + (sweep-.5)*1.12 + (twist-.5)*.81 + (rough-.5)*.47
    b = v + (sweep-.5)*.81 + .24*np.sin(3*angle + .39*v) + (rough-.5)*.68
    edge, tile, lip = plates(a, b, 22, seed+5)
    torn = .22 + .78*smooth(.26, .76, value_noise(u*2, v*1.14, 44, seed+53))
    seams = (1-smooth(.019, .144+.065*rough, edge))*torn
    fresh = smooth(.72, .87, .83*tile+.17*twist)*smooth(.12, .70, sweep)
    intact = 1 - .86*fresh
    tilted = np.clip(lip, -.67, .67)
    curled = np.exp(-((edge-.115)/.101)**2)*smooth(.31, .75, twist)*smooth(-.06,.53, tilted)
    core = (.008 + .006*tile) * (.49+tilted*.19)
    strength = maturity**1.18
    primary = strength*(core*intact + .0068*curled*intact - .0158*seams - fresh*(.011+.008*tile))
    cracks = fracture(2.40*a+.19*rough, 2.4*b, 53, seed+77)
    small = (1-smooth(.026, .18, cracks))*smooth(.37,.84, rough)
    secondary = strength*(.0032*(rough-.45) - intact*(.0053*small + .0021*seams))
    gaps = np.maximum(.83*seams, .52*small) * strength * (1-.55*fresh)
    exposed = .68 * fresh * strength
    for theta, z, width, tall, depth in SCARS:
        slope = (height-z)/tall
        x = np.arctan2(np.sin(angle-theta), np.cos(angle-theta)) * .45 / width
        x += .23*slope + .12*np.sin(4.1*slope) + .29*(rough-.5)
        stretch = np.hypot(x, slope*(.91+.2*twist))
        socket = np.exp(-(stretch/.78)**4)
        shoulder = np.exp(-((stretch-1.08)/.25)**2)*(.54+.46*sweep)
        split = np.exp(-(x/.133)**2-((slope+.96)/.57)**2)
        primary = primary*(1-.79*socket) + depth*(-socket - .27*split + .34*shoulder)
        secondary *= 1-.64*socket
        gaps = np.maximum(gaps, socket*.83)
        exposed = np.maximum(exposed, (.32+.22*rough)*socket + .23*shoulder)
    return primary, secondary, gaps, exposed


def relief(obj, leader, neighbours, seed):
    return bole_relief(obj, leader, neighbours, seed, prefix=PREFIX, fields=surface_fields,
                      maturity_range=(3.05, 14.9))


def material():
    return bark_material(species="Acer pseudoplatanus", prefix=PREFIX, palette=PALETTE,
                         adjustable=True, smoother_inner=True)
