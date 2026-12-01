# -*- coding: utf-8 -*-
"""
===============================================================================
 GRIZZLY PROCÉDURAL — modélisation, rig IK/FK, fourrure dynamique et vent
===============================================================================
 Optimisé et testé pour : Blender 5.3 (API bpy 5.x).
 Des garde-fous existent pour 4.2 LTS -> 5.x, mais seule la 5.3 a été exécutée.

 UTILISATION
   - Interface : espace de travail « Scripting » > Ouvrir ce fichier > Exécuter.
   - Terminal  : blender -b -P grizzly_bear.py -- --save grizzly.blend --render apercu.png
                 (aussi : --sheet planche.png  --textures dossier_des_cartes)
   Tous les réglages sont regroupés dans la classe Config (section 1).

 CE QUE FAIT LE SCRIPT (dans une scène dédiée « Grizzly », vos scènes ne sont pas modifiées)
   1. MODÉLISATION  volumes anatomiques (tubes balayés + ellipsoïdes) fusionnés par
                    remaillage voxel puis retopologie QuadriFlow 100 % quads : bosse du
                    garrot, tête en coin, oreilles rondes, pattes plantigrades, doigts,
                    griffes, truffe, yeux, dents, langue, gueule fendue (ouvrable).
   2. RIG           105 os hiérarchisés : colonne, cou, tête, mâchoire, museau, oreilles,
                    yeux, omoplates, 4 membres en triple chaîne DEF/FK/IK (bascule par
                    propriété), 20 doigts + 20 griffes, queue. Skinning « Automatic Weights ».
   3. FOURRURE      poils guides calculés en Python (longueur, relevé, sens d'écoulement et
                    teinte par région anatomique) -> Particle System Hair, 2 couches
                    (sous-poil + jarre), enfants interpolés, Hair Dynamics.
   4. PHYSIQUE      champ de force Vent (rafales animées) + Turbulence ; cycle de marche
                    sans glissement pour faire réagir le pelage à l'inertie.
   5. UV, TEXTURES  dépliage « peau tannée » (coutures ventre + intérieur des pattes) et
                    cuisson des cartes Hair_BaseColor, Skin_BaseColor, ID et Mask.
   6. STUDIO        cyclorama sombre, trois lumières, six caméras aux angles de la planche
                    de référence ; --sheet assemble le tour d'horizon en une image.

 CONVENTIONS      1 unité = 1 m.  -Y = avant, +X = côté gauche (.L), +Z = haut.
===============================================================================
"""

import heapq
import math
import os
import sys
import time
from dataclasses import dataclass, field

import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

V = Vector


# =============================================================================
# 1. CONFIGURATION — tout ce qui se règle est ici
# =============================================================================
@dataclass
class FurLayer:
    """Une couche de pelage = un Particle System Hair."""
    name: str
    guides: int                  # poils guides (parents) : ce sont eux qui sont simulés
    children_view: int           # enfants par guide dans la vue 3D
    children_render: int         # enfants par guide au rendu
    length_scale: float          # multiplicateur de la carte de longueur
    lift: float                  # degrés ajoutés au relevé du poil (0 = couché sur la peau)
    jitter: float                # désordre d'orientation en degrés (effet « ébouriffé »)
    frizz: float                 # ondulation aléatoire le long du poil
    sag: float                   # retombée sous le poids (courbure vers le bas)
    lay: float                   # tendance à se recoucher le long du corps
    root_mm: float               # diamètre à la racine (mm)
    tip_mm: float                # diamètre à la pointe (mm)
    clump: float                 # regroupement en mèches
    clump_shape: float           # > 0 : mèches effilées vers la pointe
    clump_size: float            # largeur d'une mèche en m (0 = mèches régulières, sans bruit)
    rough: float                 # désordre des enfants
    gain: float                  # luminosité de la couche (multiplie la couleur de base lue sur la peau)
    tip: float                   # niveau de la pointe hors zones claires (1 = maximum)
    frost: tuple                 # teinte relative des pointes claires (dos, garrot, flancs, tête)
    # --- Hair Dynamics
    mass: float                  # masse par point : plus lourd = plus d'inertie (raideur/masse > ~40 fait diverger le solveur)
    stiffness: float             # raideur en flexion : tient la forme du toilettage
    damping: float               # amortissement de la flexion
    air_drag: float              # frottement de l'air


@dataclass
class Config:
    name: str = "Grizzly"
    seed: int = 21
    dedicated_scene: bool = True          # construit dans une scène « Grizzly » à part

    # --- Modélisation --------------------------------------------------------
    voxel_size: float = 0.013             # finesse du remaillage (m). 0.010 = plus fin, plus lourd
    smooth_iterations: int = 8            # lissage des raccords entre volumes
    retopology_faces: int = 20000         # retopologie en quads (QuadriFlow) ; 0 = garder le maillage voxel
    cut_mouth: bool = True                # fend la gueule pour que la mâchoire s'ouvre

    # --- Rig -----------------------------------------------------------------
    corrective_smooth: bool = True        # adoucit les plis du skinning automatique

    # --- Fourrure ------------------------------------------------------------
    build_fur: bool = True
    guide_points: int = 6                 # points par poil guide
    fur_layers: tuple = field(default_factory=lambda: (
        # Sous-poil : dense, court, sombre -- donne le volume et masque la peau.
        FurLayer(name="Fur_Undercoat", guides=8000, children_view=5, children_render=90,
                 length_scale=0.78, lift=8.0, jitter=15.0, frizz=0.09, sag=0.12, lay=0.20,
                 root_mm=1.00, tip_mm=0.09, clump=0.15, clump_shape=0.0, clump_size=0.0, rough=0.013,
                 gain=1.25, tip=0.34, frost=(0.48, 0.40, 0.32),
                 mass=0.12, stiffness=1.2, damping=0.8, air_drag=1.0),
        # Jarre : longs poils en mèches, pointes claires -- relief et aspect « givré » du brun.
        FurLayer(name="Fur_Guard", guides=5500, children_view=3, children_render=55,
                 length_scale=1.25, lift=0.0, jitter=12.0, frizz=0.06, sag=0.26, lay=0.30,
                 root_mm=0.90, tip_mm=0.05, clump=0.70, clump_shape=0.40, clump_size=0.040, rough=0.012,
                 gain=1.55, tip=0.44, frost=(0.70, 0.56, 0.42),
                 mass=0.15, stiffness=1.0, damping=0.8, air_drag=1.0),
    ))
    # Palette du pelage indexée par la clarté : brun-noir (pattes) -> brun (corps) -> fauve (museau).
    fur_palette: tuple = ((0.009, 0.005, 0.0032), (0.060, 0.029, 0.015), (0.290, 0.180, 0.105))

    # --- Hair Dynamics -------------------------------------------------------
    hair_dynamics: bool = True
    dyn_quality: int = 7                  # sous-pas du solveur par image (plus = plus stable, plus lent)
    dyn_gravity: float = 0.35             # poids de la gravité (la retombée est déjà dans le toilettage)
    dyn_pin: float = 0.0                  # rappel vers la forme toilettée (0 = libre)
    dyn_min_length: float = 0.04          # en dessous (m), le poil est épinglé : il suit la peau sans être simulé
    bake_dynamics: bool = False           # True : précalcule le cache à la fin (~1 s par image)

    # --- Vent ----------------------------------------------------------------
    wind_strength: float = 1.5            # force de base du champ Vent
    wind_gust: float = 3.0                # amplitude des rafales ajoutées
    wind_noise: float = 0.8               # bruit propre au champ
    wind_direction: tuple = (-0.55, 0.80, 0.08)   # souffle de l'avant-gauche vers l'arrière-droit
    turbulence_strength: float = 1.2
    turbulence_size: float = 0.45

    # --- Animation -----------------------------------------------------------
    animate_walk: bool = True
    fps: int = 24
    cycle_frames: int = 32                # durée d'une foulée complète
    cycles: int = 4
    stride: float = 0.60                  # longueur de foulée (m)
    pose_phase: float = 0.46              # phase du cycle à l'image 1 (antérieur gauche levé, comme la référence)

    # --- UV et textures --------------------------------------------------------
    build_uv_textures: bool = True        # déplie la peau et cuit les cartes (Hair/Skin BaseColor, ID, Mask)
    texture_size: int = 2048

    # --- Studio et rendu -------------------------------------------------------
    build_studio: bool = True             # cyclorama sombre, 3 lumières, 6 caméras (mêmes angles que la référence)
    engine: str = "CYCLES"                # "CYCLES" ou "BLENDER_EEVEE"
    samples: int = 96
    resolution: tuple = (1920, 1080)


# =============================================================================
# 2. OUTILS GÉNÉRAUX
# =============================================================================
_T0 = time.time()


def log(msg):
    print(f"[Grizzly {time.time() - _T0:6.1f}s] {msg}")


def safe_set(target, **values):
    """Affecte des propriétés en ignorant celles qui n'existent pas dans cette version."""
    for key, value in values.items():
        try:
            setattr(target, key, value)
        except (AttributeError, TypeError):
            pass


def pick_enum(target, prop, candidates):
    """Affecte la première valeur d'énumération acceptée par cette version de Blender."""
    for value in candidates:
        try:
            setattr(target, prop, value)
            return value
        except TypeError:
            continue
    return None


def socket(sockets, identifier):
    """Retrouve un socket par identifiant (le noeud Mix en a plusieurs de même nom)."""
    for s in sockets:
        if s.identifier == identifier:
            return s
    return sockets[identifier]


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def normalize_rows(a):
    n = np.linalg.norm(a, axis=1, keepdims=True)
    return a / np.maximum(n, 1e-9)


def object_mode():
    ob = bpy.context.view_layer.objects.active
    if ob is not None and ob.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def select_only(*objects):
    """Sélectionne uniquement ces objets ; le dernier devient l'objet actif."""
    view_layer = bpy.context.view_layer
    view_layer.update()                     # resynchronise la liste après créations / suppressions
    for o in view_layer.objects:
        if o is not None:
            o.select_set(False)
    for o in objects:
        o.select_set(True)
    view_layer.objects.active = objects[-1]


def new_collection(name, parent, hidden=False):
    coll = bpy.data.collections.new(name)
    parent.children.link(coll)
    coll.hide_viewport = hidden
    coll.hide_render = hidden
    return coll


def apply_modifiers(ob):
    """Fige la pile de modificateurs dans un nouveau maillage (sans opérateur)."""
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    new = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    old = ob.data
    name = old.name
    ob.modifiers.clear()
    ob.data = new
    bpy.data.meshes.remove(old)
    new.name = name
    return new


def setup_stage(cfg):
    """Prépare la scène de travail et efface une éventuelle construction précédente."""
    object_mode()
    scene = bpy.context.scene
    if cfg.dedicated_scene and bpy.context.window is not None:
        scene = bpy.data.scenes.get(cfg.name) or bpy.data.scenes.new(cfg.name)
        bpy.context.window.scene = scene
        for ob in list(scene.objects):
            bpy.data.objects.remove(ob, do_unlink=True)
        for coll in list(scene.collection.children_recursive):
            bpy.data.collections.remove(coll)
        scene.world = None
    # Blocs de données orphelins d'une exécution précédente (uniquement ceux préfixés par notre nom).
    for store in (bpy.data.objects, bpy.data.collections, bpy.data.meshes, bpy.data.armatures,
                  bpy.data.hair_curves, bpy.data.particles, bpy.data.materials, bpy.data.actions,
                  bpy.data.cameras, bpy.data.lights, bpy.data.worlds):
        for block in list(store):
            if block.name.startswith(cfg.name) and block.users == 0:
                store.remove(block)
    scene.unit_settings.system = 'METRIC'
    scene.render.fps = cfg.fps
    scene.frame_start = 1
    scene.frame_end = max(cfg.cycle_frames * cfg.cycles, 1)
    scene.frame_set(1)
    return scene


