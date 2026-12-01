---
id: WAT-122
category: 09-water-effects
source_title: "Brume de cascade"
english_alias: "Waterfall mist"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-122 — Brume de cascade

**Alias anglais** Waterfall mist · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-122)

Gouttelettes fines dispersées par vent partagé, volume limité et lumière volumétrique.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Volume d’essai au pied d’une chute, dimension et densité limitées. Coter vitesse du vent, étendue et décroissance de la visibilité. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Émission aux zones de forte dispersion. Consommer le vent météo et la lumière, marquer la zone sans bloquer les collisions. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-048 Cascade de 2 à 4 m](../../04-waterfalls/WAT-048-two-to-four-metre-waterfall/README.md) · [WAT-057 Grande chute verticale](../../04-waterfalls/WAT-057-tall-vertical-waterfall/README.md) · [WAT-121 Embruns et éclaboussures](../WAT-121-gravity-spray-and-splashes/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer le déplacement du panache sous deux vents. Inspecter en vue latérale et en contre-jour avec la lame visible derrière. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Gouttelettes fines ou volume local selon budget, extinction et diffusion. La brume de chute suit son impact et la météo globale reste indépendante. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Diminuer résolution, volume et opacité des fines gouttes au lointain. Profiler son coût séparément.

## Contrôles et livrables

à point de vue fixe, relever origine, portée et atténuation du panache. Vérifier réponse au vent et transmission de la silhouette.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T36](../../../validation/scenarios.md#t36) · [T42](../../../validation/scenarios.md#t42) · [T47](../../../validation/scenarios.md#t47) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
