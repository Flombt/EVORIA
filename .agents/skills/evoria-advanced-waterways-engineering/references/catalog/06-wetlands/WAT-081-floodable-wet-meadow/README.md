---
id: WAT-081
category: 06-wetlands
source_title: "Prairie humide inondable"
english_alias: "Floodable wet meadow"
source_type: "zone/état"
kind: WetlandZone
priority: V2
status: Planned
---

# WAT-081 — Prairie humide inondable

**Alias anglais** Floodable wet meadow · **Type** WetlandZone · **Priorité** V2 · [Index](../../../index.md#wat-081)

Inondation par faible lame d'eau selon altitude; herbes émergentes et drainage progressif.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Gabarit de 15–40 m avec faible lame d’eau. Relever les altitudes clés des premiers couloirs d’inondation et les zones restant sèches. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Relier débordement à cote, terrain et drain. Préserver emprise des herbes, pentes autorisées et parcelles verrouillées. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-096 Berge végétalisée basse](../../07-banks-beds/WAT-096-low-vegetated-bank/README.md) · [WAT-127 Crue de rivière](../../10-hydrologic-states/WAT-127-river-flood/README.md) · [WAT-129 Débordement de bassin](../../10-hydrologic-states/WAT-129-reservoir-overflow-state/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer montée successive dans les creux puis retrait et humidité résiduelle. Observer le mouvement des pointes d’herbes à vitesse réelle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Masque de niveau guidé par relief ou solveur mutualisé si propagation requise. Tiges émergentes et matériau humide raccordés. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper herbe par zones et réduire microreflets, garder le front mobile et la cote exacte.

## Contrôles et livrables

Comparer cartographie d’emprise aux altitudes, bilan de retrait et contact des plantes en plusieurs zones.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T10](../../../validation/scenarios.md#t10) · [T25](../../../validation/scenarios.md#t25) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