# =============================================================================
# 3. ANATOMIE — repères partagés par la modélisation, le rig et le pelage
# =============================================================================
class Anatomy:
    """Repères d'un grizzli en station neutre (pose de repos du rig).

    Proportions relevées sur les vues orthographiques de référence : corps compact
    (longueur nez-croupe ~1,5 x la hauteur au dos), tronc plus haut que large, tête
    courte et profonde en coin, membres en colonnes, pieds plantigrades.
    Hauteur au garrot ~1,26 m (peau), longueur nez-croupe ~1,85 m.
    Seul le côté gauche (+X) est décrit ; le droit est obtenu par symétrie.
    """

    def __init__(self):
        # ---------------- Colonne (ligne médiane) ----------------
        self.cog = V((0.0, -0.03, 0.95))           # contrôleur du centre de gravité
        self.hips = V((0.0, 0.36, 0.98))           # jonction lombaires / bassin
        self.tail = [V((0.0, 0.60, 0.905)), V((0.0, 0.67, 0.890)),
                     V((0.0, 0.74, 0.875)), V((0.0, 0.80, 0.860))]
        self.spine = [self.hips, V((0.0, 0.16, 0.99)), V((0.0, -0.04, 0.99)),
                      V((0.0, -0.22, 1.00)), V((0.0, -0.46, 1.00))]      # 3 lombaires/dorsales + thorax
        self.neck = [self.spine[-1], V((0.0, -0.66, 0.97)), V((0.0, -0.86, 0.93))]
        self.atlas = self.neck[-1]                 # pivot crâne / cou

        # ---------------- Tête : repère local (f = vers la truffe, u = dessus du crâne) ----------------
        pitch = math.radians(10.0)                 # la ligne des lèvres plonge de 10 degrés
        self.head_f = V((0.0, -math.cos(pitch), -math.sin(pitch)))
        self.head_u = V((0.0, -math.sin(pitch), math.cos(pitch)))
        self.head_scale = k = 1.10                 # taille de la tête par rapport au gabarit de base
        self.mouth_u = -0.165                      # hauteur de la ligne des lèvres
        self.mouth_corner_f = 0.17                 # commissure
        self.eye = (0.064, 0.180, 0.000)           # (x, f, u) de l'oeil gauche
        self.eye_radius = 0.019 * k
        self.nose = (0.335, -0.122)                # (f, u) de la truffe
        self.skull = (self.head(0.07, -0.020), (0.142 * k, 0.125 * k, 0.148 * k))               # crâne haut et large
        self.brow = (self.head(0.135, 0.050), (0.085 * k, 0.060 * k, 0.048 * k))                # front bombé au-dessus des yeux
        self.cheek = (self.head(0.10, -0.065, 0.090), (0.075 * k, 0.100 * k, 0.100 * k))        # joue / masséter
        self.ear = (self.head(-0.012, 0.142, 0.128), (0.062 * k, 0.030 * k, 0.068 * k))         # oreille ronde, écartée
        self.muzzle = [(self.head(0.15, -0.060), 0.112 * k, 0.100 * k), (self.head(0.20, -0.078), 0.102 * k, 0.088 * k),
                       (self.head(0.26, -0.105), 0.092 * k, 0.064 * k), (self.head(0.31, -0.128), 0.082 * k, 0.044 * k)]
        self.mandible = [(self.head(0.08, -0.160), 0.102 * k, 0.045 * k), (self.head(0.16, -0.172), 0.090 * k, 0.034 * k),
                         (self.head(0.24, -0.174), 0.076 * k, 0.026 * k), (self.head(0.295, -0.170), 0.062 * k, 0.019 * k)]

        # ---------------- Volumes du tronc : (centre, demi-largeur, demi-hauteur) ----------------
        self.torso = [                                                 # de la croupe au poitrail
            (V((0, 0.40, 0.875)), 0.262, 0.300),                       # la calotte arrondit la croupe
            (V((0, 0.22, 0.885)), 0.272, 0.315),
            (V((0, 0.00, 0.865)), 0.265, 0.315),
            (V((0, -0.22, 0.860)), 0.270, 0.325),
            (V((0, -0.42, 0.870)), 0.265, 0.330),
            (V((0, -0.56, 0.880)), 0.235, 0.300),
            (V((0, -0.64, 0.885)), 0.190, 0.240),
        ]
        self.hump = [                                                  # garrot : relief des omoplates, fuselé
            (V((0, -0.70, 1.000)), 0.130, 0.070), (V((0, -0.56, 1.070)), 0.170, 0.095),
            (V((0, -0.42, 1.100)), 0.185, 0.110), (V((0, -0.26, 1.075)), 0.175, 0.090),
            (V((0, -0.06, 1.040)), 0.150, 0.075),
        ]
        self.brisket = (V((0, -0.47, 0.72)), V((0.15, 0.13, 0.16)))    # poitrail entre les antérieurs
        self.neck_tube = [                                             # cou épais et profond (fanon)
            (V((0, -0.52, 0.870)), 0.225, 0.300),
            (V((0, -0.66, 0.870)), 0.195, 0.265),
            (V((0, -0.78, 0.865)), 0.165, 0.225),
            (V((0, -0.88, 0.875)), 0.140, 0.185),
        ]
        self.tail_tube = [(V((0, 0.55, 0.910)), 0.045, 0.045), (self.tail[1], 0.036, 0.036),
                          (self.tail[2], 0.026, 0.026), (self.tail[3], 0.014, 0.014)]

        # ---------------- Antérieur gauche : colonne verticale sous l'épaule ----------------
        self.scap_top = V((0.105, -0.33, 1.120))
        self.shoulder = V((0.175, -0.52, 0.790))
        self.elbow = V((0.185, -0.36, 0.545))
        self.wrist = V((0.180, -0.42, 0.150))
        self.f_ball = V((0.180, -0.50, 0.045))     # base des doigts
        self.f_tip = V((0.180, -0.585, 0.0))       # bout des doigts au sol (pivot du contrôleur IK)
        self.shoulder_mass = (V((0.165, -0.44, 0.82)), V((0.115, 0.17, 0.25)))
        self.front_leg = [
            (self.shoulder, 0.095, 0.125), (V((0.182, -0.44, 0.66)), 0.095, 0.125),
            (self.elbow, 0.085, 0.110), (V((0.185, -0.39, 0.36)), 0.072, 0.092),
            (self.wrist, 0.064, 0.082), (V((0.180, -0.43, 0.08)), 0.068, 0.088),
        ]
        self.front_paw = (V((0.180, -0.44, 0.050)), V((0.082, 0.125, 0.050)))

        # ---------------- Postérieur gauche (plantigrade : talon au sol) ----------------
        self.hip = V((0.150, 0.445, 0.850))
        self.knee = V((0.190, 0.28, 0.575))
        self.ankle = V((0.175, 0.46, 0.180))
        self.h_ball = V((0.175, 0.285, 0.045))
        self.h_tip = V((0.175, 0.205, 0.0))
        self.thigh_mass = (V((0.155, 0.41, 0.77)), V((0.125, 0.22, 0.30)))
        self.hind_leg = [
            (V((0.160, 0.445, 0.83)), 0.115, 0.170), (V((0.180, 0.38, 0.70)), 0.110, 0.165),
            (V((0.190, 0.33, 0.565)), 0.098, 0.150), (V((0.185, 0.385, 0.38)), 0.078, 0.112),
            (self.ankle, 0.064, 0.086), (V((0.175, 0.45, 0.09)), 0.066, 0.090),
        ]
        self.hind_paw = (V((0.175, 0.37, 0.048)), V((0.078, 0.165, 0.048)))

        # ---------------- Doigts et griffes ----------------
        self.front_toes = self._toes(self.f_ball, length=0.085, width=0.058)
        self.hind_toes = self._toes(self.h_ball, length=0.080, width=0.054)
        self.front_claw_len = 0.085                # longues griffes des antérieurs (fouissage)
        self.hind_claw_len = 0.048

    # -- repère de la tête --------------------------------------------------
    def head(self, f, u, x=0.0):
        """Point exprimé dans le repère de la tête (f = vers la truffe, u = vers le haut)."""
        return self.atlas + (V((x, 0.0, 0.0)) + self.head_f * f + self.head_u * u) * self.head_scale

    def head_matrix(self):
        """Matrice 3x3 dont les colonnes sont (latéral, museau, dessus)."""
        m = Matrix.Identity(3)
        m.col[0] = V((1.0, 0.0, 0.0))
        m.col[1] = self.head_f
        m.col[2] = self.head_u
        return m

    # -- doigts -------------------------------------------------------------
    @staticmethod
    def _toes(ball, length, width):
        """5 doigts en éventail à l'avant de la patte : liste de (base, bout). N°1 = interne."""
        toes = []
        for i in range(5):
            t = (i - 2) / 2.0                                   # -1 (interne) .. +1 (externe)
            base = ball + V((t * width, 0.022 * t * t, 0.0))    # doigts latéraux en retrait
            ang = t * math.radians(15.0)
            direction = V((math.sin(ang), -math.cos(ang), -0.30)).normalized()
            toes.append((base, base + direction * length * (1.0 - 0.16 * t * t)))
        return toes

    @staticmethod
    def claw_frame(toe_base, toe_tip):
        """Base, direction de départ et direction de courbure d'une griffe."""
        fwd = (toe_tip - toe_base)
        fwd.z = 0.0
        fwd.normalize()
        base = toe_tip + V((0.0, 0.0, 0.016)) - fwd * 0.012
        start = (fwd + V((0.0, 0.0, 0.10))).normalized()
        down = V((0.0, 0.0, -1.0))
        down = (down - start * down.dot(start)).normalized()
        return base, start, down

    @staticmethod
    def claw_point(base, start, down, length, bend, s):
        """Point de l'arc de griffe à l'abscisse s (0 = base, 1 = pointe)."""
        a = bend * s
        if abs(bend) < 1e-5:
            return base + start * (length * s)
        return base + start * (length * math.sin(a) / bend) + down * (length * (1.0 - math.cos(a)) / bend)


def mirror(v):
    return V((-v.x, v.y, v.z))


# =============================================================================
# 4. MODÉLISATION
# =============================================================================
def catmull(p0, p1, p2, p3, t):
    """Interpolation de Catmull-Rom (vecteurs ou scalaires)."""
    t2, t3 = t * t, t * t * t
    return ((p1 * 2.0) + (p2 - p0) * t + (p0 * 2.0 - p1 * 5.0 + p2 * 4.0 - p3) * t2
            + (p1 * 3.0 - p0 - p2 * 3.0 + p3) * t3) * 0.5


class MeshBuilder:
    """Accumule des volumes fermés : tubes balayés, ellipsoïdes, cornes (griffes, dents)."""

    def __init__(self):
        self.verts, self.faces = [], []
        self.tags = []      # nom du groupe de sommets (os) pour le skinning rigide
        self.grads = []     # scalaire 0..1 le long de la pièce (dégradé de matière)

    # -- bas niveau ---------------------------------------------------------
    def _loft(self, rings, pole0, pole1, seg, tag=None, grad=None):
        """Relie une suite d'anneaux (centre, axe a, axe b) entre deux pôles."""
        base = len(self.verts)
        nr = len(rings)
        g = grad or [0.0] * (nr + 2)
        self.verts.append(V(pole0)); self.tags.append(tag); self.grads.append(g[0])
        for i, (c, a, b) in enumerate(rings):
            for j in range(seg):
                ph = 2.0 * math.pi * j / seg
                self.verts.append(c + a * math.cos(ph) + b * math.sin(ph))
                self.tags.append(tag); self.grads.append(g[i + 1])
        self.verts.append(V(pole1)); self.tags.append(tag); self.grads.append(g[-1])
        first = base + 1
        for j in range(seg):
            self.faces.append((base, first + j, first + (j + 1) % seg))
        for i in range(nr - 1):
            r0 = first + i * seg
            r1 = r0 + seg
            for j in range(seg):
                j2 = (j + 1) % seg
                self.faces.append((r0 + j, r1 + j, r1 + j2, r0 + j2))
        last = first + (nr - 1) * seg
        end = last + seg
        for j in range(seg):
            self.faces.append((end, last + (j + 1) % seg, last + j))

    # -- primitives ---------------------------------------------------------
    def ellipsoid(self, center, radii, rot=None, seg=20, rings=12, tag=None, gradient=False):
        m = rot or Matrix.Identity(3)
        ax, ay, az = m @ V((radii[0], 0, 0)), m @ V((0, radii[1], 0)), m @ V((0, 0, radii[2]))
        loops = []
        for i in range(1, rings):
            th = math.pi * i / rings
            loops.append((center + az * math.cos(th), ax * math.sin(th), ay * math.sin(th)))
        grad = [i / rings for i in range(rings + 1)] if gradient else None      # 0 au pôle +Z -> 1 au pôle -Z
        self._loft(loops, center + az, center - az, seg, tag, grad)

    def tube(self, stations, seg=24, sub=5, cap=4, tag=None):
        """Tube à section elliptique passant par des stations (centre, rayon latéral, rayon sagittal)."""
        pts = [(V(p), float(ra), float(rb)) for p, ra, rb in stations]
        n = len(pts)
        samples = []
        for i in range(n - 1):
            a, b, c, d = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
            for k in range(sub):
                t = k / sub
                samples.append((catmull(a[0], b[0], c[0], d[0], t),
                                max(catmull(a[1], b[1], c[1], d[1], t), 1e-3),
                                max(catmull(a[2], b[2], c[2], d[2], t), 1e-3)))
        samples.append(pts[-1])
        m = len(samples)
        side = V((1.0, 0.0, 0.0))
        frames = []
        for i, (c, ra, rb) in enumerate(samples):
            tan = (samples[min(i + 1, m - 1)][0] - samples[max(i - 1, 0)][0]).normalized()
            a = (side - tan * side.dot(tan)).normalized()
            frames.append((c, a * ra, tan.cross(a) * rb, tan, min(ra, rb)))
        loops = []
        c, a, b, tan, r = frames[0]                       # calotte arrondie de départ
        for k in range(cap - 1, 0, -1):
            al = 0.5 * math.pi * k / cap
            loops.append((c - tan * (r * math.sin(al)), a * math.cos(al), b * math.cos(al)))
        loops += [(f[0], f[1], f[2]) for f in frames]
        c, a, b, tan, r = frames[-1]                      # calotte arrondie de fin
        for k in range(1, cap):
            al = 0.5 * math.pi * k / cap
            loops.append((c + tan * (r * math.sin(al)), a * math.cos(al), b * math.cos(al)))
        self._loft(loops, frames[0][0] - frames[0][3] * frames[0][4],
                   frames[-1][0] + frames[-1][3] * frames[-1][4], seg, tag)

    def horn(self, base, start, down, length, radius, bend, seg=8, rings=7, squash=0.8, tag=None):
        """Cône courbe (griffe, dent) : section qui s'amincit le long d'un arc de cercle."""
        loops, grad = [], [0.0]
        for i in range(rings):
            s = i / rings
            a = bend * s
            tan = (start * math.cos(a) + down * math.sin(a)).normalized()
            nrm = (down * math.cos(a) - start * math.sin(a)).normalized()
            r = radius * (1.0 - s) ** 0.75
            loops.append((Anatomy.claw_point(base, start, down, length, bend, s), nrm * r, tan.cross(nrm) * r * squash))
            grad.append(s)
        grad.append(1.0)
        self._loft(loops, base, Anatomy.claw_point(base, start, down, length, bend, 1.0), seg, tag, grad)

    # -- symétrie -----------------------------------------------------------
    def mark(self):
        return len(self.verts), len(self.faces)

    def mirror_x(self, mark):
        """Duplique en miroir (X -> -X) tout ce qui a été ajouté depuis `mark`."""
        v0, f0 = mark
        off = len(self.verts) - v0
        for i in range(v0, v0 + off):
            self.verts.append(mirror(self.verts[i]))
            tag = self.tags[i]
            self.tags.append(tag.replace(".L", ".R") if tag else None)
            self.grads.append(self.grads[i])
        for f in self.faces[f0:]:
            self.faces.append(tuple(reversed([i + off for i in f])))

    # -- sortie -------------------------------------------------------------
    def to_object(self, name, collection):
        me = bpy.data.meshes.new(name)
        me.from_pydata([tuple(v) for v in self.verts], [], self.faces)
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        me.update()
        ob = bpy.data.objects.new(name, me)
        collection.objects.link(ob)
        groups = {}
        for i, tag in enumerate(self.tags):
            if tag:
                groups.setdefault(tag, []).append(i)
        for tag, indices in groups.items():
            ob.vertex_groups.new(name=tag).add(indices, 1.0, 'REPLACE')
        if any(self.grads):
            attr = me.attributes.new("grad", 'FLOAT', 'POINT')
            attr.data.foreach_set("value", self.grads)
        return ob


