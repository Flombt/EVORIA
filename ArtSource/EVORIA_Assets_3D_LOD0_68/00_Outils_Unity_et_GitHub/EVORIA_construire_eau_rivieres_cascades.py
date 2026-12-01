# -*- coding: utf-8 -*-
"""
EVORIA - Construction procedurale des ruisseaux, rivieres et cascades (assets 69 a 76)
=====================================================================================

Applique les consignes du depot Flombt/EVORIA :
  - .agents/skills/evoria-water-simulation (SKILL.md + references/stream-and-waterfall.md)
  - .agents/skills/evoria-advanced-fluid-engineering/references/river-hydrodynamics.md
    et waterfall-simulation.md
  - docs/FIRST_VALLEY_IDEAS.md (trois visages du ruisseau, cascade entendue avant d'etre vue)

Conventions (identiques au reste du pack) :
  - 1 unite Blender = 1 metre, Z vers le haut, aucune camera ni lumiere exportee
  - le courant va de +Y (amont) vers -Y (aval), comme tools/first-valley du depot
  - l'origine (0,0,0) est le centre de l'extremite AVAL du module, au niveau du haut de berge :
    on enchaine les modules en posant l'origine du suivant sur l'empty "raccord_amont" du precedent
  - section canonique aux deux extremites de chaque module : lit mouille de 3,0 m, profondeur
    max 0,30 m, eau 0,40 m sous le haut de berge, module large de 9 m
    -> debit de reference Q = 0,30 m3/s, A ~ 0,60 m2, U = Q/A = 0,5 m/s (exemple du depot)
  - UV des surfaces d'eau alignees sur l'ecoulement : U = metres en travers, V = metres vers l'aval
  - couches separees : <nom>_solide (collider), <nom>_eau et <nom>_ecume (sans collider)

Usage (depuis le dossier du pack) :
  blender -b --factory-startup --python 00_Outils_Unity_et_GitHub/EVORIA_construire_eau_rivieres_cascades.py -- --out 06_Eau_Rivieres_et_Cascades
Options : --assets 69,73   (sous-ensemble)   --no-render   (sans image de reference)
"""
import importlib.util
import json
import math
import os
import random
import struct
import sys
import wave

import bmesh
import bpy
from mathutils import Vector, noise

sys.dont_write_bytecode = True   # pas de __pycache__ dans les dossiers d'assets

G = 9.81
Q_REF = 0.30          # m3/s, exemple de river-hydrodynamics.md
ZW = -0.40            # niveau d'eau canonique sous le haut de berge
HW = 1.50             # demi-largeur mouillee canonique
DMAX = 0.30           # profondeur max canonique
B_MOD = 4.5           # demi-largeur d'un module

ASSETS = [
    ("69", "ruisseau_troncon_droit"),
    ("70", "ruisseau_troncon_courbe"),
    ("71", "ruisseau_rapide_galets"),
    ("72", "ruisseau_remous_bloc"),
    ("73", "cascade_haute_4m"),
    ("74", "cascade_en_gradins"),
    ("75", "bassin_calme_reception"),
    ("76", "section_ruisseau_cascade_bassin"),
]

# --------------------------------------------------------------------------------------------
# Materiaux (memes conventions de valeurs que le reste du pack ; eau et ecume : depot EVORIA)
# --------------------------------------------------------------------------------------------
MATERIALS = {
    # nom: (couleur, rugosite, alpha)
    "eau_ruisseau":        ((0.13, 0.31, 0.28), 0.16, 0.62),   # tools/first-valley : Water
    "eau_bassin_calme":    ((0.11, 0.27, 0.27), 0.06, 0.74),
    "eau_lame_cascade":    ((0.30, 0.45, 0.42), 0.12, 0.70),
    "ecume_lame_aeree":    ((0.80, 0.88, 0.86), 0.45, 0.88),
    "ecume_blanche":       ((0.77, 0.86, 0.81), 0.52, 0.82),   # tools/first-valley : Foam
    "roche_grise":         ((0.44, 0.43, 0.40), 0.86, 1.0),
    "roche_humide":        ((0.22, 0.22, 0.21), 0.28, 1.0),
    "galet_beige":         ((0.64, 0.58, 0.49), 0.52, 1.0),
    "galet_ardoise":       ((0.32, 0.34, 0.36), 0.48, 1.0),
    "galet_gris":          ((0.47, 0.47, 0.45), 0.55, 1.0),
    "gravier_lit":         ((0.42, 0.38, 0.31), 0.80, 1.0),
    "sable_lit":           ((0.55, 0.49, 0.38), 0.90, 1.0),
    "terre_berge":         ((0.33, 0.25, 0.17), 0.90, 1.0),
    "terre_berge_humide":  ((0.17, 0.13, 0.09), 0.50, 1.0),
    "sol_humus_berge":     ((0.24, 0.19, 0.13), 0.95, 1.0),
    "mousse_verte":        ((0.25, 0.39, 0.14), 0.95, 1.0),
    "jonc_vert":           ((0.30, 0.40, 0.15), 0.70, 1.0),
    "feuille_morte":       ((0.45, 0.26, 0.10), 0.75, 1.0),
}
PEBBLES = ("galet_beige", "galet_ardoise", "galet_gris")
MAT = {}


def make_materials():
    MAT.clear()
    for name, (col, rough, alpha) in MATERIALS.items():
        m = bpy.data.materials.new(name)
        if m.node_tree is None:
            m.use_nodes = True
        bsdf = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        bsdf.inputs["Base Color"].default_value = (col[0], col[1], col[2], 1.0)
        bsdf.inputs["Roughness"].default_value = rough
        bsdf.inputs["Alpha"].default_value = alpha
        if name.startswith("eau"):
            bsdf.inputs["IOR"].default_value = 1.333
        m.diffuse_color = (col[0], col[1], col[2], alpha)
        if alpha < 1.0:
            if hasattr(m, "surface_render_method"):
                m.surface_render_method = 'BLENDED'
            if hasattr(m, "blend_method"):
                try:
                    m.blend_method = 'BLEND'
                except Exception:
                    pass
        MAT[name] = m


# --------------------------------------------------------------------------------------------
# Outils numeriques
# --------------------------------------------------------------------------------------------
def sstep(e0, e1, x):
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0)))
    return t * t * (3.0 - 2.0 * t)


def frange(a, b, step):
    n = max(1, int(round(abs(b - a) / step)))
    return [a + (b - a) * i / n for i in range(n + 1)]


def n3(x, y, z):
    return noise.noise(Vector((x, y, z)))


def fbm(x, y, seed=0.0, octaves=3):
    amp, freq, total, norm = 1.0, 1.0, 0.0, 0.0
    for k in range(octaves):
        total += amp * n3(x * freq + 13.1 * k, y * freq - 7.7 * k, seed + 1.618 * k)
        norm += amp
        amp *= 0.5
        freq *= 2.03
    return total / norm


# --------------------------------------------------------------------------------------------
# Construction de maillages
# --------------------------------------------------------------------------------------------
class MB:
    """Accumulateur de geometrie (sommets, faces, materiaux par face, UV par sommet)."""

    def __init__(self, name):
        self.name = name
        self.v, self.uv, self.f, self.fm, self.sm, self.mats = [], [], [], [], [], []
        self.off = (0.0, 0.0, 0.0)

    def mi(self, m):
        if m not in self.mats:
            self.mats.append(m)
        return self.mats.index(m)

    def vert(self, x, y, z, u=0.0, v=0.0):
        ox, oy, oz = self.off
        self.v.append((x + ox, y + oy, z + oz))
        self.uv.append((u, v))
        return len(self.v) - 1

    def face(self, idx, mat, smooth=True):
        self.f.append(tuple(idx))
        self.fm.append(self.mi(mat))
        self.sm.append(bool(smooth))

    def tris(self):
        return sum(len(f) - 2 for f in self.f)

    def build(self, coll):
        if not self.f:
            return None
        used = sorted({i for f in self.f for i in f})
        remap = {old: new for new, old in enumerate(used)}
        verts = [self.v[i] for i in used]
        uvs = [self.uv[i] for i in used]
        faces = [tuple(remap[i] for i in f) for f in self.f]
        me = bpy.data.meshes.new(self.name + "_Mesh")
        me.from_pydata(verts, [], faces)
        for m in self.mats:
            me.materials.append(MAT[m])
        me.polygons.foreach_set("material_index", self.fm)
        me.polygons.foreach_set("use_smooth", self.sm)
        uvl = me.uv_layers.new(name="UVMap")
        loop_vi = [0] * len(me.loops)
        me.loops.foreach_get("vertex_index", loop_vi)
        flat = []
        for i in loop_vi:
            flat.extend(uvs[i])
        uvl.data.foreach_set("uv", flat)
        me.validate(clean_customdata=False)
        me.update()
        ob = bpy.data.objects.new(self.name, me)
        coll.objects.link(ob)
        return ob


def grid(mb, nr, nc, P, UV, M, keep=None, smooth=True):
    """Grille (nr x nc sommets). Ligne i = sens du courant, colonne j = +X a l'aval -> normales vers le haut."""
    ids = {}
    pos = {}

    def vid(i, j):
        k = (i, j)
        if k not in ids:
            p = P(i, j)
            u, v = UV(i, j)
            pos[k] = p
            ids[k] = mb.vert(p[0], p[1], p[2], u, v)
        return ids[k]

    for i in range(nr - 1):
        for j in range(nc - 1):
            if keep is not None and not keep(i, j):
                continue
            q = (vid(i, j), vid(i + 1, j), vid(i + 1, j + 1), vid(i, j + 1))
            corners = [pos[(i, j)], pos[(i + 1, j)], pos[(i + 1, j + 1)], pos[(i, j + 1)]]
            mb.face(q, M(i, j, corners), smooth)


def cut_classify(dst, src, planes, classify):
    """Decoupe la geometrie 'src' par des plans (ligne d'eau, bande humide, haut de berge) puis attribue les
    materiaux face par face : les limites sec / humide suivent exactement les courbes de niveau."""
    ox, oy, oz = src.off
    bm = bmesh.new()
    bverts = [bm.verts.new(v) for v in src.v]
    bm.verts.index_update()
    uvl = bm.loops.layers.uv.new("UVMap")
    for f in src.f:
        try:
            face = bm.faces.new([bverts[i] for i in f])
        except ValueError:
            continue
        for lp in face.loops:
            lp[uvl].uv = src.uv[lp.vert.index]
    for (co, no) in planes:
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-6, plane_co=Vector((co[0] + ox, co[1] + oy, co[2] + oz)),
                               plane_no=Vector(no))
    bm.verts.index_update()
    base = len(dst.v)
    for v in bm.verts:
        lps = v.link_loops
        dst.v.append(tuple(v.co))
        dst.uv.append(tuple(lps[0][uvl].uv) if lps else (0.0, 0.0))
    for f in bm.faces:
        c = f.calc_center_median()
        dst.face([base + v.index for v in f.verts], classify(c.x - ox, c.y - oy, c.z - oz), True)
    bm.free()


def flat_planes(zw, top):
    return [((0, 0, zw - 0.025), (0, 0, 1)), ((0, 0, zw + 0.07), (0, 0, 1)), ((0, 0, top - 0.06), (0, 0, 1))]


def quad_info(c):
    cx = sum(p[0] for p in c) / len(c)
    cy = sum(p[1] for p in c) / len(c)
    cz = sum(p[2] for p in c) / len(c)
    ax, ay, az = (c[2][0] - c[0][0], c[2][1] - c[0][1], c[2][2] - c[0][2])
    bx, by, bz = (c[3][0] - c[1][0], c[3][1] - c[1][1], c[3][2] - c[1][2])
    nx, ny, nz = ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx
    ln = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
    return (cx, cy, cz), (nx / ln, ny / ln, nz / ln)


_ICO = {}


def ico(sub):
    if sub not in _ICO:
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
        verts = [tuple(v.co) for v in bm.verts]
        faces = [tuple(v.index for v in f.verts) for f in bm.faces]
        bm.free()
        _ICO[sub] = (verts, faces)
    return _ICO[sub]


