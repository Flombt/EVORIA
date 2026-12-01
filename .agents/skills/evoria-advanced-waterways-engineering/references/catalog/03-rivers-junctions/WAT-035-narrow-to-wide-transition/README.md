---
id: WAT-035
category: 03-rivers-junctions
source_title: "Transition étroit vers large"
english_alias: "Narrow to wide transition"
source_type: "transition"
kind: Transition
priority: V1
status: Planned
---

# WAT-035 — Transition étroit vers large

**Alias anglais** Narrow to wide transition · **Type** Transition · **Priorité** V1 · [Index](../../../index.md#wat-035)

Diffusion du courant et baisse de vitesse à débit et profondeur compatibles; port de largeur différente.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Essai de section 0,12 → 0,18 m² à Q=0,12 m³/s, v moyenne 1 → 0,67 m/s hors pertes ou échanges additionnels. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Deux classes de largeur ou de sections. Adoucir la diffusion latérale et documenter la longueur et la cote dans le gabarit accepté. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-014 Ruisseau droit en pente douce](../../02-streams/WAT-014-gentle-gradient-brook/README.md) · [WAT-031 Rivière droite à courant modéré](../WAT-031-moderate-straight-river/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Extruder des sections élargies et animer un faisceau de traceurs. Observer la dispersion dans le diffuseur et la hauteur latérale. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ et largeur interpolés dans l’espace, contrôles au raccord. Créer une variante plus longue lorsque le gabarit le requiert. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver les profils de port et la largeur spatialement variable malgré réduction de tessellation.

## Contrôles et livrables

Mesurer Q aux deux sections et cartographier les bords. Vérifier absence de couture et d’eau superposée.

Dans le `.blend`, prévoir deux profils ou classes d’extrémité et méthode de raccord contrôlée. Vérifier mesures des deux extrémités et absence de couture selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T05](../../../validation/scenarios.md#t05) · [T19](../../../validation/scenarios.md#t19) · [T24](../../../validation/scenarios.md#t24) · [T32](../../../validation/scenarios.md#t32).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