def build_body(cfg, A, coll):
    """Peau de l'ours : volumes anatomiques fusionnés par remaillage voxel."""
    mb = MeshBuilder()
    H = A.head_matrix()

    # ---- Tronc, garrot, cou, queue (plan médian)
    mb.tube(A.torso, seg=36)
    mb.tube(A.hump, seg=28, cap=6)
    mb.ellipsoid(*A.brisket)
    mb.tube(A.neck_tube, seg=32)
    mb.tube(A.tail_tube, seg=14, sub=3, cap=3)

    # ---- Tête : boîte crânienne large, museau long et carré, mandibule
    mb.ellipsoid(A.skull[0], A.skull[1], H, seg=28, rings=16)
    mb.ellipsoid(A.brow[0], A.brow[1], H)
    mb.tube(A.muzzle, seg=24, cap=5)
    mb.tube(A.mandible, seg=20, cap=4)

    # ---- Côté gauche, puis miroir
    mark = mb.mark()
    mb.ellipsoid(A.cheek[0], A.cheek[1], H)
    tilt = H @ Matrix.Rotation(math.radians(-40.0), 3, 'Z') @ Matrix.Rotation(math.radians(20.0), 3, 'Y')   # cornet tourné vers l'avant-extérieur
    mb.ellipsoid(A.ear[0], A.ear[1], tilt, seg=16, rings=10)
    # antérieur
    mb.ellipsoid(*A.shoulder_mass, seg=24)
    mb.tube(A.front_leg, seg=24)
    mb.ellipsoid(*A.front_paw)
    for base, tip in A.front_toes:
        mb.ellipsoid(base.lerp(tip, 0.85) + V((0, 0, 0.006)), (0.024, 0.042, 0.026), seg=12, rings=8)
    # postérieur
    mb.ellipsoid(*A.thigh_mass, seg=24)
    mb.tube(A.hind_leg, seg=24)
    mb.ellipsoid(*A.hind_paw)
    for base, tip in A.hind_toes:
        mb.ellipsoid(base.lerp(tip, 0.85) + V((0, 0, 0.006)), (0.022, 0.038, 0.024), seg=12, rings=8)
    mb.mirror_x(mark)

    body = mb.to_object(cfg.name + "_Body", coll)

    # ---- Fusion : le remaillage voxel soude les volumes qui s'interpénètrent.
    rm = body.modifiers.new("Remesh", 'REMESH')
    rm.mode = 'VOXEL'
    rm.voxel_size = cfg.voxel_size
    rm.adaptivity = 0.0
    rm.use_smooth_shade = True
    me = apply_modifiers(body)

    # ---- Lissage des raccords (épaule/tronc, cuisse/bassin, cou/crâne), atténué sur les
    #      extrémités fines (doigts, oreilles, museau) pour ne pas les faire fondre.
    co = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    mask = 0.30 + 0.70 * smoothstep(0.04, 0.30, co[:, 2])
    mask *= 0.40 + 0.60 * smoothstep(0.22, 0.42, np.linalg.norm(co - np.array(A.skull[0]), axis=1))
    vg = body.vertex_groups.new(name="smooth_mask")
    buckets = {}
    for i, val in enumerate(np.round(mask, 2)):
        buckets.setdefault(float(val), []).append(i)
    for val, idx in buckets.items():
        vg.add(idx, val, 'REPLACE')
    sm = body.modifiers.new("Smooth", 'SMOOTH')
    sm.factor = 0.5
    sm.iterations = cfg.smooth_iterations
    sm.vertex_group = vg.name
    me = apply_modifiers(body)
    body.vertex_groups.remove(body.vertex_groups["smooth_mask"])
    log(f"Volumes fusionnés : {len(me.vertices)} sommets (maillage voxel)")
    if cfg.retopology_faces:
        retopologize(cfg, body)
    return body


def open_edge_count(me):
    """Nombre d'arêtes non-manifold (0 = surface fermée et saine)."""
    bm = bmesh.new()
    bm.from_mesh(me)
    n = sum(1 for e in bm.edges if not e.is_manifold)
    bm.free()
    return n


def retopologize(cfg, body):
    """Retopologie automatique en quads : des boucles d'arêtes qui suivent tronc et membres.

    QuadriFlow remplace le maillage voxel (dense, sans direction) par une surface 100 % quads,
    plus légère et bien plus saine pour le skinning. En cas d'échec, le maillage voxel est gardé.
    """
    backup = body.data.copy()
    select_only(body)
    try:
        bpy.ops.object.quadriflow_remesh(use_mesh_symmetry=False, use_preserve_sharp=False,
                                         use_preserve_boundary=False, smooth_normals=True,
                                         mode='FACES', target_faces=cfg.retopology_faces, seed=cfg.seed)
        me = body.data
        ok = len(me.polygons) > cfg.retopology_faces * 0.5 and open_edge_count(me) == 0
    except RuntimeError:
        ok = False
    if not ok:
        log("ATTENTION : retopologie QuadriFlow impossible, maillage voxel conservé")
        failed = body.data
        body.data = backup
        if failed is not backup:
            bpy.data.meshes.remove(failed)
        backup.name = cfg.name + "_Body"
        return
    bpy.data.meshes.remove(backup)
    me.name = cfg.name + "_Body"
    quads = sum(1 for p in me.polygons if len(p.vertices) == 4)
    log(f"Retopologie : {len(me.vertices)} sommets, {len(me.polygons)} faces dont {quads} quads")


def cut_mouth(cfg, A, body, coll):
    """Fend la gueule par un booléen : la mandibule devient mobile.

    Retourne un tableau booléen (par sommet) marquant l'intérieur de la gueule.
    Une lame très fine peut pincer la surface (arête non-manifold, fatale au skinning
    automatique) : on essaie donc plusieurs épaisseurs et on garde la première propre.
    """
    source = body.data
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    f0, f1, w = A.mouth_corner_f, 0.46, 0.16          # de la commissure jusqu'au-delà de la truffe
    best = None                                       # (arêtes ouvertes, maillage, intérieur, nb faces)

    for half in (0.0015, 0.0020, 0.0025, 0.0030, 0.0040):
        corners = [(x, f, A.mouth_u + du) for du in (-half, half) for f in (f0, f1) for x in (-w, w)]
        verts = [tuple(A.head(f, u, x)) for x, f, u in corners]
        cm = bpy.data.meshes.new(cfg.name + "_MouthCutter")
        cm.from_pydata(verts, [], faces)
        bm = bmesh.new()
        bm.from_mesh(cm)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(cm)
        bm.free()
        cutter = bpy.data.objects.new(cfg.name + "_MouthCutter", cm)
        coll.objects.link(cutter)

        body.data = source.copy()
        mod = body.modifiers.new("MouthCut", 'BOOLEAN')
        mod.operation = 'DIFFERENCE'
        mod.object = cutter
        pick_enum(mod, "solver", ("EXACT",))
        me = apply_modifiers(body)
        bpy.data.objects.remove(cutter)
        bpy.data.meshes.remove(cm)

        # Faces créées par la lame = faces dont le centre touche la surface de la lame.
        bvh = BVHTree.FromPolygons(verts, faces)
        inner = np.zeros(len(me.vertices), dtype=bool)
        n_faces = 0
        for poly in me.polygons:
            hit = bvh.find_nearest(poly.center)
            if hit[0] is not None and hit[3] < 2e-4:
                poly.material_index = 1
                n_faces += 1
                for vi in poly.vertices:
                    inner[vi] = True
        # Les n-gones laissés par le booléen sont triangulés, puis on contrôle la topologie.
        bm = bmesh.new()
        bm.from_mesh(me)
        ngons = [f for f in bm.faces if len(f.verts) > 4]
        if ngons:
            bmesh.ops.triangulate(bm, faces=ngons)
        open_edges = sum(1 for e in bm.edges if not e.is_manifold)
        bm.to_mesh(me)
        bm.free()
        me.update()

        valid = n_faces > 0 and len(me.vertices) > len(source.vertices) * 0.8
        if valid and (best is None or open_edges < best[0]):
            if best is not None:
                bpy.data.meshes.remove(best[1])
            best = (open_edges, me, inner, n_faces, half)
        else:
            body.data = source
            bpy.data.meshes.remove(me)
        if best is not None and best[0] == 0:
            break

    if best is None or best[0] > 0:
        # Aucune découpe propre : on garde la peau intacte (la mâchoire bougera sans s'ouvrir).
        log("ATTENTION : découpe de la gueule abandonnée, peau conservée intacte")
        body.data = source
        if best is not None:
            bpy.data.meshes.remove(best[1])
        return np.zeros(len(source.vertices), dtype=bool)
    open_edges, me, inner, n_faces, half = best
    body.data = me
    bpy.data.meshes.remove(source)
    me.name = cfg.name + "_Body"
    log(f"Gueule découpée : lame de {half * 2000:.0f} mm, {n_faces} faces internes, topologie propre")
    return inner


def build_accessories(cfg, A, body, coll):
    """Yeux, truffe, griffes et dents : objets rigides, liés à un os par groupe de sommets."""
    H = A.head_matrix()
    me = body.data
    bvh = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    out = {}

    # ---- Yeux : petits, enfoncés dans l'orbite (placés par lancer de rayon).
    #      Le pôle de la sphère vise le regard : l'attribut « grad » dessine pupille / iris.
    mb = MeshBuilder()
    x, f, u = A.eye
    outward = (V((1.0, 0.0, 0.0)) * 0.72 + A.head_f * 0.58 + A.head_u * 0.38).normalized()
    target = A.head(f, u, x)
    hit = bvh.ray_cast(target + outward * 0.3, -outward)[0] or target
    A.eye_center = hit - outward * (A.eye_radius * 0.50)
    A.eye_dir = outward
    gaze = Matrix.Identity(3)
    gaze.col[2] = outward
    gaze.col[0] = outward.cross(V((0.0, 0.0, 1.0))).normalized()
    gaze.col[1] = outward.cross(gaze.col[0]).normalized()
    mark = mb.mark()
    mb.ellipsoid(A.eye_center, (A.eye_radius,) * 3, gaze, seg=24, rings=16, tag="eye.L", gradient=True)
    mb.mirror_x(mark)
    out["eyes"] = mb.to_object(cfg.name + "_Eyes", coll)

    # ---- Truffe : large, humide
    mb = MeshBuilder()
    mb.ellipsoid(A.head(A.nose[0] - 0.004, A.nose[1]), (0.054, 0.024, 0.034), H, seg=20, rings=12, tag="snout")
    out["nose"] = mb.to_object(cfg.name + "_Nose", coll)

    # ---- Griffes : longues et peu courbées à l'avant (fouissage), courtes à l'arrière
    mb = MeshBuilder()
    mark = mb.mark()
    for prefix, toes, length in (("front", A.front_toes, A.front_claw_len), ("hind", A.hind_toes, A.hind_claw_len)):
        for i, (base, tip) in enumerate(toes):
            k = 1.0 - 0.14 * abs(i - 2)                        # griffes centrales plus longues
            b, start, down = A.claw_frame(base, tip)
            mb.horn(b, start, down, length * k, 0.0105 * k if prefix == "front" else 0.0090 * k,
                    bend=0.95, tag=f"{prefix}_claw_{i + 1}.L")
    mb.mirror_x(mark)
    out["claws"] = mb.to_object(cfg.name + "_Claws", coll)

    # ---- Dents et langue : cachées dans la chair gueule fermée, révélées quand la mâchoire s'ouvre
    mb = MeshBuilder()
    up, dn, back = A.head_u, -A.head_u, -A.head_f
    mu = A.mouth_u
    mark = mb.mark()
    mb.horn(A.head(0.285, mu + 0.004, 0.026), dn, back, 0.028, 0.0078, 0.35, tag="snout")           # canine sup.
    mb.horn(A.head(0.268, mu - 0.004, 0.022), up, back, 0.026, 0.0068, 0.30, tag="jaw")             # canine inf.
    for k in range(3):                                                                               # incisives
        mb.horn(A.head(0.318 - 0.004 * k, mu + 0.004, 0.005 + 0.006 * k), dn, back, 0.011, 0.0034, 0.1, seg=6, rings=4, tag="snout")
        mb.horn(A.head(0.300 - 0.004 * k, mu - 0.004, 0.004 + 0.005 * k), up, back, 0.009, 0.0030, 0.1, seg=6, rings=4, tag="jaw")
    for k in range(4):                                                                               # molaires
        mb.horn(A.head(0.246 - 0.022 * k, mu + 0.004, 0.032 + 0.003 * k), dn, back, 0.009, 0.0068, 0.05, seg=6, rings=3, tag="snout")
        mb.horn(A.head(0.240 - 0.022 * k, mu - 0.004, 0.029 + 0.003 * k), up, back, 0.008, 0.0062, 0.05, seg=6, rings=3, tag="jaw")
    mb.mirror_x(mark)
    out["teeth"] = mb.to_object(cfg.name + "_Teeth", coll)

    mb = MeshBuilder()
    mb.ellipsoid(A.head(0.215, mu + 0.006), (0.027, 0.078, 0.008), H, seg=16, rings=12, tag="jaw")
    out["tongue"] = mb.to_object(cfg.name + "_Tongue", coll)

    # ---- Vibrisses : quelques crins clairs de part et d'autre du museau
    mb = MeshBuilder()
    rng = np.random.default_rng(cfg.seed + 3)
    mark = mb.mark()
    for _ in range(6):
        root = bvh.find_nearest(A.head(0.20 + 0.08 * rng.random(), mu + 0.030 + 0.045 * rng.random(), 0.10))[0]
        aim = (V((1.0, 0.0, 0.0)) + A.head_f * (0.35 * rng.random() - 0.05) - A.head_u * (0.25 * rng.random())).normalized()
        droop = (-A.head_u - aim * aim.dot(-A.head_u)).normalized()
        mb.horn(root - aim * 0.004, aim, droop, 0.05 + 0.04 * rng.random(), 0.00035, 0.40, seg=4, rings=8, squash=1.0, tag="snout")
    mb.mirror_x(mark)
    out["whiskers"] = mb.to_object(cfg.name + "_Whiskers", coll)
    return out


# =============================================================================
# 5. RIG    return out


# =============================================================================
# 5. RIG
# =============================================================================
BONE_SETS = {            # collections d'os : (nom affiché, visible)
    "DEF": ("Deform", True), "BODY": ("Corps (FK)", True), "FACE": ("Face", True),
    "IK": ("Membres IK", True), "FK": ("Membres FK", False), "DIGIT": ("Doigts et griffes", True),
    "MCH": ("Mecanique", False),
}


def pole_angle(base_head, base_tail, base_x, ik_tail, pole):
    """Angle de pôle pour que la chaîne IK garde exactement sa pose de repos."""
    axis = base_tail - base_head
    pole_normal = (ik_tail - base_head).cross(pole - base_head)
    projected = pole_normal.cross(axis)
    angle = base_x.angle(projected)
    if base_x.cross(projected).angle(axis) < 1.0:
        angle = -angle
    return angle


