---
id: WAT-065
category: 05-standing-water
source_title: "Mare à litière immergée"
english_alias: "Leaf litter pond"
source_type: "plan d'eau"
kind: Reservoir
priority: V1
status: Planned
---

# WAT-065 — Mare à litière immergée

**Alias anglais** Leaf litter pond · **Type** Reservoir · **Priorité** V1 · [Index](../../../index.md#wat-065)

Eau teintée par matière organique, feuilles du catalogue au fond; reflets et absorption distincts.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Fond de litière avec échantillons vus à différentes profondeurs. Tester une mare de quelques mètres et une absorption organique calibrée. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Réutiliser feuilles et sol approuvés et relier le profil organique à une provenance de décomposition. Maintenir le fond stable. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-063 Mare forestière peu profonde](../WAT-063-shallow-forest-pond/README.md) · [WAT-074 Lac profond oligotrophe de référence](../WAT-074-deep-oligotrophic-lake-optics/README.md) · [WAT-096 Berge végétalisée basse](../../07-banks-beds/WAT-096-low-vegetated-bank/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer rides et occlusion du fond en comparant lumière, profondeur et absorption, feuilles témoins visibles en lisière. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil organique et diffusion fondés sur données. Les feuilles conservent leurs matériaux PBR et support. Mouvement de quelques débris selon courant. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire feuilles individuelles et diffusion de détail au loin, conserver les formes proches et transitions d’absorption.

## Contrôles et livrables

Comparer à mêmes cotes deux profils (clair/organique), vérifier cinématique et que la teinte provient du milieu.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T41](../../../validation/scenarios.md#t41) · [T44](../../../validation/scenarios.md#t44) · [T46](../../../validation/scenarios.md#t46).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
