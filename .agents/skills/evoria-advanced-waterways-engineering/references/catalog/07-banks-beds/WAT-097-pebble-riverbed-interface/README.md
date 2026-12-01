---
id: WAT-097
category: 07-banks-beds
source_title: "Fond de rivière de galets"
english_alias: "Pebble riverbed interface"
source_type: "interface"
kind: Bed
priority: V1
status: Planned
---

# WAT-097 — Fond de rivière de galets

**Alias anglais** Pebble riverbed interface · **Type** Bed · **Priorité** V1 · [Index](../../../index.md#wat-097)

Bathymétrie visible, tailles cohérentes et occlusion par l'eau; animation des caustiques, pas du fond entier.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon de lit de 1–4 m. Relever bathymétrie et émergence de plusieurs clastes par coupe, et montage selon granulats du bassin. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Surface de fond à lier au thalweg et aux rives. Garder densité et volumes solides utiles aux interactions. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-077 Petit galet siliceux](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [GEO-081 Galet à bande de quartz](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-081-quartz-veined-pebble/README.md) · [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-123 Caustiques sous-marines](../../09-water-effects/WAT-123-dynamic-underwater-caustics/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer caustiques et surface au-dessus des galets fixes. Comparer les parties sèches et partiellement noyées lors du changement de cote. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Réutiliser matériaux GEO et laisser luminosité et réfraction changer par surface réelle. Prévoir patchs de fond et colliders agrégés. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Passer à relief filtré pour grains non lisibles, préserver quelques silhouettes et la bathymétrie.

## Contrôles et livrables

À surface et météo contrôlées, suivre déplacement des caustiques et disparition au-delà de profondeur ou sous ombre.

Dans le `.blend`, prévoir profil de fond ou traversée, références des solides et masque bathymétrique, avec hôte animé. Vérifier coupe, contacts et évolution optique au-dessus du fond selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T43](../../../validation/scenarios.md#t43) · [T44](../../../validation/scenarios.md#t44) · [T55](../../../validation/scenarios.md#t55).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
