---
id: GEO-116
category: 08-forest-soils
priority: P2
---

# GEO-116 — Sol argileux forestier

**EN** Clayey forest soil (alias de production). **Type** matériau/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Agrégats cohésifs, fissures si dessiccation.
- **Usage** Terrain à drainage adapté.
- **Parent, composants ou comparateurs** Substrat argileux de GEO-110/GEO-112, lien GEO-100 et GEO-133.
- **Fiches liées** [GEO-100 Gravier à fines argileuses](../../07-gravel/GEO-100-clayey-matrix-gravel/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-112 Horizon B d'accumulation ou transformation](../../08-forest-soils/GEO-112-b-horizon-of-accumulation-or-alteration/README.md) · [GEO-133 Boue argileuse](../../10-sediments/GEO-133-clay-rich-mud/README.md)

## Diagnostic et échelle

Texture riche en argile selon système retenu. Cohésion, structure et retrait dépendent des minéraux, de l’eau et du profil. Les craquelures nécessitent un état de dessiccation approprié.

- **Échelle de production** Patch 1 × 1 m, classe texturale mesurée et fissures cibles 0,5–8 mm si documentées. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Relever classe, agrégats et fissures dans une station identifiée, avec mesure et vue mouillé puis sec si possible.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter blocs/peds aux contacts cohérents et fissures irrégulières non systématiques. Cibles de fissures à confirmer par témoin.
- **PBR, UV et bake** PBR séparer peau humide, matrice, fines et profondeur du relief. Garder le vrai volume des plus grandes fissures visibles au rasant.
- **Variantes** Terrain agrégé humide et état local séché avec réseau distinct seulement si preuves.

## Implantation, états et rendu Unity

- **Placement** Réserver au profil de drainage et substrat adaptés, gérer eau et boue circulante dans interface fluides.
- **Représentation et collisions** Layer et patch statique de dessiccation si demandé. Pas de collision de chaque motte, contrôleur sur enveloppe.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier que variante humide conserve relief logique sans craquelure héritée partout. Comparer à GEO-133 qui est un dépôt boueux.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26), [RG-30](../../../validation/scenarios.md#rg-30), [RG-37](../../../validation/scenarios.md#rg-37). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descripteurs de texture, structure, délimitations, pierres, racines et drainage. Vérifier droits des figures. [FAO — Guidelines for Soil Description](../../../sources.md#fao-soils)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Illustrations et profils pour comparer couleur, texture et épaisseur. Vérifier la licence de l’image choisie et sa provenance. [USDA NRCS — A Soil Profile](../../../sources.md#nrcs-horizon-photo)

Pour engager cette production, utiliser le [prompt de GEO-116](PROMPT.md).