def add_rock(mb, cx, cy, cz, sx, sy, sz, yaw, sub, rough, seed, mat_fn, flat_bottom=True):
    verts, faces = ico(sub)
    c, s = math.cos(yaw), math.sin(yaw)
    out = []
    for (x, y, z) in verts:
        k = 1.0 + rough * n3(x * 1.6 + seed, y * 1.6, z * 1.6) + rough * 0.45 * n3(x * 3.9, y * 3.9 + seed, z * 3.9)
        px, py, pz = x * k * sx, y * k * sy, z * k * sz
        if flat_bottom and pz < -0.5 * sz:
            pz = -0.5 * sz + (pz + 0.5 * sz) * 0.3
        out.append((cx + px * c - py * s, cy + px * s + py * c, cz + pz))
    ids = [mb.vert(p[0], p[1], p[2], (p[0] + p[1]) * 0.7, p[2] * 0.7) for p in out]
    for f in faces:
        pts = [out[i] for i in f]
        a = [pts[1][k] - pts[0][k] for k in range(3)]
        b = [pts[2][k] - pts[0][k] for k in range(3)]
        nz = a[0] * b[1] - a[1] * b[0]
        ln = math.sqrt((a[1] * b[2] - a[2] * b[1]) ** 2 + (a[2] * b[0] - a[0] * b[2]) ** 2 + nz ** 2) or 1.0
        zc = sum(p[2] for p in pts) / 3.0
        mb.face([ids[i] for i in f], mat_fn(zc, nz / ln, pts), True)


def rock_mat_fn(zw, wet=0.18, moss=0.55, seed=0.0, always_wet=False):
    def f(zc, nz, pts):
        if always_wet or zc < zw + wet:
            return "roche_humide"
        if nz > moss and n3(pts[0][0] * 1.7 + seed, pts[0][1] * 1.7, zc * 1.7) > -0.25:
            return "mousse_verte"
        return "roche_grise"
    return f


def add_rushes(mb, x, y, z, rng, n=12, hmin=0.45, hmax=0.95):
    """Touffe de joncs (vegetation riveraine), lames doubles pour etre visibles des deux cotes."""
    for _ in range(n):
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(0, 0.13)
        bx, by = x + r * math.cos(a), y + r * math.sin(a)
        h = rng.uniform(hmin, hmax)
        lean = rng.uniform(0.04, 0.30) * h
        ld = a + rng.uniform(-0.6, 0.6)
        w = rng.uniform(0.007, 0.013)
        phi = rng.uniform(0, math.pi)
        wx, wy = math.cos(phi), math.sin(phi)
        nx, ny = -wy, wx
        pts = []
        for m in range(4):
            t = m / 3.0
            pts.append((bx + lean * t * t * math.cos(ld), by + lean * t * t * math.sin(ld), z - 0.05 + h * t, w * (1 - 0.85 * t)))
        for side in (1, -1):
            off = 0.002 * side
            Lv, Rv = [], []
            for (px, py, pz, ww) in pts:
                Lv.append(mb.vert(px - wx * ww + nx * off, py - wy * ww + ny * off, pz, 0.0, pz - z))
                Rv.append(mb.vert(px + wx * ww + nx * off, py + wy * ww + ny * off, pz, 1.0, pz - z))
            for m in range(3):
                q = (Lv[m], Rv[m], Rv[m + 1], Lv[m + 1])
                if side == 1:
                    q = q[::-1]
                mb.face(q, "jonc_vert", smooth=False)


def add_leaf(mb, x, y, z, rng):
    yaw = rng.uniform(0, 2 * math.pi)
    ln = rng.uniform(0.05, 0.09)
    wd = ln * 0.55
    c, s = math.cos(yaw), math.sin(yaw)
    loc = [(-ln / 2, 0.0, 0.004), (0.0, -wd / 2, 0.0), (ln / 2, 0.0, 0.006), (0.0, wd / 2, 0.0)]
    ids = [mb.vert(x + px * c - py * s, y + px * s + py * c, z + pz, px / ln + 0.5, py / wd + 0.5) for (px, py, pz) in loc]
    mb.face(ids, "feuille_morte", smooth=False)


def ribbon(mb, pts, widths, zs, mat="ecume_blanche", breakup=0.0, seed=0.0, v0=0.0):
    """Bande d'ecume posee sur l'eau (normale vers le haut)."""
    n = len(pts)
    if n < 2:
        return
    Lv, Rv = [], []
    acc = v0
    for k in range(n):
        x, y = pts[k]
        if k == 0:
            dx, dy = pts[1][0] - x, pts[1][1] - y
        elif k == n - 1:
            dx, dy = x - pts[k - 1][0], y - pts[k - 1][1]
        else:
            dx, dy = pts[k + 1][0] - pts[k - 1][0], pts[k + 1][1] - pts[k - 1][1]
        ln = math.hypot(dx, dy) or 1e-9
        dx, dy = dx / ln, dy / ln
        nx, ny = -dy, dx
        w = widths[k] * 0.5
        if k > 0:
            acc += math.hypot(x - pts[k - 1][0], y - pts[k - 1][1])
        Lv.append(mb.vert(x + nx * w, y + ny * w, zs[k], 0.0, acc))
        Rv.append(mb.vert(x - nx * w, y - ny * w, zs[k], 1.0, acc))
    thr = (breakup - 0.5) * 0.8
    for k in range(n - 1):
        if breakup > 0 and n3(k * 0.45 + seed, seed * 0.37, 0.5) < thr:
            continue
        mb.face((Lv[k], Rv[k], Rv[k + 1], Lv[k + 1]), mat)


def foam_patch(mb, cx, cy, rx, ry, zf, rings=None, segs=None, seed=0.0, lace=0.5, bulge=0.0, mat="ecume_blanche",
               lift=0.012, cell=0.09, freq=4.5):
    """Plaque d'ecume en dentelle : trous fins de plus en plus nombreux vers le bord, bombee au pied de chute."""
    ids = {}
    R = max(rx, ry)
    rings = rings or max(3, int(R / cell))
    segs = segs or max(12, int(2 * math.pi * R / cell))

    def vid(k, a):
        a %= segs
        key = (k, a) if k > 0 else (0, 0)
        if key not in ids:
            r = k / rings
            ang = 2 * math.pi * a / segs
            wob = 1.0 + 0.18 * n3(math.cos(ang) * 1.5 + seed, math.sin(ang) * 1.5, seed) * r
            x = cx + rx * r * wob * math.cos(ang)
            y = cy + ry * r * wob * math.sin(ang)
            z = zf(x, y) + lift + bulge * (1 - r * r) * (0.75 + 0.25 * n3(x * 1.5 + seed, y * 1.5, 2.0))
            ids[key] = mb.vert(x, y, z, x, y)
        return ids[key]

    for k in range(rings):
        for a in range(segs):
            r = (k + 0.5) / rings
            ang = 2 * math.pi * (a + 0.5) / segs
            px = cx + rx * r * math.cos(ang)
            py = cy + ry * r * math.sin(ang)
            nval = n3(px * freq + seed, py * freq, seed + 0.7)
            if nval < -0.6 + 1.1 * lace * r ** 1.6:
                continue
            if k == 0:
                mb.face((vid(0, 0), vid(1, a), vid(1, a + 1)), mat)
            else:
                mb.face((vid(k, a), vid(k + 1, a), vid(k + 1, a + 1), vid(k, a + 1)), mat)


# --------------------------------------------------------------------------------------------
# Lame de cascade : trajectoire balistique (waterfall-simulation.md)
# --------------------------------------------------------------------------------------------
def build_sheet(mb, p0, z_top, vel2, b0, z_end, spread=0.4, Q=Q_REF, t_range=None, J=18, K=36,
                v_start=0.0, mat_clear="eau_lame_cascade", mat_aer="ecume_lame_aeree", aer_from=0.30,
                seed=0.0, th_min=0.022, edge_noise=0.10, ripple=1.0, q_share=1.0):
    """Coque fermee sur les cotes (avant + arriere + flancs) qui suit y(t) = y0 - g t^2 / 2.
    Epaisseur moyenne Q/(b U) (waterfall-simulation.md), bornee par th_min pour la lisibilite."""
    vh = math.hypot(vel2[0], vel2[1])
    Dx, Dy = vel2[0] / vh, vel2[1] / vh
    Wx, Wy = -Dy, Dx
    th0 = max(th_min, Q * q_share / (b0 * vh))
    zc0 = z_top - th0 / 2.0
    t_imp = math.sqrt(max(1e-6, 2.0 * (zc0 - z_end) / G))
    ta, tb = (0.0, t_imp) if t_range is None else t_range
    # echantillonnage uniforme en longueur d'arc
    ts = [ta + (tb - ta) * i / 400.0 for i in range(401)]
    arc = [0.0]
    for i in range(1, len(ts)):
        t0, t1 = ts[i - 1], ts[i]
        arc.append(arc[-1] + math.hypot(vh * (t1 - t0), 0.5 * G * (t1 * t1 - t0 * t0)))
    total = arc[-1]
    rows = []
    for k in range(K + 1):
        target = total * k / K
        idx = 1
        while idx < len(arc) - 1 and arc[idx] < target:
            idx += 1
        f = (target - arc[idx - 1]) / max(1e-9, arc[idx] - arc[idx - 1])
        rows.append((ts[idx - 1] + (ts[idx] - ts[idx - 1]) * f, target))
    front, back = [], []
    for (t, a) in rows:
        h = vh * t
        cxp = p0[0] + Dx * h
        cyp = p0[1] + Dy * h
        czp = zc0 - 0.5 * G * t * t
        U = math.hypot(vh, G * t)
        b = b0 + spread * t
        th = max(th_min, Q * q_share / (b * U))
        # normale "avant" : vers le haut au rebord, vers l'aval en bas de chute
        nlen = math.hypot(G * t, vh)
        Nx, Ny, Nz = Dx * G * t / nlen, Dy * G * t / nlen, vh / nlen
        hl = b * 0.5 * (1.0 + edge_noise * n3(t * 3.1 + seed, 1.3, seed))
        hr = b * 0.5 * (1.0 + edge_noise * n3(t * 3.1 + seed, -2.9, seed))
        fr, bk = [], []
        for j in range(J + 1):
            w = -hl + (hl + hr) * j / J
            rip = ripple * (0.010 * n3(w * 5.0 + seed, a * 0.7, seed + 3.0) + 0.005 * math.sin(w * 19.0 + seed)) * sstep(0.0, 0.4, a)
            px = cxp + Wx * w + Nx * rip
            py = cyp + Wy * w + Ny * rip
            pz = czp + Nz * rip
            u, v = w + b * 0.5, v_start + a
            fr.append(mb.vert(px + Nx * th / 2, py + Ny * th / 2, pz + Nz * th / 2, u, v))
            bk.append(mb.vert(px - Nx * th / 2, py - Ny * th / 2, pz - Nz * th / 2, u, v))
        front.append(fr)
        back.append(bk)
    # aeration en stries verticales (dans le sens de la chute) qui s'elargissent vers le pied
    col_n = [0.5 + 0.9 * n3(j * 0.55 + seed, 0.3, seed + 5.0) for j in range(J)]
    for k in range(K):
        aer = (rows[k][1] + rows[k + 1][1]) * 0.5 / max(total, 1e-6)
        frac = sstep(aer_from - 0.25, aer_from + 0.5, aer)
        for j in range(J):
            mat = mat_aer if col_n[j] + 0.08 * n3(j * 0.6 + seed, k * 0.9, seed + 6.0) < frac else mat_clear
            mb.face((front[k][j], front[k + 1][j], front[k + 1][j + 1], front[k][j + 1]), mat)
            mb.face((back[k][j], back[k][j + 1], back[k + 1][j + 1], back[k + 1][j]), mat)
        mat = mat_aer if frac > 0.5 else mat_clear
        mb.face((front[k][0], back[k][0], back[k + 1][0], front[k + 1][0]), mat)
        mb.face((front[k][J], front[k + 1][J], back[k + 1][J], back[k][J]), mat)
    hi = vh * t_imp
    return {"t_imp": t_imp, "impact": (p0[0] + Dx * hi, p0[1] + Dy * hi), "th0": th0,
            "v_imp": G * t_imp, "dist": hi, "length": total}


