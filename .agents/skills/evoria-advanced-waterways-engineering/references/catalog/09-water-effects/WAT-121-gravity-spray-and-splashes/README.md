---
id: WAT-121
category: 09-water-effects
source_title: "Embruns et éclaboussures"
english_alias: "Gravity spray and splashes"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-121 — Embruns et éclaboussures

**Alias anglais** Gravity spray and splashes · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-121)

Gouttes balistiques puis retour/évaporation, densité localisée et ombre/contre-jour cohérents.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Domaine proche d’impact. Fixer la hauteur et le débit, la vitesse initiale d’une plage de gouttes et la balistique indicative. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Points d’émission sur lame/roche/bassin, collisions solides simplifiées et retour possible dans l’eau à un endroit mesuré. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-048 Cascade de 2 à 4 m](../../04-waterfalls/WAT-048-two-to-four-metre-waterfall/README.md) · [WAT-119 Écume d'impact de chute](../WAT-119-waterfall-impact-foam/README.md) · [WAT-122 Brume de cascade](../WAT-122-waterfall-mist/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Simuler ou animer des gouttes balistiques visibles en contre-jour et en profil. Comparer trajectoires selon l’énergie de chute. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** VFX Graph local, champ de vent partagé et matériau de gouttes avec profondeur. Séparer grosses éclaboussures et brume. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Limiter durée et nombre hors zone, préserver jets principaux en vue rapprochée. Regrouper spray fin au lointain.

## Contrôles et livrables

Mesurer hauteur/portée à point de vue fixe, trajectoires sans traversée et extinction après coupure du jet.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T26](../../../validation/scenarios.md#t26) · [T36](../../../validation/scenarios.md#t36) · [T40](../../../validation/scenarios.md#t40) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
