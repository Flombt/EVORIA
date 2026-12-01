---
id: WAT-070
category: 05-standing-water
source_title: "Étang forestier"
english_alias: "Forest pond"
source_type: "plan d'eau"
kind: Reservoir
priority: V1
status: Planned
---

# WAT-070 — Étang forestier

**Alias anglais** Forest pond · **Type** Reservoir · **Priorité** V1 · [Index](../../../index.md#wat-070)

Surface plus étendue, zones de faible vent et berges végétalisées, variations lentes du niveau.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Gabarit forestier d’environ 15–50 m à vérifier. Mesurer profondeurs, microfetch et couverture de rive par secteur. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Contour par profil, berges distinctes, cote moyenne et entrée/sortie documentées. Secteurs abrités selon exposition et végétation. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-083 Roselière inondée](../../06-wetlands/WAT-083-flooded-reedbed/README.md) · [WAT-096 Berge végétalisée basse](../../07-banks-beds/WAT-096-low-vegetated-bank/README.md) · [WAT-114 Ondes de vent de petit plan d'eau](../../09-water-effects/WAT-114-small-waterbody-wind-waves/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un vent faible puis plus marqué, avec effet différent en zone abritée. Observer le long de la rive basse et en panorama. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Pool ou autre profil natif testé selon aire et ondes. Appliquer masque de ripples et variantes de saison depuis météo. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Choisir budgets de normales et d’instances de rive par distance. Préserver retraits et ouvertures visibles.

## Contrôles et livrables

Comparer zone ouverte/abritée à même vent global et vérifier l’apparition des rides avec fetch et pentes.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T42](../../../validation/scenarios.md#t42) · [T47](../../../validation/scenarios.md#t47) · [T62](../../../validation/scenarios.md#t62).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