# --------------------------------------------------------------------------------------------
# Troncon de cours d'eau en coordonnees (s, d) : s = abscisse curviligne (0 = amont), d = lateral
# --------------------------------------------------------------------------------------------
class Channel:
    def __init__(self, L, R=None, B=B_MOD, seed=0.0):
        self.L, self.R, self.B, self.seed = L, R, B, float(seed)

    def frame(self, s):
        u = self.L - s
        if self.R is None:
            return (0.0, u), (0.0, 1.0), (1.0, 0.0)
        a = u / self.R
        return ((self.R * (1 - math.cos(a)), self.R * math.sin(a)), (math.sin(a), math.cos(a)), (math.cos(a), -math.sin(a)))

    def xy(self, s, d):
        p, _t, n = self.frame(s)
        return p[0] + d * n[0], p[1] + d * n[1]

    # profil hydraulique (canonique par defaut)
    def zw(self, s):
        return ZW

    def bank_top(self, s):
        return 0.0

    def hw(self, s, side):
        return HW

    def dmax(self, s):
        return DMAX

    def asym(self, s):
        return 0.0

    def bank_w(self, s, side):
        return 0.9

    def fade(self, s):
        return sstep(0.0, 0.9, s) * sstep(0.0, 0.9, self.L - s)

    def water_z(self, s, d):
        return self.zw(s)

    def hw_eff(self, s, side):
        return self.hw(s, side) + 0.22 * self.fade(s) * fbm(s * 0.35, side * 3.1, self.seed + 1.3, 3)

    def ground(self, s, d):
        zw, top, f, sd = self.zw(s), self.bank_top(s), self.fade(s), self.seed
        side = 1 if d >= 0 else -1
        hw = self.hw_eff(s, side)
        a = abs(d)
        if a <= hw:
            t = a / hw
            depth = self.dmax(s) * (1 - t * t) ** 0.85 * (1 - self.asym(s) * d / hw)
            return zw - depth + 0.025 * f * (1 - t ** 4) * fbm(s * 2.5, d * 2.5, sd + 2.1, 3)
        bw = self.bank_w(s, side)
        q = sstep(hw, hw + bw, a)
        z = zw + (top - zw) * q
        z += f * 0.07 * fbm(s * 0.8, d * 0.8, sd + 3.3, 3) * sstep(hw, hw + 0.3, a)
        z += f * 0.05 * fbm(s * 0.3, d * 0.3, sd + 4.4, 2) * sstep(hw + bw * 0.5, hw + bw, a)
        return z

    def ground_mat(self, s, d, z):
        """Zones calees sur les courbes de niveau de la berge (limites nettes le long du courant)."""
        zr = z - self.zw(s)
        top_r = self.bank_top(s) - self.zw(s)
        sd = self.seed
        side = 1 if d >= 0 else -1
        hw = self.hw_eff(s, side)
        a = abs(d)
        if zr < -0.025:
            return "gravier_lit" if a / hw < 0.55 + 0.15 * fbm(s * 0.4, side * 2.0, sd + 7.0, 2) else "sable_lit"
        if zr < 0.07:
            return "terre_berge_humide"
        if zr < top_r - 0.06:
            return "terre_berge"
        band = 0.8 + 0.35 * fbm(s * 0.2, side * 2.0, sd + 9.0, 2)
        return "mousse_verte" if a < hw + self.bank_w(s, side) + band else "sol_humus_berge"

    def sd(self, x, y):
        """Inverse de xy() : coordonnees (s, d) d'un point du plan."""
        if self.R is None:
            return self.L - y, x
        a = math.atan2(y, self.R - x)
        return self.L - self.R * a, self.R - math.hypot(x - self.R, y)

    def cut_planes(self):
        return flat_planes(self.zw(0.0), self.bank_top(0.0))

    def build_ground(self, mb, rows, step_d=0.125):
        cols = frange(-self.B, self.B, step_d)

        def P(i, j):
            x, y = self.xy(rows[i], cols[j])
            return x, y, self.ground(rows[i], cols[j])

        tmp = MB("tmp")
        tmp.off = mb.off
        grid(tmp, len(rows), len(cols), P, lambda i, j: (cols[j] + self.B, rows[i]), lambda i, j, c: "terre_berge")
        cut_classify(mb, tmp, self.cut_planes(), lambda x, y, z: self.ground_mat(*self.sd(x, y), z))

    def build_water(self, mb, rows, mat="eau_ruisseau", step_d=0.12, half=2.6, zf=None, mat_fn=None):
        zf = zf or self.water_z
        cols = frange(-half, half, step_d)
        gcache = {}

        def g(i, j):
            if (i, j) not in gcache:
                gcache[(i, j)] = self.ground(rows[i], cols[j])
            return gcache[(i, j)]

        def keep(i, j):
            for (a, b) in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
                if g(a, b) < zf(rows[a], cols[b]) - 0.004:
                    return True
            return False

        def P(i, j):
            x, y = self.xy(rows[i], cols[j])
            return x, y, zf(rows[i], cols[j])

        M = (lambda i, j, c: mat) if mat_fn is None else mat_fn
        grid(mb, len(rows), len(cols), P, lambda i, j: (cols[j] + self.B, rows[i]), M, keep)

    def scatter(self, mb, rng, n, s_rng, d_fn, size_rng, embed=0.4, sub=1, mats=PEBBLES, flat=0.55):
        for _ in range(n):
            s = rng.uniform(*s_rng)
            d = d_fn(rng, s)
            sz = rng.uniform(*size_rng)
            x, y = self.xy(s, d)
            z0 = self.ground(s, d)
            sh = sz * rng.uniform(0.35, flat)
            cz = z0 + sh * (1 - 2 * embed)
            mat = rng.choice(mats)
            add_rock(mb, x, y, cz, sz * rng.uniform(0.8, 1.15), sz * rng.uniform(0.6, 0.95), sh,
                     rng.uniform(0, 2 * math.pi), sub, 0.12, rng.random() * 50, lambda zc, nz, p, m=mat: m)

    def stone(self, mb, rng, s, d, r, emerge, wet=0.2):
        """Bloc emergent : le sommet depasse l'eau de 'emerge' metres. Renvoie le rayon a la ligne d'eau."""
        x, y = self.xy(s, d)
        zw = self.zw(s)
        bottom = self.ground(s, d) - 0.06
        top = zw + emerge
        sh = (top - bottom) / 2.0
        cz = bottom + sh
        add_rock(mb, x, y, cz, r * rng.uniform(0.9, 1.1), r * rng.uniform(0.75, 0.95), sh,
                 rng.uniform(0, 2 * math.pi), 2, 0.16, rng.random() * 50, rock_mat_fn(zw, wet, seed=rng.random() * 9))
        zz = max(-0.95, min(0.95, (zw - cz) / sh))
        return r * math.sqrt(1 - zz * zz)

    def boulder(self, mb, rng, s, d, sx, sy, sz, sink=0.35, sub=3, wet=0.18):
        x, y = self.xy(s, d)
        z0 = self.ground(s, d)
        add_rock(mb, x, y, z0 + sz * (1 - 2 * sink), sx, sy, sz, rng.uniform(0, 2 * math.pi), sub, 0.2,
                 rng.random() * 50, rock_mat_fn(self.zw(s), wet, seed=rng.random() * 9))

    def rushes(self, mb, rng, s, d, n=12):
        x, y = self.xy(s, d)
        add_rushes(mb, x, y, self.ground(s, d), rng, n)

    def foam(self, mb, sd_pts, widths, breakup=0.0, seed=0.0, mat="ecume_blanche", lift=0.012):
        pts = [self.xy(s, d) for (s, d) in sd_pts]
        zs = [self.water_z(s, d) + lift for (s, d) in sd_pts]
        ribbon(mb, pts, widths, zs, mat, breakup, seed, sd_pts[0][0])

    def bank_foam(self, mb, side, s0, s1, seed, count=5):
        """Ecume piegee le long d'une rive : courts filets irreguliers + petites plaques ajourees."""
        rng = random.Random(int(seed * 101) + 7)
        for k in range(count):
            a = rng.uniform(s0, s1 - 0.6)
            b = min(s1, a + rng.uniform(0.4, 1.1))
            pts, w = [], []
            for s in frange(a, b, 0.08):
                d = side * (self.hw_eff(s, side) - 0.10 - 0.05 * fbm(s * 2.1, side, seed + k, 2))
                pts.append((s, d))
                w.append(0.008 + 0.022 * max(0.0, fbm(s * 3.0, side * 2.0, seed + 1.0 + k, 2) + 0.35))
            self.foam(mb, pts, w, breakup=0.55, seed=seed + 3 * k)
            if True:
                s = (a + b) / 2
                x, y = self.xy(s, side * (self.hw_eff(s, side) - 0.22))
                foam_patch(mb, x, y, 0.16, 0.24, lambda u, v, s=s: self.water_z(s, side * 1.3), rings=4, segs=14,
                           seed=seed + 11 * k, lace=0.75)

    def wake(self, mb, s0, d0, r, seed, length=1.2, spread=0.55):
        """Sillage en V a l'aval d'un bloc, eau blanche juste derriere, bourrelet d'etrave a l'amont."""
        for side in (-1, 1):
            pts, w = [], []
            for m in range(15):
                t = m / 14.0
                pts.append((s0 + r * 0.55 + t * length,
                            d0 + side * (r * 0.8 + t * (spread + 0.10 * fbm(t * 2.0, side, seed, 2)))))
                w.append((0.06 * (1 - t) + 0.012) * (0.6 + 0.4 * abs(n3(t * 7.0, side + seed, 1.0))))
            self.foam(mb, pts, w, breakup=0.4, seed=seed + side)
        x, y = self.xy(s0 + r + 0.25, d0)
        foam_patch(mb, x, y, r * 0.75, 0.32 + r * 0.5, lambda u, v: self.water_z(s0 + r + 0.25, d0), rings=4, segs=16,
                   seed=seed + 2, lace=0.7)
        pts = []
        for m in range(11):
            phi = math.radians(-70 + 140 * m / 10.0)
            pts.append((s0 - (r + 0.04) * math.cos(phi), d0 + (r + 0.04) * math.sin(phi)))
        self.foam(mb, pts, [0.035 + 0.02 * math.cos(math.radians(-70 + 14 * m)) for m in range(11)], breakup=0.2,
                  seed=seed + 3)


class Layers:
    """Les trois couches d'un asset + ses empties de placement."""

    def __init__(self, nom):
        self.nom = nom
        self.solide, self.eau, self.ecume = MB(nom + "_solide"), MB(nom + "_eau"), MB(nom + "_ecume")
        self.locs = []
        self.off = (0.0, 0.0, 0.0)
        self.sounds = []
        self.notes = {}

    def set_off(self, x, y, z):
        self.off = (x, y, z)
        for mb in (self.solide, self.eau, self.ecume):
            mb.off = self.off

    def loc(self, name, x, y, z, rz=0.0):
        self.locs.append([name, (x + self.off[0], y + self.off[1], z + self.off[2]), rz])


# --------------------------------------------------------------------------------------------
# 69 - troncon droit (8 m)
# --------------------------------------------------------------------------------------------
def build_69(L, seed=69):
    rng = random.Random(seed)

    class C(Channel):
        def asym(self, s):
            return 0.4 * math.sin(2 * math.pi * s / self.L)   # thalweg qui serpente doucement

    ch = C(8.0, seed=seed)
    ch.build_ground(L.solide, frange(0, ch.L, 0.125))
    ch.build_water(L.eau, frange(0, ch.L, 0.2))
    ch.scatter(L.solide, rng, 70, (0.15, 7.85), lambda r, s: r.uniform(-1.35, 1.35), (0.05, 0.13), embed=0.45)
    ch.scatter(L.solide, rng, 18, (0.3, 7.7), lambda r, s: r.choice((-1, 1)) * r.uniform(1.3, 2.0), (0.06, 0.16))
    ch.scatter(L.solide, rng, 6, (0.8, 7.2), lambda r, s: r.uniform(-1.0, 1.0), (0.16, 0.26), sub=2)
    for k, (s, d, r, em) in enumerate([(2.8, -0.55, 0.28, 0.16), (5.7, 0.65, 0.24, 0.12)]):
        rw = ch.stone(L.solide, rng, s, d, r, em)
        ch.wake(L.ecume, s, d, rw, seed + 10 * k)
    ch.bank_foam(L.ecume, 1, 0.4, 7.6, seed + 1)
    ch.bank_foam(L.ecume, -1, 0.4, 7.6, seed + 2)
    for (s, d) in [(1.2, 2.2), (3.9, -2.5), (5.0, 2.6), (6.9, -2.1), (2.4, -3.2)]:
        ch.rushes(L.solide, rng, s, d)
    ch.boulder(L.solide, rng, 6.2, -3.4, 0.7, 0.55, 0.45)
    L.loc("raccord_amont", *ch.xy(0, 0), ch.bank_top(0))
    L.loc("raccord_aval", *ch.xy(ch.L, 0), ch.bank_top(ch.L))
    L.notes = {"longueur_m": 8.0, "denivele_m": 0.0, "largeur_mouillee_m": 3.0}
    return ch