def build_rig(cfg, A, coll, widgets):
    """Crée l'armature complète. Retourne (objet armature, description des membres)."""
    arm = bpy.data.armatures.new(cfg.name + "_Rig")
    rig = bpy.data.objects.new(cfg.name + "_Rig", arm)
    coll.objects.link(rig)
    rig.show_in_front = True
    arm.display_type = 'OCTAHEDRAL'
    select_only(rig)
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.edit_bones
    sets = {}             # os -> liste de collections
    shapes = {}           # os -> (widget, échelle)
    limbs = []            # description de chaque membre pour les contraintes

    def bone(name, head, tail, parent=None, connect=False, deform=False, sets_=("DEF",), up=None, shape=None):
        b = eb.new(name)
        b.head, b.tail = V(head), V(tail)
        if parent:
            b.parent = eb[parent]
            b.use_connect = connect
        b.use_deform = deform
        axis = (b.tail - b.head).normalized()
        b.align_roll(up or (V((0, -1, 0)) if abs(axis.z) > 0.8 else V((0, 0, 1))))
        sets[name] = sets_
        if shape:
            shapes[name] = shape
        return b

    # ---------------- Racine et corps ----------------
    bone("root", (0, 0, 0), (0, 0.45, 0), sets_=("BODY",), shape=("root", 1.0))
    bone("cog", A.cog, A.cog + V((0, -0.30, 0)), "root", sets_=("BODY",), shape=("cube", 1.0))
    bone("pelvis", A.hips, A.tail[0], "cog", deform=True, sets_=("DEF", "BODY"), shape=("circle", 1.3))
    for i in range(3):
        bone(f"tail_{i + 1:02d}", A.tail[i], A.tail[i + 1], "pelvis" if i == 0 else f"tail_{i:02d}",
             connect=True, deform=True, sets_=("DEF", "BODY"), shape=("circle", 1.0))
    names = ["spine_01", "spine_02", "spine_03", "chest"]
    for i, n in enumerate(names):
        bone(n, A.spine[i], A.spine[i + 1], "cog" if i == 0 else names[i - 1], connect=i > 0,
             deform=True, sets_=("DEF", "BODY"), shape=("circle", 1.45))
    bone("neck_01", A.neck[0], A.neck[1], "chest", True, True, ("DEF", "BODY"), shape=("circle", 1.3))
    bone("neck_02", A.neck[1], A.neck[2], "neck_01", True, True, ("DEF", "BODY"), shape=("circle", 1.1))

    # ---------------- Tête et face ----------------
    bone("head", A.atlas, A.head(0.15, 0.00), "neck_02", True, True, ("DEF", "BODY"), shape=("circle", 1.9))
    bone("snout", A.head(0.17, -0.075), A.head(0.33, -0.128), "head", deform=True, sets_=("DEF", "FACE"), shape=("circle", 0.6))
    bone("jaw", A.head(0.03, -0.150), A.head(0.30, -0.182), "head", deform=True, sets_=("DEF", "FACE"), shape=("jaw", 1.0))
    for sfx, s in ((".L", 1.0), (".R", -1.0)):
        bone("ear" + sfx, A.head(-0.016, 0.095, 0.108 * s), A.head(-0.006, 0.195, 0.146 * s), "head",
             deform=True, sets_=("DEF", "FACE"), up=-A.head_f, shape=("circle", 0.9))
        c = V((A.eye_center.x * s, A.eye_center.y, A.eye_center.z))
        d = V((A.eye_dir.x * s, A.eye_dir.y, A.eye_dir.z))
        bone("eye" + sfx, c, c + d * 0.05, "head", deform=True, sets_=("FACE",), up=A.head_u, shape=("circle", 0.5))

    # ---------------- Membres : triple chaîne DEF / FK / IK ----------------
    def limb(prefix, sfx, s, parent, joints, names3, ball, tip, toes, claw_len, pole_sign):
        P = (lambda v: V((v.x * s, v.y, v.z)))
        j = [P(p) for p in joints] + [P(ball)]                    # 4 points -> 3 os
        for kind, tag, deform, st in (("", "", True, ("DEF",)), ("_fk", "fk", False, ("FK",)), ("_ik", "ik", False, ("MCH",))):
            for i, n in enumerate(names3):
                par = parent if i == 0 else names3[i - 1] + kind + sfx
                shape = ("circle", 1.25 if i < 2 else 1.6) if tag == "fk" else None
                bone(n + kind + sfx, j[i], j[i + 1], par, connect=i > 0, deform=deform, sets_=st, shape=shape)
        # Contrôleur IK : pivot au bout des doigts (rotation X = lever du talon sans glisser).
        ctrl = f"{prefix}_paw_ik{sfx}"
        bone(ctrl, P(tip), P(tip) + V((0, 0.26, 0)), "root", sets_=("IK",), shape=("paw", 1.0))
        hand_ik = eb[names3[2] + "_ik" + sfx]
        hand_ik.use_connect = False
        hand_ik.parent = eb[ctrl]                                 # la main IK suit le contrôleur
        # Cible de pôle placée dans le plan du membre, du côté où plie l'articulation.
        root_p, mid_p, end_p = j[0], j[1], j[2]
        axis = (end_p - root_p).normalized()
        bend_dir = (mid_p - (root_p + axis * (mid_p - root_p).dot(axis))).normalized()
        pole_p = mid_p + bend_dir * 0.65
        pole = f"{prefix}_pole{sfx}"
        bone(pole, pole_p, pole_p + V((0, 0.10 * pole_sign, 0)), "root", sets_=("IK",), shape=("diamond", 1.0))
        base = eb[names3[0] + "_ik" + sfx]
        ang = pole_angle(base.head.copy(), base.tail.copy(), base.x_axis.copy(), eb[names3[1] + "_ik" + sfx].tail.copy(), pole_p)
        # Doigts (déforment la peau) et griffes (os dédié, maillage rigide).
        hand = names3[2] + sfx
        for i, (tb, tt) in enumerate(toes):
            tn = f"{prefix}_toe_{i + 1}{sfx}"
            bone(tn, P(tb), P(tt), hand, deform=True, sets_=("DEF", "DIGIT"), up=V((0, 0, 1)), shape=("circle", 0.8))
            cb, cs, cd = A.claw_frame(tb, tt)
            k = 1.0 - 0.14 * abs(i - 2)
            ct = A.claw_point(cb, cs, cd, claw_len * k, 0.95, 1.0)
            bone(f"{prefix}_claw_{i + 1}{sfx}", P(cb), P(ct), tn, deform=True, sets_=("DIGIT",), up=V((0, 0, 1)))
        limbs.append(dict(prefix=prefix, sfx=sfx, names=names3, ctrl=ctrl, pole=pole, pole_angle=ang))

    for sfx, s in ((".L", 1.0), (".R", -1.0)):
        P = (lambda v, s=s: V((v.x * s, v.y, v.z)))
        bone("scapula" + sfx, P(A.scap_top), P(A.shoulder), "chest", deform=True, sets_=("DEF", "BODY"), shape=("circle", 0.7))
        limb("front", sfx, s, "scapula" + sfx, (A.shoulder, A.elbow, A.wrist), ("upper_arm", "forearm", "hand"),
             A.f_ball, A.f_tip, A.front_toes, A.front_claw_len, pole_sign=1.0)
        limb("hind", sfx, s, "pelvis", (A.hip, A.knee, A.ankle), ("thigh", "shin", "foot"),
             A.h_ball, A.h_tip, A.hind_toes, A.hind_claw_len, pole_sign=-1.0)

    bpy.ops.object.mode_set(mode='OBJECT')

    # ---------------- Collections d'os ----------------
    bcolls = {}
    for key, (label, visible) in BONE_SETS.items():
        bc = arm.collections.new(label)
        bc.is_visible = visible
        bcolls[key] = bc
    for name, keys in sets.items():
        for key in keys:
            bcolls[key].assign(arm.bones[name])

    # ---------------- Pose : modes de rotation, formes, couleurs ----------------
    palette = {"BODY": 'THEME09', "FACE": 'THEME03', "IK": 'THEME01', "FK": 'THEME04', "DIGIT": 'THEME07'}
    for pb in rig.pose.bones:
        pb.rotation_mode = 'XYZ'
        keys = sets[pb.name]
        for key in ("IK", "FK", "FACE", "DIGIT", "BODY"):
            if key in keys:
                pb.color.palette = palette[key]
                break
        if pb.name in shapes:
            wname, scale = shapes[pb.name]
            pb.custom_shape = widgets[wname]
            pb.custom_shape_scale_xyz = (scale, scale, scale)
            if wname in ("root", "cube", "paw", "diamond"):
                pb.use_custom_shape_bone_size = False

    # ---------------- Contraintes IK/FK ----------------
    root = rig.pose.bones["root"]
    for L in limbs:
        sfx, (n0, n1, n2) = L["sfx"], L["names"]
        prop = f"IK_{L['prefix']}{sfx}"
        root[prop] = 1.0                                           # 1 = IK, 0 = FK
        root.id_properties_ui(prop).update(min=0.0, max=1.0, soft_min=0.0, soft_max=1.0,
                                           description="Bascule IK (1) / FK (0) du membre")
        ik = rig.pose.bones[n1 + "_ik" + sfx].constraints.new('IK')
        ik.target, ik.subtarget = rig, n2 + "_ik" + sfx
        ik.pole_target, ik.pole_subtarget = rig, L["pole"]
        ik.pole_angle = L["pole_angle"]
        ik.chain_count = 2
        ik.use_stretch = False
        for i, n in enumerate((n0, n1, n2)):
            pb = rig.pose.bones[n + sfx]
            kind = 'COPY_ROTATION' if i == 2 else 'COPY_TRANSFORMS'
            c_fk = pb.constraints.new(kind)
            c_fk.name, c_fk.target, c_fk.subtarget = "FK", rig, n + "_fk" + sfx
            c_ik = pb.constraints.new(kind)
            c_ik.name, c_ik.target, c_ik.subtarget = "IK", rig, n + "_ik" + sfx
            drv = c_ik.driver_add("influence").driver                # influence pilotée par la propriété
            drv.type = 'AVERAGE'
            var = drv.variables.new()
            var.name, var.type = "ik", 'SINGLE_PROP'
            var.targets[0].id = rig
            var.targets[0].data_path = f'pose.bones["root"]["{prop}"]'

    # Limite d'ouverture de la mâchoire (rotation X locale négative = ouverture).
    lim = rig.pose.bones["jaw"].constraints.new('LIMIT_ROTATION')
    lim.owner_space = 'LOCAL'
    lim.use_limit_x, lim.min_x, lim.max_x = True, math.radians(-42.0), math.radians(2.0)
    lim.use_limit_y = lim.use_limit_z = True
    lim.min_y = lim.max_y = lim.min_z = lim.max_z = 0.0

    calibrate_ik(rig, limbs)
    log(f"Rig : {len(arm.bones)} os, dont {sum(1 for b in arm.bones if b.use_deform)} déformants")
    return rig, limbs


def rest_error(rig, bone_names):
    """Écart maximal entre pose courante et pose de repos (doit rester nul contraintes actives)."""
    bpy.context.view_layer.update()
    err = 0.0
    for n in bone_names:
        pb = rig.pose.bones[n]
        diff = pb.matrix - pb.bone.matrix_local
        err = max(err, max(abs(x) for row in diff for x in row))
    return err


def calibrate_ik(rig, limbs):
    """Vérifie que l'IK ne déplace pas la pose de repos ; corrige l'angle de pôle si besoin."""
    worst = 0.0
    for L in limbs:
        names = [n + L["sfx"] for n in L["names"]]
        con = rig.pose.bones[L["names"][1] + "_ik" + L["sfx"]].constraints["IK"]
        err = rest_error(rig, names)
        if err > 2e-3:                                   # formule en défaut : recherche par quarts de tour
            best = (err, con.pole_angle)
            for k in (1, 2, 3):
                con.pole_angle = L["pole_angle"] + k * math.pi / 2.0
                e = rest_error(rig, names)
                if e < best[0]:
                    best = (e, con.pole_angle)
            con.pole_angle = best[1]
            err = rest_error(rig, names)
        worst = max(worst, err)
    log(f"IK calibré : écart max à la pose de repos = {worst:.5f}")
    return worst


def build_widgets(cfg, coll):
    """Formes filaires des contrôleurs (collection masquée)."""
    def wire(name, verts, edges):
        me = bpy.data.meshes.new(f"{cfg.name}_WGT_{name}")
        me.from_pydata(verts, edges, [])
        ob = bpy.data.objects.new(me.name, me)
        coll.objects.link(ob)
        return ob

    n = 24
    ring = [(math.cos(2 * math.pi * i / n), 0.0, math.sin(2 * math.pi * i / n)) for i in range(n)]
    loop = [(i, (i + 1) % n) for i in range(n)]
    cube_v = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    cube_e = [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]
    w = {}
    w["circle"] = wire("circle", [(x * 0.5, 0.5, z * 0.5) for x, _, z in ring], loop)
    w["root"] = wire("root", [(x * 0.75, z * 0.75, 0.0) for x, _, z in ring], loop)
    w["cube"] = wire("cube", [(x * 0.34, y * 0.22, z * 0.26) for x, y, z in cube_v], cube_e)
    w["paw"] = wire("paw", [(x * 0.11, 0.12 + y * 0.15, z * 0.012) for x, y, z in cube_v], cube_e)
    w["diamond"] = wire("diamond", [(0.05, 0, 0), (-0.05, 0, 0), (0, 0.05, 0), (0, -0.05, 0), (0, 0, 0.05), (0, 0, -0.05)],
                        [(0, 2), (2, 1), (1, 3), (3, 0), (0, 4), (4, 1), (1, 5), (5, 0), (2, 4), (4, 3), (3, 5), (5, 2)])
    w["jaw"] = wire("jaw", [(-0.20, 1.0, 0.0), (0.20, 1.0, 0.0), (0.28, 0.45, 0.0), (-0.28, 0.45, 0.0)],
                    [(0, 1), (1, 2), (2, 3), (3, 0)])
    return w


def skin(cfg, body, accessories, rig):
    """Skinning : poids automatiques (bone heat) pour la peau, liaison rigide pour les accessoires."""
    arm = rig.data
    # Les os purement « accessoires » ne doivent pas attirer la peau.
    rigid_only = [b for b in arm.bones if b.name.startswith(("eye", "front_claw", "hind_claw"))]
    for b in rigid_only:
        b.use_deform = False
    select_only(body, rig)
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    for b in rigid_only:
        b.use_deform = True

    me = body.data
    weighted = sum(1 for v in me.vertices if any(g.weight > 1e-4 for g in v.groups))
    if weighted < len(me.vertices) * 0.98:
        log(f"Bone heat incomplet ({weighted}/{len(me.vertices)}) -> poids de secours par proximité")
        proximity_weights(body, rig)
    else:
        log(f"Automatic Weights : {weighted}/{len(me.vertices)} sommets pondérés, {len(body.vertex_groups)} groupes")

    if cfg.corrective_smooth:
        cs = body.modifiers.new("CorrectiveSmooth", 'CORRECTIVE_SMOOTH')
        cs.iterations = 6
        cs.factor = 0.6
        cs.smooth_type = 'LENGTH_WEIGHTED'

    for ob in accessories.values():                    # groupes déjà posés par le MeshBuilder
        ob.parent = rig
        mod = ob.modifiers.new("Armature", 'ARMATURE')
        mod.object = rig


