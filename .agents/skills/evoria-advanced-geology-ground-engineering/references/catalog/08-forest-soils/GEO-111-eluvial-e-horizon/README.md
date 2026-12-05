---
id: GEO-111
category: 08-forest-soils
priority: P2
---

# GEO-111 — Horizon E éluvial

**EN** Eluvial E horizon (alias de production). **Type** matériau/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Couche appauvrie souvent plus claire, si présente.
- **Usage** Profil pédologique compatible.
- **Parent, composants ou comparateurs** Entre A ou O et sous-sol d’un profil compatible, comparer GEO-112.
- **Fiches liées** [GEO-112 Horizon B d'accumulation ou transformation](../../08-forest-soils/GEO-112-b-horizon-of-accumulation-or-alteration/README.md)

## Diagnostic et échelle

Horizon E défini par perte de constituants lors de la pédogenèse. Plus clair ou grossier dans certains profils, la décoloration seule ne suffit pas.

- **Échelle de production** Coupe 0,65 × 0,45 m, épaisseur et ondulation de limite prises au témoin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer photos de Spodosols de NRCS et un profil E annoté avec délimitation et granulométrie. Prendre l’échelle verticale.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Relier zone éluviée à profil 3D de la coupe et modeler les langues seulement sur témoin. Dessiner limite irrégulière, grains minéraux et peu d’aplats.
- **PBR, UV et bake** Masques contigus A/E/B, normal discrète conforme au grain, humide et éclairage de la coupe séparés de la couleur diagnostique.
- **Variantes** E net et variante à limite progressive documentée en plan et en tranche.

## Implantation, états et rendu Unity

- **Placement** Coupe de profil compatible attesté. Possibilité d’absence d’E dans la forêt et dans les coupes d’érosion. Sélectionner via profil.
- **Représentation et collisions** Patch/coupe seulement si visible, texture en bande et faible vrai relief. Un collider de coupe au besoin.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser une bande blanche obligatoire dans toutes les berges ou une couche de sable collée sans contexte.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Horizons O, A, E, B, C et R, notation génétique. Source à citer, droits des illustrations à vérifier. [FAO — Soil horizon designations](../../../sources.md#fao-horizons)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Profils photographiés, dont Spodosols et Histosols. Approche USDA, aucune correspondance automatique avec la carte. Vérifier le crédit de chaque photo. [USDA NRCS — The Twelve Orders of Soil Taxonomy](../../../sources.md#nrcs-profiles)

Pour engager cette production, utiliser le [prompt de GEO-111](PROMPT.md).