# --------------------------------------------------------------------------------------------
# 70 - troncon courbe 45 degres (rayon 8 m) : rive concave erodee, banc de gravier convexe
# --------------------------------------------------------------------------------------------
def build_70(L, seed=70):
    rng = random.Random(seed)
    R = 8.0

    class C(Channel):
        def sb(self, s):
            return math.sin(math.pi * s / self.L)

        def asym(self, s):
            return 0.55 * self.sb(s)          # thalweg vers la rive concave (d < 0)

        def hw(self, s, side):
            return HW - 0.35 * self.sb(s) if side > 0 else HW + 0.15 * self.sb(s)

        def bank_w(self, s, side):
            return 0.9 + 1.7 * self.sb(s) if side > 0 else 0.9 - 0.5 * self.sb(s)

        def dmax(self, s):
            return DMAX + 0.12 * self.sb(s)

        def ground_mat(self, s, d, z):
            zr = z - self.zw(s)
            if d > 0 and self.sb(s) > 0.25 and -0.03 <= zr < 0.16:
                return "gravier_lit"
            if d < 0 and self.sb(s) > 0.3 and 0.07 <= zr < self.bank_top(s) - self.zw(s) - 0.05:
                return "terre_berge"
            return Channel.ground_mat(self, s, d, z)

    ch = C(R * math.pi / 4.0, R=R, seed=seed)
    Lc = ch.L
    ch.build_ground(L.solide, frange(0, Lc, 0.125))
    ch.build_water(L.eau, frange(0, Lc, 0.16), half=2.9)
    ch.scatter(L.solide, rng, 60, (0.25 * Lc, 0.85 * Lc), lambda r, s: r.uniform(1.0, 2.6), (0.05, 0.15))
    ch.scatter(L.solide, rng, 45, (0.15, Lc - 0.15), lambda r, s: r.uniform(-1.45, 1.1), (0.05, 0.13), embed=0.45)
    ch.scatter(L.solide, rng, 5, (0.5, Lc - 0.5), lambda r, s: r.uniform(-1.2, 0.6), (0.16, 0.26), sub=2)
    ch.boulder(L.solide, rng, 0.5 * Lc, -1.75, 0.55, 0.45, 0.42, sink=0.45)
    # l'ecume se rassemble le long de la rive concave
    pts, w = [], []
    for s in frange(0.3, Lc - 0.3, 0.08):
        pts.append((s, -(ch.hw_eff(s, -1) - 0.16 - 0.05 * fbm(s * 2.0, 0.5, seed, 2))))
        w.append(0.02 + 0.04 * max(0.0, fbm(s * 2.5, 0.0, seed, 2) + 0.4))
    ch.foam(L.ecume, pts, w, breakup=0.35, seed=seed)
    ch.bank_foam(L.ecume, 1, 0.3, 0.35 * Lc, seed + 2)
    # contre-courant sur la rive convexe a l'aval du sommet de la courbe
    x, y = ch.xy(0.72 * Lc, 0.95)
    foam_patch(L.ecume, x, y, 0.5, 0.35, lambda a, b: ZW, rings=5, segs=20, seed=seed + 4, lace=0.7)
    for k in range(3):
        pts = []
        for m in range(10):
            phi = 2.0 * math.pi * m / 12.0 + k * 1.9
            rr = 0.25 + 0.06 * m
            pts.append((0.72 * Lc + rr * math.cos(phi), 0.95 + rr * math.sin(phi)))
        ch.foam(L.ecume, pts, [0.035] * len(pts), breakup=0.3, seed=seed + 7 + k)
    for (sf, d) in [(0.35, 2.9), (0.55, 3.4), (0.75, 2.8), (0.5, -2.7), (0.2, -3.0)]:
        ch.rushes(L.solide, rng, sf * Lc, d)
    a = Lc / R
    L.loc("raccord_amont", *ch.xy(0, 0), ch.bank_top(0), -a)
    L.loc("raccord_aval", *ch.xy(Lc, 0), ch.bank_top(Lc))
    L.notes = {"longueur_axe_m": round(Lc, 3), "rayon_m": R, "angle_deg": 45, "denivele_m": 0.0}
    return ch


# --------------------------------------------------------------------------------------------
# 71 - rapide sur galets (8 m, -0,50 m) : courant rapide et mince, vagues stationnaires
# --------------------------------------------------------------------------------------------
def build_71(L, seed=71):
    rng = random.Random(seed)

    class C(Channel):
        stones = []

        def zw(self, s):
            return 0.10 - 0.50 * s / self.L

        def bank_top(self, s):
            return self.zw(s) + 0.40

        def mid(self, s):
            return sstep(0.0, 1.6, s) * sstep(0.0, 1.6, self.L - s)

        def cut_planes(self):
            # plans inclines comme la ligne d'eau : z = -0,40 + 0,0625 y
            k = 0.5 / self.L
            return [((0, 0, ZW + o), (0, -k, 1)) for o in (-0.025, 0.07, 0.40 - 0.06)]

        def dmax(self, s):
            return DMAX - 0.14 * self.mid(s)

        def hw(self, s, side):
            return HW + 0.12 * self.mid(s)

        def water_z(self, s, d):
            z = self.zw(s) + 0.012 * fbm(s * 1.4, d * 1.4, self.seed + 6.0, 2) * self.mid(s)
            for (s0, d0, r) in self.stones:
                ds, dd = s - s0, d - d0
                if ds < 0:
                    z += 0.035 * math.exp(-(ds * ds + dd * dd) / (r * 1.3) ** 2)
                elif ds > r:
                    sig = 0.35 + 0.25 * (ds - r)
                    z += 0.03 * math.exp(-dd * dd / (sig * sig)) * math.exp(-(ds - r) / 1.4) * math.sin(2 * math.pi * (ds - r) / 0.55)
            return z

    ch = C(8.0, seed=seed)
    stones = []
    tries = 0
    while len(stones) < 13 and tries < 500:
        tries += 1
        s, d, r = rng.uniform(1.0, 7.0), rng.uniform(-1.25, 1.25), rng.uniform(0.14, 0.34)
        if all(math.hypot(s - a, d - b) > 0.75 for (a, b, _r) in stones):
            stones.append((s, d, r))
    ch.stones = stones
    ch.build_ground(L.solide, frange(0, ch.L, 0.125))
    ch.build_water(L.eau, frange(0, ch.L, 0.1), step_d=0.1)
    ch.scatter(L.solide, rng, 110, (0.15, 7.85), lambda r, s: r.uniform(-1.5, 1.5), (0.05, 0.14), embed=0.4)
    ch.scatter(L.solide, rng, 20, (0.3, 7.7), lambda r, s: r.choice((-1, 1)) * r.uniform(1.45, 2.0), (0.06, 0.16))
    for k, (s, d, r) in enumerate(stones):
        rw = ch.stone(L.solide, rng, s, d, r, rng.uniform(0.06, 0.16))
        ch.wake(L.ecume, s, d, rw, seed + 11 * k, length=0.8 + r * 1.5, spread=0.35)
    for k in range(3):
        d0 = rng.uniform(-1.1, 1.1)
        s0 = rng.uniform(0.5, 3.0)
        pts = [(s, d0 + 0.18 * math.sin(s * 0.9 + k)) for s in frange(s0, min(7.7, s0 + rng.uniform(2.0, 3.5)), 0.1)]
        ch.foam(L.ecume, pts, [0.015 + 0.025 * abs(n3(i * 0.3, k, seed)) for i in range(len(pts))], breakup=0.5,
                seed=seed + 50 + k)
    ch.bank_foam(L.ecume, 1, 0.4, 7.6, seed + 1)
    ch.bank_foam(L.ecume, -1, 0.4, 7.6, seed + 2)
    for (s, d) in [(1.5, -2.3), (4.4, 2.4), (6.6, -2.6)]:
        ch.rushes(L.solide, rng, s, d)
    ch.boulder(L.solide, rng, 3.2, 2.9, 0.55, 0.45, 0.35)
    L.loc("raccord_amont", *ch.xy(0, 0), ch.bank_top(0))
    L.loc("raccord_aval", *ch.xy(ch.L, 0), ch.bank_top(ch.L))
    L.notes = {"longueur_m": 8.0, "denivele_m": 0.5, "pente_pct": 6.25, "profondeur_max_m": 0.16,
               "blocs_emergents": len(stones)}
    return ch


# --------------------------------------------------------------------------------------------
# 72 - remous derriere un bloc (8 m) : bourrelet d'etrave, ligne de cisaillement, tourbillon
# --------------------------------------------------------------------------------------------
def build_72(L, seed=72):
    rng = random.Random(seed)
    s0, d0 = 3.0, 0.35
    sc, dc = 4.9, 0.55            # centre du remous

    class C(Channel):
        def gb(self, s):
            return math.exp(-((s - 3.8) / 1.6) ** 2) * self.fade(s)

        def hw(self, s, side):
            return HW + 0.45 * self.gb(s)

        def dmax(self, s):
            return DMAX + 0.15 * self.gb(s)

        def water_z(self, s, d):
            z = self.zw(s)
            z += 0.05 * math.exp(-(((s - (s0 - 0.75)) ** 2) / 0.25 + ((d - d0) ** 2) / 0.5))
            z -= 0.015 * math.exp(-(((s - sc) ** 2) / 0.8 + ((d - dc) ** 2) / 0.3))
            return z

    ch = C(8.0, seed=seed)
    ch.build_ground(L.solide, frange(0, ch.L, 0.125))
    ch.build_water(L.eau, frange(0, ch.L, 0.16), half=3.0)
    x, y = ch.xy(s0, d0)
    zb = ch.ground(s0, d0) - 0.10
    top = ZW + 0.60
    add_rock(L.solide, x, y, (zb + top) / 2, 0.62, 0.72, (top - zb) / 2, 0.35, 3, 0.2, 4.2,
             rock_mat_fn(ZW, 0.22, 0.5, seed=1.7))
    ch.scatter(L.solide, rng, 65, (0.15, 7.85), lambda r, s: r.uniform(-1.45, 1.45), (0.05, 0.13), embed=0.45)
    ch.scatter(L.solide, rng, 16, (0.3, 7.7), lambda r, s: r.choice((-1, 1)) * r.uniform(1.5, 2.2), (0.06, 0.16))
    # bourrelet d'etrave et collerette
    pts = []
    for m in range(11):
        phi = math.radians(-85 + 170 * m / 10.0)
        pts.append((s0 - 0.78 * math.cos(phi), d0 + 0.68 * math.sin(phi)))
    ch.foam(L.ecume, pts, [0.08] * len(pts), seed=seed)
    pts = [(s0 + 0.74 * math.cos(2 * math.pi * m / 20.0), d0 + 0.64 * math.sin(2 * math.pi * m / 20.0)) for m in range(21)]
    ch.foam(L.ecume, pts, [0.05] * len(pts), breakup=0.15, seed=seed + 1)
    # lignes de cisaillement depuis les flancs du bloc
    for side, dd in ((-1, d0 - 0.62), (1, d0 + 0.62)):
        pts, w = [], []
        for m in range(36):
            t = m / 35.0
            pts.append((s0 + 0.3 + t * 3.0, dd + side * 0.12 * math.sin(t * 3.0) - side * 0.15 * t
                        + 0.04 * fbm(t * 6.0, side, seed, 2)))
            w.append((0.05 * (1 - t) + 0.012) * (0.5 + 0.5 * abs(n3(t * 9.0, side, seed + 1.0))))
        ch.foam(L.ecume, pts, w, breakup=0.45, seed=seed + 3 + side)
    # remous : arcs d'ecume irreguliers qui tournent a contre-courant + ecume piegee au centre
    x, y = ch.xy(sc, dc)
    foam_patch(L.ecume, x, y, 0.45, 0.6, lambda a, b: ch.water_z(*ch.sd(a, b)), seed=seed + 19, lace=0.85)
    for k in range(4):
        pts, w = [], []
        a0 = k * 1.7
        span = rng.uniform(1.6, 2.6)
        r0 = rng.uniform(0.35, 0.85)
        for m in range(20):
            t = m / 19.0
            phi = -(a0 + span * t)
            rr = r0 * (1.0 + 0.15 * fbm(t * 3.0, k, seed + 20, 2))
            pts.append((sc + rr * math.cos(phi) * 1.25, dc + rr * math.sin(phi) * 0.8))
            w.append(0.012 + 0.03 * math.sin(math.pi * t) * (0.6 + 0.4 * abs(n3(t * 5.0, k, seed))))
        ch.foam(L.ecume, pts, w, breakup=0.4, seed=seed + 20 + k)
    # feuilles prises dans le remous (FIRST_VALLEY_IDEAS)
    for _ in range(12):
        a, rr = rng.uniform(0, 2 * math.pi), rng.uniform(0.1, 0.9)
        s, d = sc + rr * math.cos(a), dc + rr * math.sin(a) * 0.8
        add_leaf(L.ecume, *ch.xy(s, d), ch.water_z(s, d) + 0.008, rng)
    for _ in range(4):
        s, d = rng.uniform(0.5, 7.5), rng.uniform(-1.0, -0.2)
        add_leaf(L.ecume, *ch.xy(s, d), ch.water_z(s, d) + 0.008, rng)
    ch.bank_foam(L.ecume, -1, 0.4, 7.6, seed + 30)
    for (s, d) in [(1.0, 2.4), (6.8, 2.7), (5.5, -2.6), (2.2, -2.9)]:
        ch.rushes(L.solide, rng, s, d)
    L.loc("raccord_amont", *ch.xy(0, 0), ch.bank_top(0))
    L.loc("raccord_aval", *ch.xy(ch.L, 0), ch.bank_top(ch.L))
    L.notes = {"longueur_m": 8.0, "bloc_m": "1.3 x 1.5 x 1.1 (0.60 m hors d'eau)", "denivele_m": 0.0}
    return ch


