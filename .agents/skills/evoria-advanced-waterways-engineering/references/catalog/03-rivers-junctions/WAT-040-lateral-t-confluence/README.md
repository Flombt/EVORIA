---
id: WAT-040
category: 03-rivers-junctions
source_title: "Confluence latérale en T"
english_alias: "Lateral T confluence"
source_type: "jonction"
kind: Junction
priority: V2
status: Planned
---

# WAT-040 — Confluence latérale en T

**Alias anglais** Lateral T confluence · **Type** Junction · **Priorité** V2 · [Index](../../../index.md#wat-040)

Affluent arrivant sur le côté, zone de mélange sans choc de deux animations opposées.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de banc latéral presque orthogonal. Tester un affluent dont Q est 10–30 % du principal puis vérifier capacité du récepteur. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Deux entrées dont une latérale, sortie sur axe principal et emprise de mélange suffisante pour l’affluent. Gérer rive opposée. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-031 Rivière droite à courant modéré](../WAT-031-moderate-straight-river/README.md) · [WAT-039 Confluence en Y](../WAT-039-y-confluence/README.md) · [WAT-124 Front de mélange de turbidité](../../09-water-effects/WAT-124-turbidity-mixing-front/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer le jet latéral qui se réoriente dans le flux principal. Documenter ligne de séparation et éventuel remous. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ directionnel 2D local ou solveur mutualisé si le besoin l’exige, traceur et masque de rive mesurés. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Préférer un champ local précalculé validé pour un cas stationnaire. Garder l’observable de mélange.

## Contrôles et livrables

Mesurer direction après jonction, flux résiduel et absence de croisement de deux nappes visibles.

Dans le `.blend`, prévoir profil de partage ou de mélange avec ports internes et externes, versions et régime limite. Vérifier flux signés et observation de la jonction dans la vue 3D selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T06](../../../validation/scenarios.md#t06) · [T26](../../../validation/scenarios.md#t26) · [T28](../../../validation/scenarios.md#t28) · [T37](../../../validation/scenarios.md#t37).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
