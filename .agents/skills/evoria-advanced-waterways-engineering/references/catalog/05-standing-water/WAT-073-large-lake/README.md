---
id: WAT-073
category: 05-standing-water
source_title: "Grand lac"
english_alias: "Large lake"
source_type: "plan d'eau"
kind: Reservoir
priority: Futur
status: Planned
---

# WAT-073 — Grand lac

**Alias anglais** Large lake · **Type** Reservoir · **Priorité** Futur · [Index](../../../index.md#wat-073)

Surface lointaine à LOD, vagues liées au fetch et zones abritées; échelle hors première vallée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Classe de production au-delà du gabarit moyenne portée, à caractériser sur un autre territoire. Mesurer fetch et horizon selon relief. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Même niveau pour étendue et rives connectées. Ancrer points d’observation proches et lointains et exutoire explicitement. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-072 Lac moyen](../WAT-072-medium-lake/README.md) · [WAT-114 Ondes de vent de petit plan d'eau](../../09-water-effects/WAT-114-small-waterbody-wind-waves/README.md) · [WAT-146 Océan au large](../../12-marine/WAT-146-offshore-ocean/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer l’onde de vent prolongé puis la zone sous le vent d’un cap. Comparer une vue élevée et une vue de rive. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface native ou spectres régionaux, repli distant stable. Conserver optique et relief de bord; prendre données de fetch. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Vérifier les LOD de paysage et mise à jour des reflets, garder l’horizon sans lignes de tuiles.

## Contrôles et livrables

Comparer amplitude et lectures sur 3 distances. Enregistrer GPU/VRAM, stabilité et variation selon vent.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T32](../../../validation/scenarios.md#t32) · [T47](../../../validation/scenarios.md#t47) · [T60](../../../validation/scenarios.md#t60) · [T62](../../../validation/scenarios.md#t62).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