# --------------------------------------------------------------------------------------------
# 73 - cascade haute (4 m) : rebord, lame balistique, cuvette d'impact, falaise en fer a cheval
# --------------------------------------------------------------------------------------------
def build_73(L, seed=73):
    rng = random.Random(seed)
    Y0 = 10.0                         # le rebord est a 10 m de l'extremite aval
    base_off = L.off
    L.set_off(base_off[0], base_off[1] + Y0, base_off[2])
    B = B_MOD
    ZP = ZW
    H_UP = 4.0

    def ycl(x):
        return -0.10 * x * x          # ligne de falaise en fer a cheval (y=0 au rebord)

    class Up(Channel):
        def zw(self, s):
            return H_UP + ZW - 0.10 * sstep(1.6, 4.0, s)        # abaissement vers le rebord

        def bank_top(self, s):
            return H_UP

        def hw(self, s, side):
            return HW - 0.65 * sstep(1.2, 4.0, s)               # encoche de 1,7 m au rebord

        def dmax(self, s):
            return DMAX - 0.1824 * sstep(1.2, 4.0, s)           # lame de 0,118 m sur le seuil

        def bank_w(self, s, side):
            return 0.9 - 0.3 * sstep(2.0, 4.0, s)

        def fade(self, s):
            # bruit nul a l'amont (raccord) et attenue au rebord (encoche = largeur de la lame)
            return sstep(0.0, 0.9, s) * (1.0 - 0.85 * sstep(2.4, 3.8, s))

        def frame(self, s):
            return (0.0, 4.0 - s), (0.0, 1.0), (1.0, 0.0)

    class Down(Channel):
        def fade(self, s):
            return sstep(0.0, 0.9, self.L - s)

    up = Up(100.0, seed=seed)
    dn = Down(14.0, seed=seed + 0.5)
    pool_c, pax, pay = -1.9, 2.9, 2.7

    def pool_e(x, y):
        return math.hypot(x / pax, (y - pool_c) / pay)

    def pool_z(x, y):
        e = pool_e(x, y)
        if e < 1.0:
            return ZP - 1.3 * (1 - e * e) ** 0.6 + 0.04 * fbm(x * 0.8, y * 0.8, seed + 31, 3) * (1 - e * e)
        if e < 1.4:
            return ZP + 0.4 * sstep(1.0, 1.4, e) + 0.05 * fbm(x * 0.9, y * 0.9, seed + 32, 3) * sstep(1.0, 1.15, e)
        return 0.05 * fbm(x * 0.35, y * 0.35, seed + 33, 2) * sstep(-10.0, -9.1, y)

    def hu(x, y):
        return up.ground(4.0 - y, x)

    def hd(x, y):
        return min(dn.ground(4.0 - y, x), pool_z(x, y))

    # lame : calcul anticipe pour connaitre le point d'impact
    v0 = 1.5
    b0 = 2.0 * up.hw(4.0, 1)
    z_lip = up.zw(4.0)
    th0 = Q_REF / (b0 * v0)
    t_imp = math.sqrt(2.0 * (z_lip - th0 / 2 - ZP) / G)
    y_imp = -v0 * t_imp

    cols = frange(-B, B, 0.125)
    NU, ND, K = 40, 72, 48

    def up_mat(x, y, z):
        s = 4.0 - y
        edge = y - ycl(x)
        zr = z - up.zw(s)
        if edge < 0.9 + 0.4 * fbm(x * 0.8, 0.3, seed + 3, 2):
            if abs(x) < 1.5 or zr < 0.15:
                return "roche_humide"
            return "mousse_verte" if fbm(x * 1.5, y * 1.5, seed + 5, 2) > 0.25 else "roche_grise"
        return up.ground_mat(s, x, z)

    def dn_mat(x, y, z):
        zr = z - ZP
        dimp = math.hypot(x, y - y_imp)
        if (ycl(x) - y) < 1.0 + 0.3 * fbm(x * 0.7, 0.0, seed + 6, 2) and zr > -0.6:
            if zr < 0.3 or dimp < 3.2:
                return "roche_humide"
            return "mousse_verte" if fbm(x * 1.4, y * 1.4, seed + 7, 2) > 0.3 else "roche_grise"
        if pool_e(x, y) < 1.0 and zr < -0.03:
            return "roche_humide" if (y > -1.2 or fbm(x, y, seed + 8, 2) > 0.3) else "gravier_lit"
        if dimp < 3.0 and zr < 0.6:
            return "terre_berge_humide"
        return dn.ground_mat(4.0 - y, x, z)

    # plateau amont (lignes etirees de y=4 jusqu'a la ligne de falaise)
    def Pu(i, j):
        x = cols[j]
        y = 4.0 + (ycl(x) - 4.0) * i / NU
        return x, y, hu(x, y)

    tmp = MB("tmp")
    tmp.off = L.solide.off
    grid(tmp, NU + 1, len(cols), Pu, lambda i, j: (cols[j] + B, 4.0 - Pu(i, j)[1]), lambda i, j, c: "terre_berge")
    cut_classify(L.solide, tmp, flat_planes(up.zw(0.0), H_UP), up_mat)

    # aval : cuvette et chenal de sortie
    def Pd(i, j):
        x = cols[j]
        y = ycl(x) + (-10.0 - ycl(x)) * i / ND
        return x, y, hd(x, y)

    tmp = MB("tmp")
    tmp.off = L.solide.off
    grid(tmp, ND + 1, len(cols), Pd, lambda i, j: (cols[j] + B, 4.0 - Pd(i, j)[1]), lambda i, j, c: "terre_berge")
    cut_classify(L.solide, tmp, flat_planes(ZP, 0.0), dn_mat)

    # falaise : du pied (aval) au sommet (amont), surplomb sous le rebord
    zb = [hd(x, ycl(x)) for x in cols]
    zt = [hu(x, ycl(x)) for x in cols]

    def disp(x, z, k):
        taper = sstep(0.0, 3.0, k) * sstep(0.0, 3.0, K - k)
        big = fbm(x * 0.55, z * 0.55, seed + 11, 3)
        fine = fbm(x * 2.0, z * 2.0, seed + 15, 3)
        strata = 0.09 * sstep(0.35, 0.65, (z * 1.4 + 0.4 * big) % 1.0)       # strates en corniches
        rough = 0.38 * big + 0.10 * fine + strata
        central = math.exp(-x * x / 2.0)
        rough = rough * (1 - central) + abs(rough) * central
        under = 0.55 * math.exp(-x * x / 2.2) * sstep(ZP - 0.3, 0.5, z) * (1 - sstep(2.3, 3.3, z))
        return taper * (rough + under)

    def Pc(i, j):
        k = K - i
        x = cols[j]
        z = zb[j] + (zt[j] - zb[j]) * k / K
        return x, ycl(x) + disp(x, z, k), z

    def cliff_mat(i, j, c):
        (cx, cy, cz), (nx, ny, nz) = quad_info(c)
        if (abs(cx) < 1.9 and cz > ZP) or cz < ZP + 0.3:
            return "roche_humide"
        if nz > 0.45 and fbm(cx * 1.3, cz * 1.3, seed + 14, 2) > -0.2:
            return "mousse_verte"
        return "roche_grise"

    grid(L.solide, K + 1, len(cols), Pc, lambda i, j: (cols[j] + B, Pc(i, j)[2]), cliff_mat)

    # eau amont
    srows = frange(0.0, 4.0, 0.1)
    wcols = frange(-2.1, 2.1, 0.1)

    def keep_up(i, j):
        for (a, b) in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
            if hu(wcols[b], 4.0 - srows[a]) < up.zw(srows[a]) - 0.004:
                return True
        return False

    grid(L.eau, len(srows), len(wcols), lambda i, j: (wcols[j], 4.0 - srows[i], up.zw(srows[i])),
         lambda i, j: (wcols[j] + B, srows[i]), lambda i, j, c: "eau_ruisseau", keep_up)

    # eau de la cuvette et du chenal aval (prolongee derriere la falaise, cachee dans la roche)
    NW = 80

    def Pw(i, j):
        x = cols[j]
        y0 = ycl(x) + 0.9
        return x, y0 + (-10.0 - y0) * i / NW, ZP

    def keep_dn(i, j):
        for (a, b) in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
            x, y, _z = Pw(a, b)
            if hd(x, y) < ZP - 0.004:
                return True
        return False

    grid(L.eau, NW + 1, len(cols), Pw, lambda i, j: (cols[j] + B, 4.0 - Pw(i, j)[1]),
         lambda i, j, c: "eau_ruisseau", keep_dn)

    # lame principale + filaments de fragmentation
    info = build_sheet(L.eau, (0.0, 0.0), z_lip, (0.0, -v0), b0, ZP - 0.05, spread=0.7, v_start=4.0, seed=seed,
                       J=24, K=40, edge_noise=0.16, aer_from=0.40)
    for k in range(6):
        side = -1 if k % 2 == 0 else 1
        x0 = side * (b0 / 2 - rng.uniform(0.0, 0.12))
        vx = side * rng.uniform(0.15, 0.45)
        t0 = rng.uniform(0.15, 0.45) * info["t_imp"]
        t1 = min(info["t_imp"] * 1.02, t0 + rng.uniform(0.25, 0.5) * info["t_imp"])
        # depart au bord de la lame a l'instant t0 : on simule la trajectoire complete depuis le rebord
        build_sheet(L.eau, (x0, 0.0), z_lip, (vx, -(v0 + rng.uniform(-0.2, 0.2))), rng.uniform(0.05, 0.13), ZP - 0.05,
                    spread=0.05, t_range=(t0, t1), J=2, K=10, mat_clear="ecume_lame_aeree", seed=seed + k, th_min=0.02,
                    edge_noise=0.0, ripple=0.0, q_share=0.02)

    # ecume : bouillonnement au pied, derive vers la sortie, remous lateraux, seuil
    foam_patch(L.ecume, 0.0, y_imp, 1.7, 1.35, lambda a, b: ZP, seed=seed, lace=0.45, bulge=0.12, cell=0.08)
    foam_patch(L.ecume, 0.0, y_imp - 1.5, 1.6, 1.1, lambda a, b: ZP, seed=seed + 1, lace=0.85, bulge=0.02)
    foam_patch(L.ecume, 0.1, -5.6, 1.0, 1.4, lambda a, b: ZP, seed=seed + 2, lace=0.95)
    for k in range(4):
        x0 = rng.uniform(-1.2, 1.2)
        y0 = y_imp - rng.uniform(1.0, 1.6)
        pts = [(x0 * (1 - m / 28.0 * 0.6) + 0.25 * math.sin(m * 0.35 + k), y0 - m * 0.22) for m in range(29)]
        pts = [p for p in pts if hd(p[0], p[1]) < ZP - 0.02]
        if len(pts) > 2:
            ribbon(L.ecume, pts, [(0.05 * (1 - m / len(pts)) + 0.012) * (0.5 + 0.5 * abs(n3(m * 0.4, k, seed)))
                                  for m in range(len(pts))], [ZP + 0.012] * len(pts), breakup=0.5, seed=seed + 40 + k)
    for side in (-1, 1):
        pts = []
        for m in range(20):
            phi = math.pi * (0.1 + 0.8 * m / 19.0)
            pts.append((side * (1.9 + 0.5 * math.cos(phi)), -1.4 - 0.7 * math.sin(phi)))
        pts = [p for p in pts if hd(p[0], p[1]) < ZP - 0.02]
        if len(pts) > 2:
            ribbon(L.ecume, pts, [0.02 + 0.02 * abs(n3(m * 0.5, side, seed)) for m in range(len(pts))],
                   [ZP + 0.012] * len(pts), breakup=0.45, seed=seed + 60 + side)
    for side in (-1, 1):
        pts = [(side * (up.hw(s, side) - 0.06), 4.0 - s) for s in frange(3.0, 3.98, 0.07)]
        ribbon(L.ecume, pts, [0.03] * len(pts), [up.zw(4.0 - p[1]) + 0.01 for p in pts], breakup=0.3, seed=seed + 70 + side)
    for k in range(2):
        x0 = -0.4 + 0.8 * k
        pts = [(x0 + 0.15 * math.sin(y * 0.8 + k), y) for y in frange(-6.0, -9.6, 0.12)]
        ribbon(L.ecume, pts, [0.015 + 0.02 * abs(n3(m * 0.3, k, seed)) for m in range(len(pts))], [ZP + 0.012] * len(pts),
               breakup=0.5, seed=seed + 80 + k)

    # blocs : eboulis au pied, bord de cuvette, flancs du rebord, chenal amont
    def rock_at(x, y, sx, sy, sz, sink, ground_fn, wet=0.2, always_wet=False, sub=3):
        z0 = ground_fn(x, y)
        add_rock(L.solide, x, y, z0 + sz * (1 - 2 * sink), sx, sy, sz, rng.uniform(0, 2 * math.pi), sub, 0.2,
                 rng.random() * 50, rock_mat_fn(ZP if ground_fn is hd else up.zw(4.0 - y), wet, seed=rng.random() * 9,
                                                always_wet=always_wet))

    for x in (-3.6, -2.7, 2.8, 3.7):
        rock_at(x, ycl(x) - rng.uniform(0.5, 1.0), rng.uniform(0.45, 0.8), rng.uniform(0.4, 0.7), rng.uniform(0.35, 0.6), 0.3, hd)
    for (x, y) in ((-2.7, -3.4), (2.5, -3.9), (-1.9, -4.7)):
        rock_at(x, y, rng.uniform(0.5, 0.75), rng.uniform(0.45, 0.6), 0.45, 0.45, hd, wet=0.3)
    for (x, y) in ((-1.3, 0.35), (1.4, 0.5)):
        rock_at(x, y, 0.55, 0.5, 0.4, 0.4, hu, always_wet=True)
    rw = up.stone(L.solide, rng, 1.6, 0.5, 0.22, 0.06)
    s_st, d_st = 1.6, 0.5
    pts = []
    for m in range(17):
        phi = 2 * math.pi * m / 16.0
        pts.append((d_st + (rw + 0.02) * math.sin(phi), 4.0 - (s_st + (rw + 0.02) * math.cos(phi))))
    ribbon(L.ecume, pts, [0.045] * len(pts), [up.zw(s_st) + 0.012] * len(pts), breakup=0.2, seed=seed + 90)

    # galets
    def pebbles(n, region, ground_fn, size=(0.05, 0.14)):
        for _ in range(n):
            x, y = region()
            sz = rng.uniform(*size)
            sh = sz * rng.uniform(0.35, 0.55)
            z0 = ground_fn(x, y)
            mat = rng.choice(PEBBLES)
            add_rock(L.solide, x, y, z0 + sh * 0.2, sz, sz * rng.uniform(0.6, 0.95), sh, rng.uniform(0, 6.28), 1, 0.12,
                     rng.random() * 50, lambda zc, nz, p, m=mat: m)

    pebbles(40, lambda: (rng.uniform(-1.3, 1.3), rng.uniform(0.8, 3.8)), hu)
    pebbles(45, lambda: (rng.uniform(-1.4, 1.4), rng.uniform(-9.7, -4.6)), hd)

    def rim():
        a = rng.uniform(0, 2 * math.pi)
        e = rng.uniform(0.95, 1.15)
        return pax * e * math.cos(a), pool_c + pay * e * math.sin(a)

    pebbles(30, lambda: next(p for p in iter(rim, None) if p[1] < ycl(p[0]) - 0.3), hd, (0.06, 0.18))
    for (x, y) in ((-2.6, -7.5), (2.7, -6.2), (-2.9, -8.8), (2.5, -9.2)):
        add_rushes(L.solide, x, y, hd(x, y), rng)
    for (x, y) in ((-2.4, 2.8), (2.6, 3.3), (-3.3, 1.2)):
        add_rushes(L.solide, x, y, hu(x, y), rng)

    L.loc("raccord_amont", 0.0, 4.0, H_UP)
    L.loc("raccord_aval", 0.0, -10.0, 0.0)
    L.loc("emetteur_brume_pied", 0.0, y_imp, ZP + 0.6)
    L.loc("emetteur_embruns_impact", 0.0, y_imp, ZP)
    L.loc("source_son_cascade", 0.0, y_imp - 0.3, ZP + 0.4)
    L.set_off(*base_off)
    L.sounds.append(("son_pied_cascade.wav", "chute"))
    L.notes = {"hauteur_chute_m": round(z_lip - ZP, 2), "vitesse_rebord_m_s": v0, "largeur_lame_m": round(b0, 2),
               "epaisseur_lame_rebord_m": round(info["th0"], 3), "temps_chute_s": round(info["t_imp"], 2),
               "impact_depuis_rebord_m": round(info["dist"], 2), "vitesse_verticale_impact_m_s": round(info["v_imp"], 1),
               "longueur_module_m": 14.0, "denivele_m": 4.0}
    return None