def proximity_weights(body, rig):
    """Solution de repli si le bone heat échoue : pondération par distance aux os."""
    me = body.data
    bones = [b for b in rig.data.bones if b.use_deform and not b.name.startswith(("eye", "front_claw", "hind_claw"))]
    co = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    dist = np.empty((len(bones), len(co)), np.float32)
    for i, b in enumerate(bones):
        a, c = np.array(b.head_local), np.array(b.tail_local)
        ab = c - a
        t = np.clip(((co - a) @ ab) / max(float(ab @ ab), 1e-9), 0.0, 1.0)
        dist[i] = np.linalg.norm(co - (a + t[:, None] * ab), axis=1)
    w = np.exp(-((dist - dist.min(axis=0)) / 0.06) ** 2)
    w /= w.sum(axis=0)
    for i, b in enumerate(bones):
        vg = body.vertex_groups.get(b.name) or body.vertex_groups.new(name=b.name)
        for vi in np.nonzero(w[i] > 0.02)[0]:
            vg.add([int(vi)], float(w[i, vi]), 'REPLACE')
    if not any(m.type == 'ARMATURE' for m in body.modifiers):
        body.parent = rig
        body.modifiers.new("Armature", 'ARMATURE').object = rig


# =============================================================================
# 6. FOURRURE — cartes par région, poils guides, particules, dynamique
# =============================================================================
# Par os déformant : longueur du poil (m), relevé (°), direction d'écoulement, clarté, pointe dorée.
# La peau héritant des poids des os, ces valeurs se fondent d'une région à l'autre.
FUR_REGIONS = (
    # préfixe      long.   relevé  écoulement       clarté  pointes claires
    ("snout",      0.009,   8.0,   "head_back",      0.95,  0.20),
    ("jaw",        0.026,  20.0,   "head_down",      0.70,  0.30),
    ("ear",        0.028,  32.0,   "ear_tip",        0.38,  0.35),
    ("head",       0.055,  28.0,   "head_back",      0.50,  0.30),
    ("neck",       0.100,  36.0,   "body",           0.52,  0.70),
    ("chest",      0.120,  38.0,   "body",           0.55,  0.70),
    ("spine",      0.110,  34.0,   "body",           0.55,  0.60),
    ("pelvis",     0.105,  34.0,   "body",           0.52,  0.55),
    ("tail",       0.050,  30.0,   "tail",           0.22,  0.10),
    ("scapula",    0.115,  36.0,   "body",           0.52,  0.70),
    ("upper_arm",  0.095,  32.0,   "leg_upper",      0.36,  0.40),
    ("forearm",    0.065,  28.0,   "leg",            0.22,  0.10),
    ("hand",       0.028,  20.0,   "paw",            0.16,  0.05),
    ("front_toe",  0.012,  12.0,   "paw",            0.14,  0.00),
    ("thigh",      0.100,  32.0,   "leg_upper",      0.38,  0.40),
    ("shin",       0.070,  28.0,   "leg",            0.22,  0.10),
    ("foot",       0.028,  20.0,   "paw",            0.16,  0.05),
    ("hind_toe",   0.012,  12.0,   "paw",            0.14,  0.00),
)


def fur_flows(A):
    """Directions d'écoulement du pelage au repos (le poil tombe vers le bas et l'arrière)."""
    return {
        "body": V((0.0, 0.55, -0.83)).normalized(),
        "leg_upper": V((0.0, 0.30, -0.95)).normalized(),
        "leg": V((0.0, 0.12, -0.99)).normalized(),
        "paw": V((0.0, -0.72, -0.69)).normalized(),
        "tail": V((0.0, 0.70, -0.70)).normalized(),
        "head_back": (-A.head_f * 0.92 + V((0, 0, -0.25))).normalized(),
        "head_down": (-A.head_f * 0.55 + V((0, 0, -0.85))).normalized(),
        "ear_tip": A.head_u.copy(),
    }


def build_fur_maps(cfg, A, body, mouth_inner):
    """Calcule, par sommet, densité / longueur / relevé / écoulement / teinte du pelage."""
    me = body.data
    nv = len(me.vertices)
    co = np.empty(nv * 3, np.float32)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    no = np.empty(nv * 3, np.float32)
    me.vertices.foreach_get("normal", no)
    no = no.reshape(-1, 3)

    # ---- Valeurs par région, mélangées par les poids de skinning
    flows = fur_flows(A)
    params = {}
    for vg in body.vertex_groups:
        for prefix, length, lift, flow, light, gold in FUR_REGIONS:
            if vg.name.startswith(prefix):
                params[vg.index] = (length, lift, np.array(flows[flow]), light, gold, prefix)
                break
    length = np.zeros(nv, np.float32)
    lift = np.zeros(nv, np.float32)
    flow = np.zeros((nv, 3), np.float32)
    light = np.zeros(nv, np.float32)
    gold = np.zeros(nv, np.float32)
    total = np.zeros(nv, np.float32)
    region_w = {k: np.zeros(nv, np.float32) for k in ("face", "paw", "torso")}
    for v in me.vertices:
        for g in v.groups:
            p = params.get(g.group)
            if p is None or g.weight <= 0.0:
                continue
            w, i = g.weight, v.index
            length[i] += w * p[0]; lift[i] += w * p[1]; flow[i] += w * p[2]
            light[i] += w * p[3]; gold[i] += w * p[4]; total[i] += w
            if p[5] in ("snout", "jaw", "head", "ear"):
                region_w["face"][i] += w
            elif p[5] in ("hand", "foot", "front_toe", "hind_toe"):
                region_w["paw"][i] += w
            elif p[5] in ("chest", "spine", "pelvis", "scapula", "neck"):
                region_w["torso"][i] += w
    total = np.maximum(total, 1e-6)
    length /= total; lift /= total; light /= total; gold /= total
    for k in region_w:
        region_w[k] /= total
    flow = normalize_rows(flow)
    face, paw, torso = region_w["face"], region_w["paw"], region_w["torso"]

    # ---- Modulations anatomiques
    x, y, z = co[:, 0], co[:, 1], co[:, 2]
    hump = np.exp(-((y + 0.42) / 0.34) ** 2 - ((z - 1.25) / 0.26) ** 2) * torso       # garrot : poil long et clair
    length *= 1.0 + 0.35 * hump
    lift += 3.0 * hump
    gold = np.clip(gold + 0.25 * hump, 0.0, 1.0)
    belly = smoothstep(0.2, 0.7, -no[:, 2]) * torso                                    # ventre : poil pendant
    length *= 1.0 + 0.20 * belly
    back = smoothstep(0.3, 0.9, no[:, 2]) * torso                                      # dos décoloré par le soleil
    light = light + 0.08 * back - 0.12 * belly
    nose_p = np.array(A.head(*A.nose))
    d_nose = np.linalg.norm(co - nose_p, axis=1)
    length = np.where(face > 0.5, length * (0.22 + 0.78 * smoothstep(0.04, 0.22, d_nose)), length)
    rel = co - np.array(A.atlas)
    head_fwd, head_up = rel @ np.array(A.head_f), rel @ np.array(A.head_u)
    jowl = face * smoothstep(0.04, 0.13, -head_up) * smoothstep(0.22, 0.10, head_fwd)
    length *= 1.0 + 0.80 * jowl                                                        # collerette des joues
    muzzle_light = face * smoothstep(0.17, 0.06, d_nose)
    light = light + 0.20 * muzzle_light                                                # museau fauve clair
    lower_leg = smoothstep(0.45, 0.10, z) * (1.0 - torso)
    light = light - 0.05 * lower_leg

    # ---- Densité : zones glabres (truffe, yeux, intérieur de la gueule, coussinets)
    density = np.ones(nv, np.float32)
    density[d_nose < 0.040] = 0.0
    for sx in (1.0, -1.0):
        eye = np.array((A.eye_center.x * sx, A.eye_center.y, A.eye_center.z))
        d_eye = np.linalg.norm(co - eye, axis=1)
        density[d_eye < A.eye_radius * 1.35] = 0.0
        length = np.where(d_eye < 0.06, length * (0.12 + 0.88 * smoothstep(0.022, 0.06, d_eye)), length)
        light = light - 0.20 * smoothstep(0.055, 0.018, d_eye)                           # tour de l'oeil sombre
    density[mouth_inner] = 0.0
    density[(paw > 0.4) & (no[:, 2] < -0.55) & (z < 0.03)] = 0.0

    length = np.clip(length, 0.004, 0.20)
    light = np.clip(light, 0.05, 1.0)
    gold = np.clip(gold, 0.0, 1.0)

    # ---- Stockage sur le maillage : « fur_density » pilote les enfants (retouchable en Weight Paint),
    #      « fur_length » sert de contrôle visuel de la carte de longueur.
    lmax = float(length.max())
    for name, values in (("fur_density", density), ("fur_length", length / lmax)):
        vg = body.vertex_groups.get(name) or body.vertex_groups.new(name=name)
        buckets = {}
        for i, val in enumerate(np.round(values, 2)):
            buckets.setdefault(float(val), []).append(i)
        for val, idx in buckets.items():
            vg.add(idx, val, 'REPLACE')
    # Teinte par coin de face en 8 bits : seul format transmis aux poils par Cycles ET EEVEE.
    loops = np.empty(len(me.loops), np.int32)
    me.loops.foreach_get("vertex_index", loops)
    rgba = np.ones((len(loops), 4), np.float32)
    rgba[:, 0] = light[loops]          # R = clarté du poil
    rgba[:, 1] = gold[loops]           # G = part de pointe dorée
    rgba[:, 2] = density[loops]        # B = peau couverte de poils (1) ou glabre (0)
    attr = me.color_attributes.get("fur_tint") or me.color_attributes.new("fur_tint", 'BYTE_COLOR', 'CORNER')
    attr.data.foreach_set("color", rgba.reshape(-1))
    flt = me.attributes.get("fur_len") or me.attributes.new("fur_len", 'FLOAT', 'POINT')      # pour la carte « Mask »
    flt.data.foreach_set("value", (length / lmax).astype(np.float32))
    me.update()
    log(f"Cartes de pelage : longueur {length.min() * 100:.1f}-{lmax * 100:.1f} cm, "
        f"{int((density < 0.5).sum())} sommets glabres")
    return dict(co=co, no=no, density=density, length=length, lift=lift, flow=flow, face=face, paw=paw)


def generate_guides(cfg, layer, body, maps, rng):
    """Poils guides d'une couche : tableau (n, points, 3) en espace objet.

    Chaque poil part couché dans le sens d'écoulement de sa région, relevé d'un angle,
    puis se recourbe sous son poids et se recouche le long du corps.
    """
    me = body.data
    me.calc_loop_triangles()
    nt = len(me.loop_triangles)
    tri = np.empty(nt * 3, np.int32)
    me.loop_triangles.foreach_get("vertices", tri)
    tri = tri.reshape(-1, 3)
    area = np.empty(nt, np.float32)
    me.loop_triangles.foreach_get("area", area)

    # Racines : tirage proportionnel à l'aire x densité, position barycentrique aléatoire.
    # ... et renforcé là où le poil est ras (museau, pattes) pour que la peau ne transparaisse pas.
    boost = np.clip(0.07 / maps["length"], 1.0, 3.5)
    w = area.astype(np.float64) * (maps["density"] * boost)[tri].mean(axis=1)
    idx = rng.choice(nt, size=layer.guides, p=w / w.sum())
    r1, r2 = np.sqrt(rng.random(layer.guides)), rng.random(layer.guides)
    bary = np.stack([1.0 - r1, r1 * (1.0 - r2), r1 * r2], axis=1).astype(np.float32)
    corner = tri[idx]

    def at_roots(values):
        v = values[corner]
        return (v * bary[:, :, None]).sum(axis=1) if v.ndim == 3 else (v * bary).sum(axis=1)

    root = at_roots(maps["co"])
    n = normalize_rows(at_roots(maps["no"]))
    flow = at_roots(maps["flow"])
    length = at_roots(maps["length"]) * layer.length_scale * np.clip(rng.normal(1.0, 0.16, layer.guides), 0.55, 1.5)
    lift = np.radians(np.clip(at_roots(maps["lift"]) + layer.lift + rng.normal(0.0, 9.0, layer.guides), 4.0, 80.0))

    # Direction initiale : écoulement projeté dans le plan tangent, désordonné, puis relevé.
    tangent = flow - n * (flow * n).sum(axis=1, keepdims=True)
    degenerate = np.linalg.norm(tangent, axis=1) < 1e-3
    tangent[degenerate] = np.cross(n[degenerate], (1.0, 0.0, 0.0))
    tangent = normalize_rows(tangent)
    bitangent = np.cross(n, tangent)
    tame = np.clip(length / 0.06, 0.35, 1.0)                       # un poil ras reste sage, un poil long s'ébouriffe
    swirl = (np.radians(rng.normal(0.0, layer.jitter, layer.guides)) * tame)[:, None]
    tangent = tangent * np.cos(swirl) + bitangent * np.sin(swirl)
    direction = normalize_rows(tangent * np.cos(lift)[:, None] + n * np.sin(lift)[:, None])

    k = cfg.guide_points
    seg = (length / (k - 1))[:, None]
    pts = np.empty((layer.guides, k, 3), np.float32)
    pts[:, 0] = root
    down = np.array((0.0, 0.0, -1.0), np.float32)
    weight = np.clip(length / 0.10, 0.2, 1.6)[:, None]             # un poil long plie davantage
    for i in range(1, k):
        pts[:, i] = pts[:, i - 1] + direction * seg
        direction = normalize_rows(direction + down * (layer.sag * weight) + tangent * layer.lay
                                   + rng.normal(0.0, layer.frizz, (layer.guides, 3)) * tame[:, None])
    return pts


