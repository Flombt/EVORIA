---
id: WAT-079
category: 06-wetlands
source_title: "Marais d'eau douce"
english_alias: "Freshwater marsh"
source_type: "zone"
kind: WetlandZone
priority: V2
status: Planned
---

# WAT-079 — Marais d'eau douce

**Alias anglais** Freshwater marsh · **Type** WetlandZone · **Priorité** V2 · [Index](../../../index.md#wat-079)

Mosaïque d'eau peu profonde, sol saturé et végétation émergente; micro-ondes dans les trouées.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de 6–15 m en mosaïque. Cartographier hauteur libre, sol saturé et ouvertures d’eau distinctes. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Enveloppe de niveau et zones d’humidité, microchenaux et exutoire par drainage. Lier peuplements approuvés. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-132 Vase organique](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-132-organic-mud/README.md) · [WAT-083 Roselière inondée](../WAT-083-flooded-reedbed/README.md) · [WAT-084 Marge à joncs](../WAT-084-rush-fringe/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer de petites rides dans les trouées et un passage du niveau bas au haut. Inspecter une coupe transversale à la marge. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Patch d’eau peu profonde et profils météo/niveau, masques de sol et végétation séparés, débits de drainage documentés. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Instances par zone et simplification des petites flaques selon couverture. Préserver la mosaïque.

## Contrôles et livrables

Mesurer couverture mouillée, éprouver requêtes à la limite du sol saturé et éviter immersion uniforme des tiges.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T25](../../../validation/scenarios.md#t25) · [T47](../../../validation/scenarios.md#t47) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