# --------------------------------------------------------------------------------------------
# 74 - cascade en gradins (3 marches de 0,50 m sur 8 m)
# --------------------------------------------------------------------------------------------
def build_74(L, seed=74):
    rng = random.Random(seed)
    steps = [2.0, 4.0, 6.0]
    levels = [1.10, 0.60, 0.10, -0.40]
    v0, btot = 1.2, 2.3
    th0 = Q_REF / (btot * v0)
    sill = 0.04 + th0

    class C(Channel):
        def seg(self, s):
            return sum(1 for sk in steps if s > sk + 1e-6)

        def zw(self, s):
            k = self.seg(s)
            z = levels[k]
            if k < len(steps):
                z -= 0.04 * sstep(steps[k] - 0.6, steps[k], s)
            return z

        def bank_top(self, s):
            return 1.5 - 0.5 * sum(sstep(sk - 0.45, sk + 0.45, s) for sk in steps)

        def cut_planes(self):
            # un jeu de plans par bief (niveau d'eau propre a chaque marche)
            return [((0, 0, lv + o), (0, 0, 1)) for lv in levels for o in (-0.025, 0.07)]

        def dmax(self, s):
            d0 = 0.25 + 0.05 * (1 - sstep(0.0, 0.9, s) * sstep(0.0, 0.9, self.L - s))
            k = self.seg(s)
            if k < len(steps):
                d0 = d0 - (d0 - sill + 0.04) * sstep(steps[k] - 0.7, steps[k], s)
            if k > 0:
                sk = steps[k - 1]
                d0 = d0 + (0.45 - d0) * (1 - sstep(sk + 0.5, sk + 1.5, s))
            return d0

        def ground_mat(self, s, d, z):
            zr = z - self.zw(s)
            if any(-0.65 < s - sk < 0.6 for sk in steps) and abs(d) < 3.0:
                if zr < 0.25:
                    return "roche_humide"
                return "mousse_verte" if fbm(s * 1.4, d * 1.4, self.seed + 3, 2) > 0.3 else "roche_grise"
            return Channel.ground_mat(self, s, d, z)

    ch = C(8.0, seed=seed)
    rows = frange(0, ch.L, 0.125)
    for sk in steps:
        rows += [sk + 0.04, sk + 0.08]
    rows = sorted(set(round(r, 5) for r in rows))
    ch.build_ground(L.solide, rows)
    bounds = [0.0] + steps + [ch.L]
    for k in range(4):
        r = [s for s in frange(bounds[k], bounds[k + 1], 0.12)]
        if k > 0:
            r = sorted(set(r + [bounds[k] + 0.04]))
        lev = levels[k]
        zf = (lambda s, d, lev=lev, end=bounds[k + 1], last=(k == 3):
              lev - (0.0 if last else 0.04 * sstep(end - 0.6, end, s)))
        ch.build_water(L.eau, r, step_d=0.1, zf=zf)
    tongues = {2.0: [(-1.15, 0.95)], 4.0: [(-1.2, -0.2), (0.25, 1.15)], 6.0: [(-0.9, 1.2)]}
    impacts = []
    for k, sk in enumerate(steps):
        z_top = levels[k] - 0.04
        for (da, db) in tongues[sk]:
            b = db - da
            info = build_sheet(L.eau, ch.xy(sk, (da + db) / 2), z_top, (0.0, -v0), b, levels[k + 1] - 0.04,
                               spread=0.25, J=10, K=14, v_start=sk, seed=seed + k * 3 + da, q_share=b / btot,
                               aer_from=0.45)
            impacts.append((sk, (da + db) / 2, b, info))
        # seuil rocheux de part et d'autre des langues
        gaps = [-1.45] + [t for pair in tongues[sk] for t in pair] + [1.45]
        for m in range(0, len(gaps) - 1, 2):
            a0, a1 = gaps[m], gaps[m + 1]
            if a1 - a0 > 0.15 or m in (0, len(gaps) - 2):
                d = (a0 + a1) / 2 if m not in (0, len(gaps) - 2) else (a0 - 0.15 if m == 0 else a1 + 0.15)
                ch.boulder(L.solide, rng, sk - 0.05, d, rng.uniform(0.3, 0.45), rng.uniform(0.3, 0.4), 0.32, sink=0.35, sub=2, wet=0.4)
    for k, (sk, dc, b, info) in enumerate(impacts):
        x, y = info["impact"]
        lev = levels[steps.index(sk) + 1]
        foam_patch(L.ecume, x, y - 0.15, b / 2 + 0.05, 0.32, lambda a, c, lev=lev: lev, seed=seed + k, lace=0.7,
                   bulge=0.05, cell=0.08)
        for m in range(2):
            d0 = dc + rng.uniform(-b / 2, b / 2)
            pts = [(s, d0 + 0.1 * math.sin(s * 2.0 + m)) for s in frange(sk + 0.9, min(ch.L - 0.1, sk + 1.9), 0.06)]
            ch.foam(L.ecume, pts, [0.012 + 0.02 * abs(n3(i * 0.4, m, seed)) for i in range(len(pts))], breakup=0.5,
                    seed=seed + 30 + 3 * k + m)
    ch.scatter(L.solide, rng, 60, (0.15, 7.85), lambda r, s: r.uniform(-1.4, 1.4), (0.05, 0.13), embed=0.45)
    for (s, d) in [(1.0, 2.6), (3.1, -2.4), (5.0, 2.5), (7.2, -2.6)]:
        ch.rushes(L.solide, rng, s, d)
    for (s, d) in [(2.1, 2.3), (4.1, -2.2), (6.1, 2.4)]:
        ch.boulder(L.solide, rng, s, d, 0.5, 0.45, 0.45)
    L.loc("raccord_amont", *ch.xy(0, 0), ch.bank_top(0))
    L.loc("raccord_aval", *ch.xy(ch.L, 0), ch.bank_top(ch.L))
    for k, (sk, dc, b, info) in enumerate(impacts):
        step = steps.index(sk)
        lev = levels[step + 1]
        n_t = len(tongues[sk])
        suffix = "" if n_t == 1 else "ab"[sum(1 for (s2, _d, _b, _i) in impacts[:k] if s2 == sk)]
        L.loc("emetteur_embruns_marche_%d%s" % (step + 1, suffix), info["impact"][0], info["impact"][1], lev)
    L.loc("source_son_cascade", *ch.xy(4.4, 0.0), levels[2] + 0.4)
    L.sounds.append(("son_cascade_gradins.wav", "gradins"))
    L.notes = {"longueur_m": 8.0, "marches": 3, "hauteur_marche_m": 0.5, "denivele_m": 1.5,
               "vitesse_seuil_m_s": v0, "temps_chute_s": round(impacts[0][3]["t_imp"], 2)}
    return ch