def palette_ramp(nt, cfg, fac_socket):
    """Palette du pelage indexée par la clarté : brun-noir (pattes) -> brun (corps) -> fauve (museau)."""
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.elements[0].position, cr.elements[0].color = 0.10, (*cfg.fur_palette[0], 1.0)
    cr.elements[1].position, cr.elements[1].color = 1.00, (*cfg.fur_palette[2], 1.0)
    cr.elements.new(0.50).color = (*cfg.fur_palette[1], 1.0)
    nt.links.new(fac_socket, ramp.inputs["Fac"])
    return ramp.outputs["Color"]


def tint_channels(nt):
    """Attribut « fur_tint » de la peau : X = clarté, Y = pointes claires, Z = peau couverte de poils."""
    tint = nt.nodes.new("ShaderNodeAttribute")
    tint.attribute_type = 'GEOMETRY'
    tint.attribute_name = "fur_tint"
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tint.outputs["Vector"], sep.inputs["Vector"])
    return sep.outputs


def fur_material(cfg, layer, textures):
    """Shader de poil : couleur de base lue sur la peau (texture cuite), dégradée de la racine à la pointe."""
    mat, nt = new_material(f"{cfg.name}_{layer.name}")
    N, L = nt.nodes.new, nt.links.new
    out = N("ShaderNodeOutputMaterial")
    info = N("ShaderNodeHairInfo")
    chan = tint_channels(nt)
    if textures.get("Hair_BaseColor"):
        tex = N("ShaderNodeTexImage")                # échantillonnée avec l'UV de la peau à la racine du poil
        tex.image = textures["Hair_BaseColor"]
        base = tex.outputs["Color"]
    else:
        base = palette_ramp(nt, cfg, chan["X"])

    def grade(tip):                                  # racine sombre -> milieu -> pointe
        r = N("ShaderNodeValToRGB")
        cr = r.color_ramp
        cr.elements[0].position, cr.elements[0].color = 0.0, (0.040, 0.036, 0.032, 1.0)
        cr.elements[1].position, cr.elements[1].color = 1.0, (*tip, 1.0)
        cr.elements.new(0.55).color = (0.33, 0.33, 0.33, 1.0)
        L(info.outputs["Intercept"], r.inputs["Fac"])
        return r.outputs["Color"]

    tips = N("ShaderNodeMix")                        # pointes claires là où la carte le demande
    tips.data_type = 'RGBA'
    L(chan["Y"], socket(tips.inputs, "Factor_Float"))
    L(grade((layer.tip, layer.tip * 0.97, layer.tip * 0.93)), socket(tips.inputs, "A_Color"))
    L(grade(layer.frost), socket(tips.inputs, "B_Color"))
    mul = N("ShaderNodeMix")
    mul.data_type, mul.blend_type = 'RGBA', 'MULTIPLY'
    socket(mul.inputs, "Factor_Float").default_value = 1.0
    L(base, socket(mul.inputs, "A_Color"))
    L(socket(tips.outputs, "Result_Color"), socket(mul.inputs, "B_Color"))
    var = N("ShaderNodeMapRange")                    # variation d'un poil à l'autre x luminosité de la couche
    var.inputs["To Min"].default_value, var.inputs["To Max"].default_value = 0.75 * layer.gain, 1.25 * layer.gain
    L(info.outputs["Random"], var.inputs["Value"])
    hsv = N("ShaderNodeHueSaturation")
    L(socket(mul.outputs, "Result_Color"), hsv.inputs["Color"])
    L(var.outputs["Result"], hsv.inputs["Value"])

    hair = N("ShaderNodeBsdfHairPrincipled")
    pick_enum(hair, "parametrization", ("COLOR",))
    hair.inputs["Roughness"].default_value = 0.30
    hair.inputs["Radial Roughness"].default_value = 0.55
    hair.inputs["Coat"].default_value = 0.15
    hair.inputs["IOR"].default_value = 1.55
    hair.inputs["Random Roughness"].default_value = 0.25
    L(hsv.outputs["Color"], hair.inputs["Color"])
    L(info.outputs["Random"], hair.inputs["Random"])
    L(hair.outputs["BSDF"], out.inputs["Surface"])
    mat.diffuse_color = (*cfg.fur_palette[1], 1.0)
    return mat


def build_fur(cfg, A, body, maps, coll_groom, forces, textures):
    """Crée les couches de pelage : guides Python -> Curves -> Particle System Hair dynamique."""
    scene = bpy.context.scene
    rng = np.random.default_rng(cfg.seed)
    systems = []
    for layer in cfg.fur_layers:
        pts = generate_guides(cfg, layer, body, maps, rng)
        n, k = pts.shape[0], pts.shape[1]

        # 1) Toilettage stocké dans un objet Curves (re-sculptable avec les outils modernes).
        curves = bpy.data.hair_curves.new(f"{cfg.name}_{layer.name}")
        curves.add_curves([k] * n)
        curves.attributes["position"].data.foreach_set("vector", pts.reshape(-1))
        groom = bpy.data.objects.new(f"{cfg.name}_{layer.name}", curves)
        bpy.context.scene.collection.objects.link(groom)          # visible le temps de la conversion
        curves.surface = body

        # 2) Conversion en Particle System Hair (clés exactes, attachées aux faces de la peau).
        select_only(groom)
        bpy.ops.curves.convert_to_particle_system()
        bpy.context.scene.collection.objects.unlink(groom)
        coll_groom.objects.link(groom)
        psys = body.particle_systems[groom.name]
        st = psys.settings
        st.name = groom.name

        # 3) Enfants interpolés : c'est le pelage visible ; les guides portent la simulation.
        mat = fur_material(cfg, layer, textures)
        body.data.materials.append(mat)
        st.material = len(body.data.materials)
        st.child_type = 'INTERPOLATED'
        st.child_percent = layer.children_view
        st.rendered_child_count = layer.children_render
        st.virtual_parents = 0.0
        st.child_length = 1.0
        st.clump_factor = layer.clump
        st.clump_shape = layer.clump_shape
        st.use_clump_noise = layer.clump_size > 0.0
        st.clump_noise_size = max(layer.clump_size, 0.001)          # largeur des mèches, en mètres
        st.roughness_1, st.roughness_1_size = layer.rough, 0.35     # désordre uniforme
        st.roughness_2, st.roughness_2_size = layer.rough * 1.5, 1.0  # mèches rebelles
        st.roughness_endpoint, st.roughness_end_shape = layer.rough * 3.0, 1.5
        psys.vertex_group_density = "fur_density"
        psys.child_seed = cfg.seed
        # Forme du brin : épais à la racine, effilé à la pointe (diamètres en mm).
        st.radius_scale = 0.001
        st.root_radius, st.tip_radius = layer.root_mm, layer.tip_mm
        st.shape = 0.35
        st.use_close_tip = True
        st.use_hair_bspline = True
        st.display_step, st.render_step = 3, 4

        # 4) Hair Dynamics : inertie + réaction au vent.
        if cfg.hair_dynamics:
            psys.use_hair_dynamics = True
            cs = psys.cloth.settings
            cs.quality = cfg.dyn_quality
            cs.mass = layer.mass
            cs.bending_stiffness = layer.stiffness
            cs.bending_damping = layer.damping
            cs.air_damping = layer.air_drag
            cs.pin_stiffness = cfg.dyn_pin
            cs.internal_friction = 0.0
            st.bending_random = 0.25                                # raideur inégale d'un poil à l'autre
            ew = st.effector_weights
            ew.collection = forces                                  # seuls nos champs agissent
            ew.gravity = cfg.dyn_gravity
            ew.wind = 1.0
            ew.turbulence = 1.0
            psys.point_cache.frame_start = scene.frame_start
            psys.point_cache.frame_end = scene.frame_end
            # Les poils ras (museau, doigts) sont trop raides pour le solveur : on les épingle sur
            # toute leur longueur (poids 1 = point fixe), seuls les poils longs sont simulés.
            lengths = np.linalg.norm(np.diff(pts, axis=1), axis=2).sum(axis=1)
            pinned = 0
            for particle, length in zip(psys.particles, lengths):
                if length < cfg.dyn_min_length:
                    pinned += 1
                    for hk in particle.hair_keys:
                        hk.weight = 1.0
            log(f"  dynamique : {n - pinned} guides simulés, {pinned} épinglés (< {cfg.dyn_min_length * 100:.0f} cm)")
        else:
            st.effector_weights.all = 0.0     # sans dynamique, les champs déformeraient le toilettage en statique
        systems.append(psys)
        log(f"Pelage « {layer.name} » : {n} guides x {layer.children_render} enfants = "
            f"{n * layer.children_render:,} brins au rendu".replace(",", " "))
    body.show_instancer_for_render = True
    body.show_instancer_for_viewport = True
    return systems


def bake_hair_dynamics(body):
    """Précalcule le cache de chaque couche de pelage.

    « Bake All Dynamics » ignore les Hair Dynamics : il faut cuire chaque cache un par un.
    """
    select_only(body)
    for psys in body.particle_systems:
        if psys.use_hair_dynamics:
            with bpy.context.temp_override(object=body, active_object=body, point_cache=psys.point_cache):
                bpy.ops.ptcache.bake(bake=True)
            log(f"  cache « {psys.name} » : {psys.point_cache.info}")


# =============================================================================
# 7. MATÉRIAUX
# =============================================================================
def new_material(name):
    mat = bpy.data.materials.new(name)
    if mat.node_tree is None:           # Blender < 5.0 : les noeuds sont à activer
        mat.use_nodes = True
    mat.node_tree.nodes.clear()
    return mat, mat.node_tree


def principled(name, color, roughness=0.5, coat=0.0, subsurface=0.0):
    mat, nt = new_material(name)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    for key, val in (("Coat Weight", coat), ("Subsurface Weight", subsurface)):
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = val
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    mat.diffuse_color = (*color, 1.0)
    return mat


def skin_color(nt, cfg, chan):
    """Brun sombre sous le pelage (les interstices du poil ras restent invisibles), noir où la peau est nue."""
    furred = nt.nodes.new("ShaderNodeHueSaturation")
    furred.inputs["Value"].default_value = 0.55
    nt.links.new(palette_ramp(nt, cfg, chan["X"]), furred.inputs["Color"])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    socket(mix.inputs, "A_Color").default_value = (0.012, 0.010, 0.009, 1.0)      # truffe, lèvres, coussinets
    nt.links.new(chan["Z"], socket(mix.inputs, "Factor_Float"))
    nt.links.new(furred.outputs["Color"], socket(mix.inputs, "B_Color"))
    return socket(mix.outputs, "Result_Color")


