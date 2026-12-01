---
id: WAT-142
category: 11-tides-estuaries
source_title: "Vasière intertidale"
english_alias: "Intertidal mudflat"
source_type: "zone"
kind: WetlandZone
priority: Futur
status: Planned
---

# WAT-142 — Vasière intertidale

**Alias anglais** Intertidal mudflat · **Type** WetlandZone · **Priorité** Futur · [Index](../../../index.md#wat-142)

Sédiment fin découvert à marée basse, drainage par microchenaux et ligne humide persistante.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Transect de vasière témoin de 5–20 m, avec haut/bas estran. Relever limites de saturation et section des microchenaux. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Dépendance géologique pour les fines, évacuation vers mer et petite circulation d’eau au retrait. Même support pour les états tidal. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-131 Limon alluvial](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-131-alluvial-silt-deposit/README.md) · [GEO-132 Vase organique](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-132-organic-mud/README.md) · [WAT-135 Estran sableux à marée basse](../WAT-135-sandy-tidal-flat-at-low-tide/README.md) · [WAT-139 Chenaux de marée](../WAT-139-reversing-tidal-channel/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer retrait et drainage des petits bras avec luisance résiduelle, quelques secondes réelles au front. Montrer régime sans action d’érosion implicite. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Cote régionale, masques humides et matériau de vase. Limiter la turbidité à des conditions de remise en suspension documentées. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire microcanaux sous-pixel et conserver gradient humide macroscopique.

## Contrôles et livrables

Relever hauteur, temps de dessiccation et bilan des chenaux, et distinguer reflet de vase mouillée et eau libre dans une requête.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T44](../../../validation/scenarios.md#t44) · [T50](../../../validation/scenarios.md#t50) · [T52](../../../validation/scenarios.md#t52) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
