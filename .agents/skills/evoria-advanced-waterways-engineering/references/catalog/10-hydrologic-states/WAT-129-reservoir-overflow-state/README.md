---
id: WAT-129
category: 10-hydrologic-states
source_title: "Débordement de bassin"
english_alias: "Reservoir overflow state"
source_type: "état"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-129 — Débordement de bassin

**Alias anglais** Reservoir overflow state · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-129)

Franchissement d'un seuil de trop-plein, chemins aval et conservation du volume.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Définir cote de déversement, si possible la courbe volume–niveau, et test par incréments juste sous et au-dessus du seuil. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Réservoir hôte et drain aval approuvés. Relier la cote à l’exutoire et aux chemins bas du terrain, ajouter stockage si besoin. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-078 Déversoir naturel de lac](../../05-standing-water/WAT-078-natural-lake-spillway/README.md) · [WAT-081 Prairie humide inondable](../../06-wetlands/WAT-081-floodable-wet-meadow/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un déversement qui débute au seuil et atteint un équilibre. Donner coupe amont/aval et trace de décharge. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil de seuil et sortie à surface locale. Le débit suit charge et noyage aval documentés. Fades pour les couches et pas pour l’état physique. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Actualiser stockage à cadence adaptée et garder apparition du petit jet au bon instant.

## Contrôles et livrables

Comparer volumes, Q=0 sous seuil libre et montée lisible. Vérifier l’évacuation aval et l’absence de propagation hors dépression.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T09](../../../validation/scenarios.md#t09) · [T20](../../../validation/scenarios.md#t20) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
