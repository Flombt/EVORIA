---
id: WAT-071
category: 05-standing-water
source_title: "Petit lac forestier"
english_alias: "Small forest lake"
source_type: "plan d'eau"
kind: Reservoir
priority: V1
status: Planned
---

# WAT-071 — Petit lac forestier

**Alias anglais** Small forest lake · **Type** Reservoir · **Priorité** V1 · [Index](../../../index.md#wat-071)

Contours et bathymétrie paramétrables, rides et vagues légères selon fetch; pas de mesh géant importé.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Petit lac de plusieurs dizaines de mètres en gabarit d’art. Renseigner une table de bathymétrie et mesurer le fetch selon deux axes. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Surface paramétrique, rives, ports ou bilan fermé explicite. Adapter placement au corridor de la vallée et confirmer besoins avant pose. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-070 Étang forestier](../WAT-070-forest-pond/README.md) · [WAT-101 Plage lacustre](../../07-banks-beds/WAT-101-lakeshore-beach-interface/README.md) · [WAT-114 Ondes de vent de petit plan d'eau](../../09-water-effects/WAT-114-small-waterbody-wind-waves/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer crêtes et rides selon direction du vent, vue panoramique et rive à faible pente. Mettre en évidence zones abritées. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface HDRP à évaluer par bande et emprise. Profil de vagues distinct du niveau et de la bathymétrie. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Utiliser surface continue et détails plus fins près du joueur, sans saut perceptible de rive ou de vague.

## Contrôles et livrables

Comparer fetch et réponse à un changement de vent, observer signal et niveau moyen sur plusieurs durées.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T35](../../../validation/scenarios.md#t35) · [T47](../../../validation/scenarios.md#t47) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
