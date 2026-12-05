---
id: GEO-115
category: 08-forest-soils
priority: P2
---

# GEO-115 — Sol limoneux forestier

**EN** Silty forest soil (alias de production). **Type** matériau/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Surface fine, agrégats et croûte possible.
- **Usage** Bas de pente et dépôts fins.
- **Parent, composants ou comparateurs** Matériau fin, liens GEO-110 et GEO-131 selon environnement.
- **Fiches liées** [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-131 Limon alluvial](../../10-sediments/GEO-131-alluvial-silt-deposit/README.md)

## Diagnostic et échelle

Sol fin à expression limoneuse selon analyse. Croûte ou agrégats dépendent de la structure et des conditions de surface, la teinte seule ne donne pas une texture.

- **Échelle de production** Patch 1 × 1 m, classe limoneuse de terre fine issue d’une mesure. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Collecter profil limoneux identifié et macro de croûte ou agrégat sec à l’échelle, comparer au même témoin humide.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Façonner matrice fine, petites mottes et plages encroûtées uniquement si observées. Garder fentes et ondulations de faible ampleur.
- **PBR, UV et bake** Relief plus fin que GEO-114, mips et variation de texture liée au tassement. Ajuster mat sec et état humide via provider.
- **Variantes** A régulier agrégé et surface encroûtée locale après séchage, si deux contextes étayés.

## Implantation, états et rendu Unity

- **Placement** Bas de pente ou profil à apport fin avéré. Tester la transition du dépôt récent au sol développé avec organique.
- **Représentation et collisions** Layer de sol, patch si croûte particulière, collider du terrain. Mesurer normal et variation en rase lumière.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `preferred` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer matrice à GEO-114 et GEO-131. Refuser grains grossiers peints ou craquelures argileuses partout.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descripteurs de texture, structure, délimitations, pierres, racines et drainage. Vérifier droits des figures. [FAO — Guidelines for Soil Description](../../../sources.md#fao-soils)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Profils photographiés, dont Spodosols et Histosols. Approche USDA, aucune correspondance automatique avec la carte. Vérifier le crédit de chaque photo. [USDA NRCS — The Twelve Orders of Soil Taxonomy](../../../sources.md#nrcs-profiles)

Pour engager cette production, utiliser le [prompt de GEO-115](PROMPT.md).