# --------------------------------------------------------------------------------------------
# 75 - bassin calme de reception (16 m) : arrivee, bassin elliptique 8,4 x 10 m, sortie
# --------------------------------------------------------------------------------------------
def build_75(L, seed=75):
    rng = random.Random(seed)
    Lm, cy, ax, ay = 16.0, 8.0, 4.2, 5.0
    ch = Channel(Lm, seed=seed)

    def ez(x, y):
        a = math.atan2((y - cy) / ay, x / ax)
        return math.hypot(x / ax, (y - cy) / ay) * (1 + 0.05 * fbm(math.cos(a) * 1.3, math.sin(a) * 1.3, seed + 21, 3))

    def bz(x, y):
        e = ez(x, y)
        if e < 1.0:
            return ZW - 1.4 * (1 - e * e) ** 0.55 + 0.04 * fbm(x * 0.6, y * 0.6, seed + 22, 3) * (1 - e * e)
        if e < 1.3:
            return ZW + 0.40 * sstep(1.0, 1.3, e) + 0.06 * fbm(x * 0.8, y * 0.8, seed + 23, 3) * sstep(1.0, 1.15, e)
        return 0.05 * fbm(x * 0.35, y * 0.35, seed + 24, 2) * sstep(0.0, 0.9, y) * sstep(0.0, 0.9, Lm - y)

    def h(x, y):
        return min(ch.ground(Lm - y, x), bz(x, y))

    def mat(x, y, z):
        zr = z - ZW
        e = ez(x, y)
        if e < 1.0 and zr < -0.55:
            return "sable_lit"                     # sediments fins au fond du bassin calme
        if e < 1.05 and zr < -0.025:
            return "gravier_lit"
        if e < 1.4 and zr < 0.07:
            return "terre_berge_humide"
        return ch.ground_mat(Lm - y, x, z)

    cols = frange(-6.0, 6.0, 0.125)
    rws = frange(Lm, 0.0, 0.15)
    tmp = MB("tmp")
    tmp.off = L.solide.off
    grid(tmp, len(rws), len(cols), lambda i, j: (cols[j], rws[i], h(cols[j], rws[i])),
         lambda i, j: (cols[j] + B_MOD, Lm - rws[i]), lambda i, j, c: "terre_berge")
    cut_classify(L.solide, tmp, flat_planes(ZW, 0.0) + [((0, 0, ZW - 0.55), (0, 0, 1))], mat)
    wc = frange(-5.0, 5.0, 0.2)
    wr = frange(Lm, 0.0, 0.2)

    def keep(i, j):
        return any(h(wc[b], wr[a]) < ZW - 0.004 for (a, b) in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)))

    grid(L.eau, len(wr), len(wc), lambda i, j: (wc[j], wr[i], ZW), lambda i, j: (wc[j] + B_MOD, Lm - wr[i]),
         lambda i, j, c: "eau_bassin_calme" if ez(*quad_info(c)[0][:2]) < 1.08 else "eau_ruisseau", keep)
    # ecume : jet d'arrivee qui s'evase, plaque a l'embouchure, ligne d'ecume poussee contre la rive
    foam_patch(L.ecume, 0.0, 12.6, 1.1, 0.7, lambda a, b: ZW, seed=seed, lace=0.7, bulge=0.02)
    foam_patch(L.ecume, 0.3, 11.0, 1.3, 0.9, lambda a, b: ZW, seed=seed + 5, lace=1.0)
    for k in range(3):
        x0 = rng.uniform(-0.8, 0.8)
        pts = [(x0 * (1 + 0.18 * m) + 0.12 * math.sin(m * 0.4 + k), 13.0 - 0.18 * m) for m in range(24)]
        ribbon(L.ecume, pts, [(0.05 * (1 - m / 24.0) + 0.012) * (0.5 + 0.5 * abs(n3(m * 0.4, k, seed))) for m in range(24)],
               [ZW + 0.012] * 24, breakup=0.5, seed=seed + 10 + k)
    # ecume poussee contre la rive sous le vent : petites plaques ajourees
    for k, ang in enumerate((205, 228, 251, 274, 297)):
        a = math.radians(ang + rng.uniform(-6, 6))
        e = 0.9
        foam_patch(L.ecume, ax * e * math.cos(a), cy + ay * e * math.sin(a), rng.uniform(0.2, 0.35), rng.uniform(0.15, 0.25),
                   lambda u, v: ZW, seed=seed + 30 + k, lace=0.8)
    for k in range(2):
        pts = [(-0.4 + 0.8 * k + 0.1 * math.sin(y), y) for y in frange(2.6, 0.3, 0.1)]
        ribbon(L.ecume, pts, [0.012 + 0.02 * abs(n3(m * 0.4, k, seed)) for m in range(len(pts))], [ZW + 0.012] * len(pts),
               breakup=0.5, seed=seed + 40 + k)
    for _ in range(14):
        a, e = rng.uniform(0, 2 * math.pi), rng.uniform(0.1, 0.85)
        add_leaf(L.ecume, ax * e * math.cos(a), cy + ay * e * math.sin(a), ZW + 0.008, rng)
    # roches du pourtour, galets du delta d'arrivee, joncs
    for ang in (25, 70, 115, 160, 215, 330):
        a = math.radians(ang)
        e = rng.uniform(1.0, 1.12)
        x, y = ax * e * math.cos(a), cy + ay * e * math.sin(a)
        sz = rng.uniform(0.35, 0.6)
        add_rock(L.solide, x, y, h(x, y) + sz * 0.3, sz * 1.3, sz * 1.0, sz, rng.uniform(0, 6.28), 3, 0.2,
                 rng.random() * 50, rock_mat_fn(ZW, 0.25, seed=rng.random() * 9))
    for (x, y) in ((-3.1, 5.2), (3.4, 9.9)):
        add_rock(L.solide, x, y, ZW - 0.1, 0.45, 0.38, 0.32, rng.uniform(0, 6.28), 3, 0.2, rng.random() * 50,
                 rock_mat_fn(ZW, 0.2, seed=rng.random() * 9))

    def pebble_at(x, y, size=(0.05, 0.14)):
        sz = rng.uniform(*size)
        sh = sz * rng.uniform(0.35, 0.55)
        m = rng.choice(PEBBLES)
        add_rock(L.solide, x, y, h(x, y) + sh * 0.2, sz, sz * rng.uniform(0.6, 0.95), sh, rng.uniform(0, 6.28), 1, 0.12,
                 rng.random() * 50, lambda zc, nz, p, m=m: m)

    for _ in range(50):
        pebble_at(rng.uniform(-1.8, 1.8) * rng.random() ** 0.5, rng.uniform(10.6, 15.6))
    for _ in range(40):
        a = rng.uniform(0, 2 * math.pi)
        e = rng.uniform(0.96, 1.14)
        pebble_at(ax * e * math.cos(a), cy + ay * e * math.sin(a), (0.06, 0.18))
    for _ in range(25):
        pebble_at(rng.uniform(-1.3, 1.3), rng.uniform(0.2, 2.8))
    for ang in (10, 45, 95, 140, 185, 235, 300, 345, 160):
        a = math.radians(ang + rng.uniform(-8, 8))
        e = rng.uniform(1.13, 1.22)
        x, y = ax * e * math.cos(a), cy + ay * e * math.sin(a)
        add_rushes(L.solide, x, y, h(x, y), rng, n=14, hmin=0.5, hmax=1.05)
    L.loc("raccord_amont", 0.0, Lm, 0.0)
    L.loc("raccord_aval", 0.0, 0.0, 0.0)
    L.notes = {"longueur_m": 16.0, "bassin_m": "8.4 x 10.0", "profondeur_max_m": 1.4, "denivele_m": 0.0}
    return None


# --------------------------------------------------------------------------------------------
# 76 - section complete ruisseau -> cascade 4 m -> bassin (34 m) : assemblage de 69 + 73 + 75
# --------------------------------------------------------------------------------------------
def build_76(L, seed=76):
    L.set_off(0.0, 0.0, 0.0)
    build_75(L)
    L.locs = [l for l in L.locs if l[0] != "raccord_amont"]
    L.set_off(0.0, 16.0, 0.0)
    build_73(L)
    L.locs = [l for l in L.locs if l[0] not in ("raccord_amont", "raccord_aval") or l[1][1] < 1e-6]
    L.set_off(0.0, 30.0, 4.0)
    build_69(L)
    L.locs = [l for l in L.locs if not (l[0] == "raccord_aval" and l[1][1] > 1e-6)]
    L.set_off(0.0, 0.0, 0.0)
    L.notes = {"longueur_m": 38.0, "denivele_m": 4.0, "composition": "69 (amont, +4 m) + 73 + 75"}
    return None


BUILDERS = {"69": build_69, "70": build_70, "71": build_71, "72": build_72,
            "73": build_73, "74": build_74, "75": build_75, "76": build_76}
CAMERA = {"69": (0.62, -0.62, 0.48), "70": (0.75, -0.45, 0.5), "71": (0.6, -0.65, 0.45), "72": (0.55, -0.7, 0.45),
          "73": (0.42, -0.82, 0.38), "74": (0.55, -0.7, 0.42), "75": (0.55, -0.62, 0.55), "76": (0.62, -0.55, 0.52)}


# --------------------------------------------------------------------------------------------
# Son au pied de chute (stream-and-waterfall.md : source principale au pied) - boucle de 16 s
# --------------------------------------------------------------------------------------------
def write_wav(path, kind, seconds=16, rate=44100, peak=0.5, seed=7):
    import numpy as np
    rng = np.random.default_rng(seed)
    n = seconds * rate
    f = np.fft.rfftfreq(n, 1.0 / rate)
    if kind == "chute":
        mag = (1.0 / np.power(f + 30.0, 0.85)) / (1 + (f / 3500.0) ** 4) * (1 - 1 / (1 + (f / 40.0) ** 4))
        mag += 0.35 * np.exp(-(np.log((f + 1.0) / 420.0) ** 2) / 0.6) / np.power(f + 30.0, 0.5)
        n_bub, fb = 220, (250.0, 1400.0)
    else:
        mag = (1.0 / np.power(f + 80.0, 0.6)) / (1 + (f / 6500.0) ** 4) * (1 - 1 / (1 + (f / 90.0) ** 4))
        mag += 0.25 * np.exp(-(np.log((f + 1.0) / 1500.0) ** 2) / 0.5) / np.power(f + 80.0, 0.4)
        n_bub, fb = 420, (500.0, 2600.0)
    spec = mag * np.exp(1j * rng.uniform(0, 2 * np.pi, len(f)))
    spec[0] = 0
    x = np.fft.irfft(spec, n=n)                     # synthese circulaire : boucle sans raccord
    t = np.arange(n) / rate
    x *= 1 + 0.10 * np.sin(2 * np.pi * t * 3 / seconds) + 0.05 * np.sin(2 * np.pi * t * 7 / seconds + 1.3)
    rms = float(np.sqrt(np.mean(x * x)))
    for _ in range(n_bub):                          # bulles (glouglous) qui montent en frequence
        t0 = rng.uniform(0, seconds)
        f0 = rng.uniform(*fb)
        dur = rng.uniform(0.015, 0.06)
        m = int(dur * rate * 4)
        tt = np.arange(m) / rate
        bub = np.sin(2 * np.pi * (f0 * tt + 0.5 * f0 * 1.8 * tt * tt / (dur * 4))) * np.exp(-tt / dur)
        idx = (int(t0 * rate) + np.arange(m)) % n
        x[idx] += rms * rng.uniform(0.8, 2.5) * bub
    x = x / np.max(np.abs(x)) * peak
    pcm = (x * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm.tobytes())


