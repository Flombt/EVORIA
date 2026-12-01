---
id: WAT-115
category: 09-water-effects
source_title: "Ondulations concentriques de pluie"
english_alias: "Concentric rain ripples"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-115 — Ondulations concentriques de pluie

**Alias anglais** Concentric rain ripples · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-115)

Impacts temporels et amortissement, densité dépendant de l'intensité de pluie et de l'abri.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc à deux intensités de pluie et une zone d’abri. Fixer densité d’impacts par m²/s et rayon, durée de vie et atténuation des rides. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Consommer météo et masque de canopée. Projeter impacts à la surface du corps d’eau valide et ignorer zones sèches. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-085 Petite flaque forestière](../../06-wetlands/WAT-085-small-forest-puddle/README.md) · [WAT-113 Rides capillaires de surface](../WAT-113-capillary-surface-ripples/README.md) · [WAT-130 Ruissellement après pluie](../../10-hydrologic-states/WAT-130-delayed-rainfall-runoff/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer plusieurs impacts asynchrones et leur vieillissement à point de vue fixe. Montrer transition de pluie faible à forte. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Shader de rides agrégées plus impacts proches. Employer un temps d’animation réel et déduire densité de l’intensité choisie. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Passer à variation de normales moyenne pour plusieurs impacts sous-pixel. Les impacts proches restent identifiables.

## Contrôles et livrables

Compter impacts à l’air libre et sous abri. Vérifier décroissance, durée et aucune montée immédiate de débit selon test hydrologique.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T10](../../../validation/scenarios.md#t10) · [T35](../../../validation/scenarios.md#t35) · [T38](../../../validation/scenarios.md#t38) · [T47](../../../validation/scenarios.md#t47).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