def skin_material(name, cfg, textures):
    """Peau : lit la carte « Skin_BaseColor » si elle a été cuite, sinon la calcule depuis l'attribut."""
    mat, nt = new_material(name)
    out, bsdf = nt.nodes.new("ShaderNodeOutputMaterial"), nt.nodes.new("ShaderNodeBsdfPrincipled")
    if textures.get("Skin_BaseColor"):
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = textures["Skin_BaseColor"]
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    else:
        nt.links.new(skin_color(nt, cfg, tint_channels(nt)), bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.8
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    mat.diffuse_color = (*cfg.fur_palette[1], 1.0)
    return mat


def claw_material(name):
    """Griffe : ardoise sombre, pointe plus claire (dégradé lu dans l'attribut « grad »)."""
    mat, nt = new_material(name)
    N, L = nt.nodes.new, nt.links.new
    out, bsdf = N("ShaderNodeOutputMaterial"), N("ShaderNodeBsdfPrincipled")
    attr = N("ShaderNodeAttribute")
    attr.attribute_name = "grad"
    ramp = N("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.016, 0.016, 0.020, 1.0)          # ardoise sombre...
    ramp.color_ramp.elements[1].color = (0.480, 0.480, 0.490, 1.0)          # ...pointe gris clair
    ramp.color_ramp.elements[1].position = 0.95
    ramp.color_ramp.elements.new(0.50).color = (0.090, 0.090, 0.105, 1.0)
    L(attr.outputs["Fac"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.25
    L(bsdf.outputs["BSDF"], out.inputs["Surface"])
    mat.diffuse_color = (0.08, 0.08, 0.09, 1.0)
    return mat


def eye_material(name):
    """Oeil : pupille noire, iris ambré, limbe sombre, sclère brune (dégradé radial « grad »)."""
    mat, nt = new_material(name)
    N, L = nt.nodes.new, nt.links.new
    out, bsdf = N("ShaderNodeOutputMaterial"), N("ShaderNodeBsdfPrincipled")
    attr = N("ShaderNodeAttribute")
    attr.attribute_name = "grad"
    ramp = N("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.interpolation = 'CONSTANT'
    cr.elements[0].position, cr.elements[0].color = 0.0, (0.0, 0.0, 0.0, 1.0)              # pupille
    cr.elements[1].position, cr.elements[1].color = 0.30, (0.030, 0.012, 0.008, 1.0)       # sclère
    for pos, col in ((0.11, (0.075, 0.030, 0.009, 1.0)), (0.19, (0.030, 0.012, 0.005, 1.0)), (0.25, (0.004, 0.002, 0.001, 1.0))):
        cr.elements.new(pos).color = col                                                   # iris clair, iris foncé, limbe
    L(attr.outputs["Fac"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.22
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.15
    L(bsdf.outputs["BSDF"], out.inputs["Surface"])
    mat.diffuse_color = (0.05, 0.03, 0.02, 1.0)
    return mat


def assign_materials(cfg, body, accessories, textures):
    n = cfg.name
    body.data.materials.clear()
    body.data.materials.append(skin_material(n + "_Skin", cfg, textures))                                       # slot 1
    body.data.materials.append(principled(n + "_Mouth", (0.30, 0.10, 0.12), roughness=0.35, subsurface=0.25))    # slot 2
    accessories["eyes"].data.materials.append(eye_material(n + "_Eye"))
    accessories["tongue"].data.materials.append(principled(n + "_Tongue", (0.42, 0.13, 0.15), roughness=0.3, subsurface=0.3))
    accessories["nose"].data.materials.append(principled(n + "_Nose", (0.012, 0.010, 0.010), roughness=0.38, coat=0.35))
    accessories["claws"].data.materials.append(claw_material(n + "_Claw"))
    accessories["teeth"].data.materials.append(principled(n + "_Teeth", (0.75, 0.68, 0.52), roughness=0.25, subsurface=0.1))
    accessories["whiskers"].data.materials.append(principled(n + "_Whisker", (0.30, 0.28, 0.25), roughness=0.5))


# =============================================================================
# 7b. DÉPLIAGE UV ET TEXTURES CUITES
# =============================================================================
def unwrap_body(cfg, A, body, maps):
    """Dépliage UV façon « peau tannée » : coutures sous le ventre et à l'intérieur des pattes ;
    tête, coussinets et intérieur de la gueule forment des îlots séparés."""
    me = body.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    for e in bm.edges:
        e.seam = False

    def border(vertex_mask):
        """Coud la frontière d'une région donnée par un masque de sommets."""
        inside = [sum(bool(vertex_mask[v.index]) for v in f.verts) * 2 > len(f.verts) for f in bm.faces]
        for e in bm.edges:
            f = e.link_faces
            if len(f) == 2 and inside[f[0].index] != inside[f[1].index]:
                e.seam = True

    border(maps["face"] > 0.5)                                       # tête
    border((maps["density"] < 0.5) & (maps["paw"] > 0.4))            # coussinets
    for e in bm.edges:                                               # intérieur de la gueule
        f = e.link_faces
        if len(f) == 2 and (f[0].material_index == 1) != (f[1].material_index == 1):
            e.seam = True

    # Lignes de coupe : plus court chemin sur les arêtes entre des repères anatomiques.
    kd = KDTree(len(bm.verts))
    for v in bm.verts:
        kd.insert(v.co, v.index)
    kd.balance()
    graph = [[] for _ in bm.verts]
    for e in bm.edges:
        a, b = e.verts[0].index, e.verts[1].index
        length, off = e.calc_length(), abs(0.5 * (e.verts[0].co.x + e.verts[1].co.x))
        graph[a].append((b, e.index, length, off))
        graph[b].append((a, e.index, length, off))

    def cut(points, hug_midline=0.0):
        ids = [kd.find(V(q))[1] for q in points]
        for a, b in zip(ids, ids[1:]):
            dist, prev, heap = {a: 0.0}, {}, [(0.0, a)]
            while heap:
                d, i = heapq.heappop(heap)
                if i == b:
                    break
                if d > dist.get(i, 1e18):
                    continue
                for j, ei, length, off in graph[i]:
                    nd = d + length * (1.0 + hug_midline * off)
                    if nd < dist.get(j, 1e18):
                        dist[j], prev[j] = nd, (i, ei)
                        heapq.heappush(heap, (nd, j))
            i = b
            while i != a and i in prev:
                i, ei = prev[i]
                bm.edges[ei].seam = True

    cut([A.head(0.29, A.mouth_u - 0.03), A.head(0.12, -0.215), V((0, -0.80, 0.63)), V((0, -0.62, 0.58)),
         V((0, -0.46, 0.55)), V((0, -0.20, 0.535)), V((0, 0.05, 0.55)), V((0, 0.30, 0.58)), V((0, 0.50, 0.66)),
         V((0, 0.63, 0.86)), A.tail[3]], hug_midline=60.0)           # du menton au bout de la queue, par le ventre
    for sx in (1.0, -1.0):                                           # intérieur des quatre membres
        cut([V((0.15 * sx, -0.44, 0.0)), V((0.115 * sx, -0.42, 0.06)), V((0.105 * sx, -0.40, 0.33)),
             V((0.09 * sx, -0.42, 0.56)), V((0, -0.46, 0.55))])      # du coussinet avant jusqu'au poitrail
        cut([V((0.15 * sx, 0.38, 0.0)), V((0.112 * sx, 0.42, 0.06)), V((0.10 * sx, 0.36, 0.36)),
             V((0.07 * sx, 0.30, 0.60)), V((0, 0.30, 0.58))])        # du coussinet arrière jusqu'à l'aine
    seams = sum(1 for e in bm.edges if e.seam)
    bm.to_mesh(me)
    bm.free()

    if not me.uv_layers:
        me.uv_layers.new(name="UVMap")
    select_only(body)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=0.003)
    bpy.ops.uv.pack_islands(margin=0.004)
    bpy.ops.object.mode_set(mode='OBJECT')
    log(f"Dépliage UV : {seams} arêtes de couture")


def hair_base_color(nt, cfg, chan):
    """Couleur du pelage par région, enrichie de deux bruits : marbrures larges + moucheté fin."""
    coord = nt.nodes.new("ShaderNodeTexCoord")
    value = chan["X"]
    for scale, low, high in ((6.0, 0.82, 1.18), (48.0, 0.90, 1.10)):
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value, noise.inputs["Detail"].default_value = scale, 5.0
        nt.links.new(coord.outputs["Object"], noise.inputs["Vector"])
        spread = nt.nodes.new("ShaderNodeMapRange")
        spread.inputs["To Min"].default_value, spread.inputs["To Max"].default_value = low, high
        nt.links.new(noise.outputs[0], spread.inputs["Value"])
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = 'MULTIPLY'
        nt.links.new(value, mul.inputs[0])
        nt.links.new(spread.outputs["Result"], mul.inputs[1])
        value = mul.outputs[0]
    return palette_ramp(nt, cfg, value)


def id_color(nt, cfg, chan):
    """Carte d'identification : R = clarté, V = pointes claires, B = peau couverte de poils."""
    combine = nt.nodes.new("ShaderNodeCombineXYZ")
    for axis in "XYZ":
        nt.links.new(chan[axis], combine.inputs[axis])
    return combine.outputs["Vector"]


def mask_color(nt, cfg, chan):
    """Carte de longueur du poil (blanc = le plus long)."""
    attr = nt.nodes.new("ShaderNodeAttribute")
    attr.attribute_name = "fur_len"
    return attr.outputs["Fac"]


def bake_textures(cfg, body):
    """Cuit les cartes de la peau dans des images empaquetées dans le .blend."""
    scene = bpy.context.scene
    me = body.data
    materials = list(me.materials)
    indices = np.empty(len(me.polygons), np.int32)
    me.polygons.foreach_get("material_index", indices)
    me.polygons.foreach_set("material_index", np.zeros(len(indices), np.int32))
    engine, samples = scene.render.engine, scene.cycles.samples
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 4
    jobs = (("Hair_BaseColor", 'sRGB', hair_base_color), ("Skin_BaseColor", 'sRGB', skin_color),
            ("ID", 'Non-Color', id_color), ("Mask", 'Non-Color', mask_color))
    images = {}
    try:
        for key, space, shader in jobs:
            mat, nt = new_material(f"{cfg.name}_Bake_{key}")
            out, emit, tex = (nt.nodes.new("ShaderNodeOutputMaterial"), nt.nodes.new("ShaderNodeEmission"),
                              nt.nodes.new("ShaderNodeTexImage"))
            nt.links.new(shader(nt, cfg, tint_channels(nt)), emit.inputs["Color"])
            nt.links.new(emit.outputs[0], out.inputs["Surface"])
            image = bpy.data.images.new(f"{cfg.name}_Body_{key}", cfg.texture_size, cfg.texture_size, alpha=False)
            image.colorspace_settings.name = space
            tex.image = image
            nt.nodes.active = tex                       # cible de la cuisson
            me.materials.clear()
            me.materials.append(mat)
            select_only(body)
            bpy.ops.object.bake(type='EMIT', margin=8, use_clear=True)
            image.pack()
            images[key] = image
            me.materials.clear()
            bpy.data.materials.remove(mat)
    finally:
        me.materials.clear()
        for m in materials:
            me.materials.append(m)
        me.polygons.foreach_set("material_index", indices)
        scene.render.engine, scene.cycles.samples = engine, samples
    return images


def build_uv_textures(cfg, A, body, maps):
    """UV + textures. En cas d'échec, les shaders retombent sur l'attribut de sommet « fur_tint »."""
    try:
        unwrap_body(cfg, A, body, maps)
        images = bake_textures(cfg, body)
        log(f"Textures cuites ({cfg.texture_size} px) : " + ", ".join(img.name for img in images.values()))
        return images
    except Exception as error:      # un opérateur refusé par une autre version ne doit pas bloquer la construction
        log(f"ATTENTION : UV/textures indisponibles ({error}) -> couleurs par attribut de sommet")
        object_mode()
        return {}


def save_textures(textures, directory, body=None):
    """Écrit les cartes en PNG (elles restent aussi empaquetées dans le .blend), plus la planche UV."""
    os.makedirs(directory, exist_ok=True)
    for image in textures.values():
        image.save(filepath=os.path.join(directory, image.name + ".png"))
    if body is not None and "Hair_BaseColor" in textures:
        save_uv_layout(body, textures["Hair_BaseColor"], os.path.join(directory, body.name + "_UV.png"))
    log(f"{len(textures)} textures écrites dans {directory}")


def save_uv_layout(body, background, path, color=(0.35, 0.90, 0.25)):
    """Dessine le filaire du dépliage UV par-dessus une carte (contrôle visuel des îlots)."""
    me = body.data
    count = len(me.loops)
    uv = np.empty(count * 2, np.float32)
    me.uv_layers.active.data.foreach_get("uv", uv)
    uv = uv.reshape(-1, 2)
    starts = np.empty(len(me.polygons), np.int32)
    totals = np.empty(len(me.polygons), np.int32)
    me.polygons.foreach_get("loop_start", starts)
    me.polygons.foreach_get("loop_total", totals)
    following = np.arange(count) + 1
    following[starts + totals - 1] = starts                # le dernier coin de chaque face reboucle sur le premier
    size = background.size[0]
    pixels = np.empty(size * size * 4, np.float32)
    background.pixels.foreach_get(pixels)
    pixels = pixels.reshape(size, size, 4)
    t = np.linspace(0.0, 1.0, 24, dtype=np.float32)[None, :, None]
    points = (uv[:, None, :] * (1.0 - t) + uv[following][:, None, :] * t).reshape(-1, 2)
    xy = np.clip((points * size).astype(np.int32), 0, size - 1)
    pixels[xy[:, 1], xy[:, 0], :3] = color
    sheet = bpy.data.images.new(body.name + "_UV", size, size, alpha=False)
    sheet.pixels.foreach_set(pixels.reshape(-1))
    sheet.filepath_raw, sheet.file_format = path, 'PNG'
    sheet.save()
    bpy.data.images.remove(sheet)


# =============================================================================
# 8. PHYSIQUE — vent et turbulence
# =============================================================================
def build_forces(cfg, coll):
    """Champ Vent (rafales animées) + champ Turbulence qui dérive dans le sens du vent."""
    scene = bpy.context.scene
    direction = V(cfg.wind_direction).normalized()
    rotation = direction.to_track_quat('Z', 'Y').to_euler()        # le vent souffle selon +Z local

    def effector(kind, name, location):
        bpy.ops.object.effector_add(type=kind, location=location, rotation=rotation)
        ob = bpy.context.active_object
        ob.name = name
        for c in list(ob.users_collection):
            c.objects.unlink(ob)
        coll.objects.link(ob)
        return ob

    wind = effector('WIND', cfg.name + "_Wind", V((0.0, 0.0, 1.0)) - direction * 3.2)
    wind.empty_display_size = 0.6
    wind.field.strength = cfg.wind_strength
    wind.field.flow = 1.0
    wind.field.noise = cfg.wind_noise
    wind.field.seed = cfg.seed
    # Rafales : somme de sinusoïdes de périodes incommensurables, clés toutes les 3 images.
    for f in range(scene.frame_start, scene.frame_end + 1, 3):
        t = f / cfg.fps
        gust = 0.5 + 0.5 * math.sin(2.0 * math.pi * (0.31 * t + 0.1)) * math.sin(2.0 * math.pi * (0.13 * t + 0.6))
        gust = max(gust, 0.0) ** 1.5 + 0.18 * math.sin(2.0 * math.pi * 1.7 * t)
        wind.field.strength = cfg.wind_strength + cfg.wind_gust * gust
        wind.keyframe_insert("field.strength", frame=f)

    turb = effector('TURBULENCE', cfg.name + "_Turbulence", V((0.0, 0.0, 0.9)))
    turb.empty_display_size = 0.4
    turb.field.strength = cfg.turbulence_strength
    turb.field.size = cfg.turbulence_size
    turb.field.flow = 1.0
    turb.field.seed = cfg.seed + 1
    # Le motif de turbulence est fixe dans l'espace : on fait dériver l'objet pour créer des vagues.
    span = (scene.frame_end - scene.frame_start) / cfg.fps
    for f, k in ((scene.frame_start, 0.0), (scene.frame_end, 1.0)):
        turb.location = V((0.0, 0.0, 0.9)) + direction * (1.6 * span * k)
        turb.keyframe_insert("location", frame=f)
    scene.frame_set(scene.frame_start)
    return wind, turb


# =============================================================================
# 9. ANIMATION — cycle de marche (met le pelage en mouvement)
# =============================================================================
def hermite(y0, y1, m0, m1, s):
    s2, s3 = s * s, s * s * s
    return (2 * s3 - 3 * s2 + 1) * y0 + (s3 - 2 * s2 + s) * m0 + (-2 * s3 + 3 * s2) * y1 + (s3 - s2) * m1


def paw_cycle(ph, half, swing=0.34, lift=0.085, flex=62.0, roll=30.0):
    """Trajectoire d'un contrôleur de patte sur une foulée (ph = 0 au lever).

    Retourne (décalage Y, hauteur Z, tangage en degrés). Pendant l'appui le pied recule à
    vitesse constante par rapport au corps : il reste donc immobile au sol, sans glisser.
    """
    slope = 2.0 * half / (1.0 - swing) * swing            # vitesse d'appui, en unités de phase de vol
    if ph < swing:                                        # phase de vol
        s = ph / swing
        y = hermite(half, -half, slope, slope, s)
        z = lift * max(math.sin(math.pi * s), 0.0) ** 1.3
        if s < 0.5:                                       # la patte se replie : poignet fléchi, griffes vers le sol
            pitch = roll + (flex - roll) * smooth01(s / 0.5)
        else:                                             # puis se déplie pour se poser à plat
            u = (s - 0.5) / 0.5
            pitch = flex * (1.0 - smooth01(u)) - 5.0 * math.sin(math.pi * u)
        return y, z, pitch
    s = (ph - swing) / (1.0 - swing)                      # phase d'appui
    y = -half + 2.0 * half * s
    pitch = roll * smooth01((s - 0.62) / 0.38)            # déroulé : le talon se lève en fin d'appui
    return y, 0.0, pitch


def smooth01(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3.0 - 2.0 * t)


def animate_walk(cfg, rig):
    """Marche lente en séquence latérale (PG, AG, PD, AD), bouclable, sans glissement des appuis."""
    scene = bpy.context.scene
    pb = rig.pose.bones
    T = cfg.cycle_frames
    speed = cfg.stride / T                                   # m par image, vers -Y
    duty = 0.66
    half = cfg.stride * duty * 0.5
    offsets = {"hind.L": 0.00, "front.L": 0.25, "hind.R": 0.50, "front.R": 0.75}
    two_pi = 2.0 * math.pi
    rad = math.radians

    def key(bone, loc=None, rot=None, frame=1):
        if loc is not None:
            bone.location = loc
            bone.keyframe_insert("location", frame=frame)
        if rot is not None:
            bone.rotation_euler = [rad(a) for a in rot]
            bone.keyframe_insert("rotation_euler", frame=frame)

    for f in range(scene.frame_start, scene.frame_end + 1):
        n = f - scene.frame_start
        ph = (n / T + cfg.pose_phase) % 1.0
        a = two_pi * ph

        # ---- Corps : avance constante, balancement et rebond
        key(pb["root"], loc=(0.0, -speed * n, 0.0), frame=f)
        bob = 0.012 * math.cos(2.0 * a + 0.6)
        sway = 0.016 * math.sin(a - 0.3)
        key(pb["cog"], loc=(sway, 0.0, -0.012 + bob), rot=(0.9 * math.sin(2.0 * a), 0.0, 0.0), frame=f)

        # ---- Ondulation latérale : bassin et thorax en opposition, tête stabilisée
        hip_yaw = -7.0 * math.cos(a - two_pi * 0.34)            # hanche gauche en avant au poser du postérieur gauche
        chest_yaw = -6.0 * math.cos(a - two_pi * 0.59)          # épaule gauche en avant au poser de l'antérieur gauche
        key(pb["pelvis"], rot=(0.0, 2.5 * math.sin(a), hip_yaw), frame=f)
        for name in ("spine_01", "spine_02", "spine_03", "chest"):
            key(pb[name], rot=(0.0, -0.8 * math.sin(a), chest_yaw / 4.0), frame=f)
        key(pb["neck_01"], rot=(1.5 * math.sin(2.0 * a + 1.0), 0.0, -chest_yaw * 0.45), frame=f)
        key(pb["neck_02"], rot=(0.0, 0.0, -chest_yaw * 0.40), frame=f)
        key(pb["head"], rot=(-2.0 * math.sin(2.0 * a + 0.4), 1.5 * math.sin(a), -chest_yaw * 0.15), frame=f)
        for i, name in enumerate(("tail_01", "tail_02", "tail_03")):
            key(pb[name], rot=(3.0 * math.sin(2.0 * a - i), 0.0, 6.0 * math.sin(a - 0.7 * i)), frame=f)

        # ---- Pattes : contrôleurs IK (pivot au bout des doigts)
        for leg, off in offsets.items():
            prefix, side = leg.split(".")
            sfx = "." + side
            front = prefix == "front"
            y, z, pitch = paw_cycle((ph - off) % 1.0, half, lift=0.085 if front else 0.07,
                                    flex=64.0 if front else 46.0, roll=30.0 if front else 34.0)
            toe_in = (-9.0 if side == "L" else 9.0) if front else 0.0     # l'ours marche les antérieurs en dedans
            key(pb[f"{prefix}_paw_ik{sfx}"], loc=(0.0, y - (0.05 if front else 0.0), z), rot=(pitch, 0.0, toe_in), frame=f)
            if front:                                         # l'omoplate accompagne la foulée
                key(pb["scapula" + sfx], rot=(-9.0 * y / half, 0.0, 0.0), frame=f)
            curl = -22.0 * smooth01(z / 0.05)                 # doigts relâchés pendant le vol
            for i in range(1, 6):
                key(pb[f"{prefix}_toe_{i}{sfx}"], rot=(curl, 0.0, 0.0), frame=f)

        # ---- Vie : oreilles qui frémissent, mâchoire qui s'entrouvre à l'expiration
        flick = math.exp(-((n % 53 - 20) / 3.0) ** 2)
        key(pb["ear.L"], rot=(0.0, 0.0, 14.0 * flick), frame=f)
        key(pb["ear.R"], rot=(0.0, 0.0, -10.0 * math.exp(-((n % 71 - 44) / 3.5) ** 2)), frame=f)
        key(pb["jaw"], rot=(-0.8 - 0.8 * math.sin(a * 2.0), 0.0, 0.0), frame=f)

    scene.frame_set(scene.frame_start)
    log(f"Cycle de marche : {scene.frame_end} images, foulée {cfg.stride} m, {speed * cfg.fps:.2f} m/s")


# =============================================================================
# 10. STUDIO, CAMÉRAS, RENDU
# =============================================================================
CAMERAS = (             # nom, direction ours -> caméra, distance (m) : les angles de la planche de référence
    ("3-4_avant", (0.77, -0.63, 0.32), 9.0),       # légère plongée : le sol remplit le fond, sans ligne d'horizon
    ("profil", (1.0, -0.02, 0.27), 9.5),
    ("face", (0.0, -1.0, 0.30), 8.0),
    ("3-4_arriere", (0.72, 0.68, 0.36), 9.0),
    ("3-4_avant_droit", (-0.77, -0.63, 0.32), 9.0),
    ("dessus", (0.0, 0.0, 1.0), 10.5),
)


def follow_root(ob, rig):
    """Parente un objet à l'os root sans le déplacer : il accompagne l'ours qui avance."""
    pb = rig.pose.bones["root"]
    ob.parent, ob.parent_type, ob.parent_bone = rig, 'BONE', "root"
    ob.matrix_parent_inverse = (rig.matrix_world @ pb.matrix @ Matrix.Translation((0.0, pb.bone.length, 0.0))).inverted()


def build_studio(cfg, coll, rig):
    """Studio sombre : cyclorama sans horizon, trois lumières douces, six caméras. Retourne {nom: caméra}."""
    scene = bpy.context.scene
    center = V((0.0, -0.26, 0.68))

    # ---- Cyclorama : sol plat qui remonte en cuvette (surface de révolution)
    profile = [(0.0, 0.0), (8.0, 0.0), (16.0, 0.0), (24.0, 0.0), (30.0, 0.6), (35.0, 3.0), (38.0, 8.0), (40.0, 18.0), (40.0, 40.0)]
    seg = 64
    verts = [(0.0, 0.0, 0.0)]
    for r, z in profile[1:]:
        verts += [(r * math.cos(2 * math.pi * j / seg), r * math.sin(2 * math.pi * j / seg), z) for j in range(seg)]
    faces = [(0, 1 + j, 1 + (j + 1) % seg) for j in range(seg)]
    for i in range(len(profile) - 2):
        a, b = 1 + i * seg, 1 + (i + 1) * seg
        faces += [(a + j, b + j, b + (j + 1) % seg, a + (j + 1) % seg) for j in range(seg)]
    me = bpy.data.meshes.new(cfg.name + "_Cyclorama")
    me.from_pydata(verts, [], faces)
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.update()
    coll.objects.link(bpy.data.objects.new(cfg.name + "_Cyclorama", me))
    me.materials.append(principled(cfg.name + "_Backdrop", (0.019, 0.019, 0.021), roughness=0.9))

    # ---- Lumières : clé haute et frontale, débouchage froid, contre-jour.
    #      Des sphères lumineuses plutôt que des panneaux : elles éclairent dans toutes les
    #      directions, donc aucune ligne de coupe n'apparaît sur le sol.
    def lamp(name, offset, radius, power, color):
        data = bpy.data.lights.new(f"{cfg.name}_{name}", 'POINT')
        data.shadow_soft_size, data.energy, data.color = radius, power, color
        ob = bpy.data.objects.new(data.name, data)
        coll.objects.link(ob)
        ob.location = center + V(offset)
        follow_root(ob, rig)

    lamp("Key", (0.7, -3.9, 4.0), 1.2, 3000.0, (1.0, 0.93, 0.84))
    lamp("Fill", (-3.6, -0.6, 1.6), 1.5, 320.0, (0.85, 0.90, 1.0))
    lamp("Rim", (-1.2, 3.8, 3.0), 1.0, 1500.0, (1.0, 0.95, 0.88))
    world = bpy.data.worlds.new(cfg.name + "_World")
    if world.node_tree is None:
        world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background:
        background.inputs[0].default_value = (0.012, 0.012, 0.014, 1.0)
    scene.world = world

    # ---- Caméras
    cameras = {}
    for name, direction, distance in CAMERAS:
        data = bpy.data.cameras.new(f"{cfg.name}_Cam_{name}")
        data.lens = 85.0
        cam = bpy.data.objects.new(data.name, data)
        coll.objects.link(cam)
        cam.location = center + V(direction).normalized() * distance
        cam.rotation_euler = (center - cam.location).to_track_quat('-Z', 'Y').to_euler()
        if abs(direction[2]) > 0.99:                       # vue de dessus : la tête à droite de l'image
            cam.rotation_euler = (0.0, 0.0, -math.pi / 2.0)
        follow_root(cam, rig)
        cameras[name] = cam
    scene.camera = cameras["3-4_avant"]
    return cameras


def render_turnaround(result, path, cell=(960, 540), columns=3):
    """Rend toutes les caméras et les assemble en une planche (comme le tour d'horizon de la référence)."""
    scene, cameras = result["scene"], result["cameras"]
    saved = (scene.camera, scene.render.resolution_x, scene.render.resolution_y, scene.render.filepath)
    scene.render.resolution_x, scene.render.resolution_y = cell
    tiles = []
    for name, cam in cameras.items():
        scene.camera = cam
        scene.render.filepath = os.path.join(bpy.app.tempdir, f"grizzly_{name}.png")
        bpy.ops.render.render(write_still=True)
        image = bpy.data.images.load(scene.render.filepath)
        pixels = np.empty(cell[0] * cell[1] * 4, np.float32)
        image.pixels.foreach_get(pixels)
        tiles.append(pixels.reshape(cell[1], cell[0], 4))
        bpy.data.images.remove(image)
    rows = math.ceil(len(tiles) / columns)
    sheet = np.zeros((rows * cell[1], columns * cell[0], 4), np.float32)
    sheet[..., 3] = 1.0
    for i, tile in enumerate(tiles):
        r, c = divmod(i, columns)
        y0 = (rows - 1 - r) * cell[1]                      # l'origine des images Blender est en bas à gauche
        sheet[y0:y0 + cell[1], c * cell[0]:(c + 1) * cell[0]] = tile
    out = bpy.data.images.new("Grizzly_Planche", columns * cell[0], rows * cell[1], alpha=False)
    out.pixels.foreach_set(sheet.reshape(-1))
    out.filepath_raw, out.file_format = path, 'PNG'
    out.save()
    bpy.data.images.remove(out)
    scene.camera, scene.render.resolution_x, scene.render.resolution_y, scene.render.filepath = saved
    log(f"Planche de {len(tiles)} vues enregistrée : {path}")


def setup_render(cfg):
    scene = bpy.context.scene
    if pick_enum(scene.render, "engine", (cfg.engine, "BLENDER_EEVEE_NEXT", "BLENDER_EEVEE")) == "CYCLES":
        scene.cycles.samples = cfg.samples
        safe_set(scene.cycles, use_denoising=True, preview_samples=16)
        prefs = bpy.context.preferences.addons.get("cycles")
        gpu = bool(prefs and prefs.preferences.compute_device_type != 'NONE')
        scene.cycles.device = 'GPU' if gpu else 'CPU'        # on ne modifie pas vos préférences
        if hasattr(scene, "cycles_curves"):
            safe_set(scene.cycles_curves, shape='RIBBONS', subdivisions=2)
    safe_set(scene.render, hair_type='STRAND', hair_subdiv=1, film_transparent=False)
    scene.render.resolution_x, scene.render.resolution_y = cfg.resolution
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'


# =============================================================================
# 11. ORCHESTRATION
# =============================================================================
def build(cfg=None):
    """Construit l'ours complet et retourne un dictionnaire des objets créés."""
    cfg = cfg or Config()
    scene = setup_stage(cfg)
    root = scene.collection
    c_geo = new_collection(cfg.name + "_Geometry", root)
    c_rig = new_collection(cfg.name + "_Rig", root)
    c_wgt = new_collection(cfg.name + "_Widgets", root, hidden=True)
    c_groom = new_collection(cfg.name + "_Groom_Source", root, hidden=True)
    c_forces = new_collection(cfg.name + "_Forces", root)
    c_studio = new_collection(cfg.name + "_Studio", root)

    A = Anatomy()
    log("1/7 Modélisation")
    body = build_body(cfg, A, c_geo)
    mouth_inner = cut_mouth(cfg, A, body, c_geo) if cfg.cut_mouth else np.zeros(len(body.data.vertices), dtype=bool)
    accessories = build_accessories(cfg, A, body, c_geo)

    log("2/7 Rig")
    widgets = build_widgets(cfg, c_wgt)
    rig, limbs = build_rig(cfg, A, c_rig, widgets)

    log("3/7 Skinning")
    skin(cfg, body, accessories, rig)

    log("4/7 Cartes de pelage, UV et textures")
    maps = build_fur_maps(cfg, A, body, mouth_inner)
    textures = build_uv_textures(cfg, A, body, maps) if cfg.build_uv_textures else {}
    assign_materials(cfg, body, accessories, textures)

    log("5/7 Vent")
    wind, turbulence = build_forces(cfg, c_forces)

    systems = []
    if cfg.build_fur:
        log("6/7 Fourrure")
        systems = build_fur(cfg, A, body, maps, c_groom, c_forces, textures)

    log("7/7 Animation, studio, rendu")
    if cfg.animate_walk:
        animate_walk(cfg, rig)
    cameras = build_studio(cfg, c_studio, rig) if cfg.build_studio else {}
    setup_render(cfg)

    if cfg.bake_dynamics and systems:
        log("Précalcul de la dynamique des poils (environ 1 s par image)...")
        bake_hair_dynamics(body)

    select_only(rig)
    scene.frame_set(scene.frame_start)
    log("Terminé. Contrôleurs : root, cog, *_paw_ik, *_pole ; bascule IK/FK = propriétés « IK_* » de l'os root.")
    return dict(scene=scene, body=body, rig=rig, limbs=limbs, accessories=accessories, systems=systems,
                wind=wind, turbulence=turbulence, cameras=cameras, textures=textures, anatomy=A, config=cfg)


def main():
    """Point d'entrée. Options facultatives après « -- » :
    --save fichier.blend   --render image.png   --sheet planche.png   --textures dossier"""
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opts = dict(zip(argv[0::2], argv[1::2]))
    result = build(Config())
    scene = result["scene"]
    if "--textures" in opts and result["textures"]:
        save_textures(result["textures"], opts["--textures"], result["body"])
    if "--render" in opts:
        scene.render.filepath = opts["--render"]
        bpy.ops.render.render(write_still=True)
        log(f"Rendu enregistré : {opts['--render']}")
    if "--sheet" in opts and result["cameras"]:
        render_turnaround(result, opts["--sheet"])
    if "--save" in opts:
        bpy.ops.wm.save_as_mainfile(filepath=opts["--save"])
        log(f"Scène enregistrée : {opts['--save']}")


if __name__ == "__main__":
    main()