# --------------------------------------------------------------------------------------------
# Script individuel creer_<nom>_blend.py (meme interface que le reste du pack)
# --------------------------------------------------------------------------------------------
CREER_TEMPLATE = r'''# -*- coding: utf-8 -*-
"""
Script Blender individuel pour creer __NOM__.blend (avec LOD0 / LOD1 / LOD2 automatiques pour Unity)
Asset __NUM__ - categorie 06_Eau_Rivieres_et_Cascades
Compatible Blender 4.2 / 4.5 / 5.x (macOS, Windows, Linux)

Contrairement aux autres assets du pack, les couches restent separees pour Unity :
  __NOM___solide_LOD0/1/2 : lit, berges, roches, galets et vegetation (recoit le MeshCollider)
  __NOM___eau             : surfaces d'eau et lames de cascade (sans collider)
                            UV alignees sur le courant : U = metres en travers, V = metres vers l'aval
  __NOM___ecume           : ecume, sillages et feuilles flottantes (sans collider)
  raccord_amont / raccord_aval (+ emetteurs pour les cascades) : empties de placement
Le .glb source est genere par 00_Outils_Unity_et_GitHub/EVORIA_construire_eau_rivieres_cascades.py
"""
import os
import bpy
import bmesh

ASSET_NAME = "__NOM__"
LOD_RATIOS = (("LOD1", 0.45), ("LOD2", 0.18))


def _set_bsdf(bsdf, names, val):
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = val
            return


def _bump(mat, bsdf, scale, detail, strength, distance=None, stretch=None):
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    tex = nodes.new('ShaderNodeTexCoord')
    mapping = nodes.new('ShaderNodeMapping')
    noise = nodes.new('ShaderNodeTexNoise')
    bump = nodes.new('ShaderNodeBump')
    links.new(tex.outputs['UV'] if stretch else tex.outputs['Object'], mapping.inputs['Vector'])
    if stretch:
        mapping.inputs['Scale'].default_value = stretch
    links.new(mapping.outputs['Vector'], noise.inputs['Vector'])
    noise.inputs['Scale'].default_value = scale
    noise.inputs['Detail'].default_value = detail
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    bump.inputs['Strength'].default_value = strength
    if distance is not None and 'Distance' in bump.inputs:
        bump.inputs['Distance'].default_value = distance
    links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])


def enrich_materials():
    for mat in bpy.data.materials:
        if not mat.node_tree:
            continue
        bsdf = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not bsdf:
            continue
        name = mat.name.lower()
        if name.startswith('eau'):
            # Reglages Water du depot EVORIA (tools/first-valley) : bump 0.23 / 0.018, coat 0.45, IOR 1.333.
            # Bruit etire le long de V (sens du courant).
            _bump(mat, bsdf, 32.0, 4.0, 0.23, 0.018, (1.0, 0.35, 1.0))
            _set_bsdf(bsdf, ['IOR'], 1.333)
            _set_bsdf(bsdf, ['Transmission Weight', 'Transmission'], 0.85)
            _set_bsdf(bsdf, ['Coat Weight', 'Clearcoat'], 0.45)
        elif name.startswith('ecume'):
            _bump(mat, bsdf, 60.0, 6.0, 0.25)
        elif any(k in name for k in ('roche', 'galet', 'gravier')):
            _bump(mat, bsdf, 14.0, 12.0, 0.42)
        elif any(k in name for k in ('mousse', 'terre', 'sol', 'sable')):
            _bump(mat, bsdf, 45.0, 10.0, 0.48)
        else:
            _bump(mat, bsdf, 22.0, 4.0, 0.12)


def _activate(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def _decimate_keep_borders(obj, ratio):
    """Decimation qui protege les bords ouverts : les modules restent raccordables en LOD1/LOD2."""
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    border = set()
    for e in bm.edges:
        if e.is_boundary:
            border.add(e.verts[0].index)
            border.add(e.verts[1].index)
    bm.free()
    vg = obj.vertex_groups.new(name="EVORIA_bords_proteges")
    inner = [i for i in range(len(me.vertices)) if i not in border]
    if inner:
        vg.add(inner, 1.0, 'REPLACE')
    if border:
        vg.add(sorted(border), 0.0, 'REPLACE')
    _activate(obj)
    if getattr(me, "has_custom_normals", False):
        try:
            bpy.ops.mesh.customdata_custom_splitnormals_clear()
        except Exception:
            pass
    mod = obj.modifiers.new(name="DecimateLOD", type='DECIMATE')
    mod.ratio = ratio
    mod.vertex_group = vg.name
    bpy.ops.object.modifier_apply(modifier=mod.name)
    left = obj.vertex_groups.get("EVORIA_bords_proteges")
    if left is not None:
        obj.vertex_groups.remove(left)


def build_blend(folder_dir=None, export_fbx_flag=True, generate_lods=True):
    if folder_dir is None:
        folder_dir = os.path.dirname(os.path.abspath(__file__))
    glb_path = os.path.join(folder_dir, f"{ASSET_NAME}.glb")
    blend_path = os.path.join(folder_dir, f"{ASSET_NAME}.blend")
    fbx_path = os.path.join(folder_dir, f"{ASSET_NAME}.fbx")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = 'METRIC'
    bpy.context.scene.unit_settings.scale_length = 1.0

    try:
        bpy.ops.import_scene.gltf(filepath=glb_path, merge_vertices=True)
    except TypeError:
        bpy.ops.import_scene.gltf(filepath=glb_path)

    for o in list(bpy.context.scene.objects):
        if o.parent is not None:
            mw = o.matrix_world.copy()
            o.parent = None
            o.matrix_world = mw
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in meshes:
        o.select_set(True)
    if meshes:
        bpy.context.view_layer.objects.active = meshes[0]
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    enrich_materials()

    solide = bpy.data.objects.get(ASSET_NAME + "_solide")
    if solide is not None and generate_lods and len(solide.data.polygons) >= 3000:
        solide.name = f"{ASSET_NAME}_solide_LOD0"
        for suffix, ratio in LOD_RATIOS:
            dup = solide.copy()
            dup.data = solide.data.copy()
            dup.name = f"{ASSET_NAME}_solide_{suffix}"
            bpy.context.collection.objects.link(dup)
            _decimate_keep_borders(dup, ratio)
    for o in bpy.context.scene.objects:
        if o.type == 'MESH':
            o.data.name = o.name + "_Mesh"

    if export_fbx_flag:
        bpy.ops.export_scene.fbx(
            filepath=fbx_path,
            use_selection=False,
            apply_scale_options='FBX_SCALE_ALL',
            axis_forward='-Z',
            axis_up='Y',
            bake_space_transform=True,
            path_mode='AUTO'
        )

    bpy.ops.wm.save_as_mainfile(filepath=blend_path, compress=True)
    print(f"[EVORIA OK] {blend_path}")


if __name__ == "__main__":
    build_blend()
'''


# --------------------------------------------------------------------------------------------
# Export, image de reference, statistiques
# --------------------------------------------------------------------------------------------
def patch_glb(path, generator="EVORIA Blender/Unity 3D Pipeline"):
    with open(path, 'rb') as fh:
        data = fh.read()
    magic, ver, _length = struct.unpack_from('<III', data, 0)
    jlen, jtype = struct.unpack_from('<II', data, 12)
    js = json.loads(data[20:20 + jlen].decode('utf-8'))
    rest = data[20 + jlen:]
    js.setdefault('asset', {})['generator'] = generator
    for m in js.get('materials', []):
        bcf = m.get('pbrMetallicRoughness', {}).get('baseColorFactor')
        if bcf and len(bcf) == 4 and bcf[3] < 0.999:
            m['alphaMode'] = 'BLEND'
    jb = json.dumps(js, separators=(',', ':'), ensure_ascii=False).encode('utf-8')
    jb += b' ' * ((4 - len(jb) % 4) % 4)
    out = struct.pack('<III', magic, ver, 20 + len(jb) + len(rest)) + struct.pack('<II', len(jb), jtype) + jb + rest
    with open(path, 'wb') as fh:
        fh.write(out)
    return js


def export_glb(path):
    kw = dict(filepath=path, export_format='GLB', use_selection=False, export_yup=True, export_apply=False,
              export_texcoords=True, export_normals=True, export_materials='EXPORT', export_cameras=False,
              export_lights=False, export_extras=False)
    try:
        bpy.ops.export_scene.gltf(**kw)
    except TypeError:
        bpy.ops.export_scene.gltf(filepath=path, export_format='GLB')


def render_reference(png, cam_dir, samples=40, res=(800, 480), lens=38.0):
    scn = bpy.context.scene
    for o in scn.objects:
        if o.name.endswith(("_LOD1", "_LOD2")):
            o.hide_render = True
    objs = [o for o in scn.objects if o.type == 'MESH' and not o.hide_render]
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    center = (lo + hi) / 2
    radius = (hi - lo).length / 2
    scn.render.engine = 'CYCLES'
    scn.cycles.device = 'CPU'
    scn.cycles.samples = samples
    scn.cycles.use_denoising = True
    scn.cycles.max_bounces = 8
    scn.cycles.transparent_max_bounces = 16
    scn.render.resolution_x, scn.render.resolution_y = res
    scn.render.resolution_percentage = 100
    scn.render.image_settings.file_format = 'PNG'
    scn.render.image_settings.color_mode = 'RGB'
    world = bpy.data.worlds.new("EVORIA_Reference")
    scn.world = world
    if world.node_tree is None:
        world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (0.80, 0.85, 0.90, 1.0)
    bg.inputs[1].default_value = 0.9
    sun = bpy.data.lights.new("EVORIA_Soleil", 'SUN')
    sun.energy = 3.2
    sun.angle = math.radians(4.0)
    sun_ob = bpy.data.objects.new("EVORIA_Soleil", sun)
    scn.collection.objects.link(sun_ob)
    sun_ob.rotation_euler = (math.radians(48), 0.0, math.radians(35))
    cam = bpy.data.cameras.new("EVORIA_Camera")
    cam.lens = lens
    cam.clip_end = 1000.0
    cam_ob = bpy.data.objects.new("EVORIA_Camera", cam)
    scn.collection.objects.link(cam_ob)
    d = Vector(cam_dir).normalized()
    vfov = 2 * math.atan((cam.sensor_width * res[1] / res[0]) / (2 * lens))
    dist = radius / math.sin(vfov / 2) * 0.62
    cam_ob.location = center + d * dist
    cam_ob.rotation_euler = (center - cam_ob.location).to_track_quat('-Z', 'Y').to_euler()
    scn.camera = cam_ob
    scn.render.filepath = png
    bpy.ops.render.render(write_still=True)


def run_creer(folder, nom):
    path = os.path.join(folder, "creer_%s_blend.py" % nom)
    spec = importlib.util.spec_from_file_location("evoria_eau_" + nom, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.build_blend(folder_dir=folder, export_fbx_flag=True, generate_lods=True)


def scene_stats():
    out = {}
    for o in bpy.context.scene.objects:
        if o.type == 'MESH':
            me = o.data
            me.calc_loop_triangles()
            out[o.name] = len(me.loop_triangles)
    return out


def bbox_dims():
    pts = [o.matrix_world @ Vector(c) for o in bpy.context.scene.objects if o.type == 'MESH'
           and not o.name.endswith(("_LOD1", "_LOD2")) for c in o.bound_box]
    lo = [min(p[k] for p in pts) for k in range(3)]
    hi = [max(p[k] for p in pts) for k in range(3)]
    return [round(hi[k] - lo[k], 2) for k in range(3)], [round(v, 2) for v in lo], [round(v, 2) for v in hi]


def build_asset(num, nom, out_root, render=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scn = bpy.context.scene
    scn.unit_settings.system = 'METRIC'
    scn.unit_settings.scale_length = 1.0
    make_materials()
    L = Layers(nom)
    BUILDERS[num](L)
    folder = os.path.join(out_root, "%s_%s" % (num, nom))
    os.makedirs(folder, exist_ok=True)
    coll = scn.collection
    for mb in (L.solide, L.eau, L.ecume):
        mb.build(coll)
    for (name, co, rz) in L.locs:
        e = bpy.data.objects.new(name, None)
        e.empty_display_type = 'PLAIN_AXES'
        e.empty_display_size = 0.35
        e.location = co
        e.rotation_euler = (0.0, 0.0, rz)
        coll.objects.link(e)
    glb = os.path.join(folder, nom + ".glb")
    export_glb(glb)
    js = patch_glb(glb)
    for (fname, kind) in L.sounds:
        write_wav(os.path.join(folder, fname), kind, seed=int(num))
    with open(os.path.join(folder, "creer_%s_blend.py" % nom), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CREER_TEMPLATE.replace("__NOM__", nom).replace("__NUM__", num))
    run_creer(folder, nom)
    stats = scene_stats()
    dims, lo, hi = bbox_dims()
    if render:
        render_reference(os.path.join(folder, "reference_%s.png" % nom), CAMERA[num])
    info = {"num": num, "nom": nom, "triangles": stats, "dimensions_m": dims, "bbox_min": lo, "bbox_max": hi,
            "empties": [l[0] for l in L.locs], "sons": [s[0] for s in L.sounds], "notes": L.notes,
            "glb_materials": [m.get("name") for m in js.get("materials", [])],
            "glb_alpha": {m.get("name"): m.get("alphaMode", "OPAQUE") for m in js.get("materials", [])}}
    print("[EVORIA EAU] " + json.dumps(info, ensure_ascii=False))
    return info


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    here = os.path.dirname(os.path.abspath(__file__))
    out_root = os.path.join(os.path.dirname(here), "06_Eau_Rivieres_et_Cascades")
    only = None
    render = True
    i = 0
    while i < len(argv):
        if argv[i] == "--out":
            out_root = os.path.abspath(argv[i + 1])
            i += 1
        elif argv[i] == "--assets":
            only = set(argv[i + 1].split(","))
            i += 1
        elif argv[i] == "--no-render":
            render = False
        i += 1
    os.makedirs(out_root, exist_ok=True)
    infos = []
    for num, nom in ASSETS:
        if only and num not in only:
            continue
        print("=== EVORIA : %s_%s ===" % (num, nom))
        infos.append(build_asset(num, nom, out_root, render))
    with open(os.path.join(out_root, "rapport_generation_eau.json"), "w", encoding="utf-8") as fh:
        json.dump(infos, fh, ensure_ascii=False, indent=2)
    print("TERMINE : %d assets eau generes dans %s" % (len(infos), out_root))


if __name__ == "__main__":
    main()
