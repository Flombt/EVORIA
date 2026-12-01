---
id: WAT-072
category: 05-standing-water
source_title: "Lac moyen"
english_alias: "Medium lake"
source_type: "plan d'eau"
kind: Reservoir
priority: V2
status: Planned
---

# WAT-072 — Lac moyen

**Alias anglais** Medium lake · **Type** Reservoir · **Priorité** V2 · [Index](../../../index.md#wat-072)

Représentation à tuiles ou surface native, vent par secteur, transition de profondeur et rives.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Classe de production de l’ordre de 100–500 m si territoire adapté. Donner mesures requises de bathymétrie et de vent par secteur. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Partager datum, niveau et phase entre tuiles ou surface native. Ancrer les rives et le point d’exutoire séparément. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-071 Petit lac forestier](../WAT-071-small-forest-lake/README.md) · [WAT-101 Plage lacustre](../../07-banks-beds/WAT-101-lakeshore-beach-interface/README.md) · [WAT-147 Houle de longue période](../../12-marine/WAT-147-long-period-swell/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer deux directions de vent et l’effet de profondeurs qui varient vers le bord. Observer au passage entre tuiles. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Comparer surface native et tuilage à champ partagé. Ajuster longueur d’onde, finesse du bord et optique locale. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Dédier tessellation et coût de caustique aux premiers plans. Grouper la simulation de surface.

## Contrôles et livrables

Vérifier phase et réfraction aux raccords de tuiles, tester les profils de qualité et le bord en vue rapprochée.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T32](../../../validation/scenarios.md#t32) · [T45](../../../validation/scenarios.md#t45) · [T47](../../../validation/scenarios.md#t47) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
