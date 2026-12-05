---
id: GEO-138
category: 10-sediments
priority: P3
---

# GEO-138 — Tourbe

**EN** Peat (alias de production). **Type** dépôt/patch. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Matière végétale partiellement décomposée, structure fibreuse possible.
- **Usage** Zone tourbeuse uniquement si contexte adapté.
- **Parent, composants ou comparateurs** Matière végétale partiellement décomposée, comparaison GEO-106 GEO-109 GEO-132.
- **Fiches liées** [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md) · [GEO-109 Sol à humus de type mor](../../08-forest-soils/GEO-109-mor-humus-form/README.md) · [GEO-132 Vase organique](../../10-sediments/GEO-132-organic-mud/README.md)

## Diagnostic et échelle

Accumulation organique en contexte où la décomposition est ralentie, souvent saturé. Fibres reconnaissables selon état de décomposition. Tourbe et classe Histosol ne sont pas synonymes universels.

- **Échelle de production** Coupon 1 × 1 m et coupe 0,5 m de haut comme présentation, vraie profondeur à relever. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** NRCS Histosol comme comparateur de profil. Chercher coupe de tourbe site analogue, matériau fibreux ou décomposé et échelle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer masse organique stratifiée ou fibreuse selon coupe. Réserver fractures de dessiccation à fenêtre de surface compatible.
- **PBR, UV et bake** Base sombre nuancée, transmission/normal des fibres différenciées, varier l’état humide par données partagées. Conserver lecture de coupe.
- **Variantes** Tourbe fibreuse et matière plus humifiée avec deux références documentées.

## Implantation, états et rendu Unity

- **Placement** Seulement dans zone tourbeuse plausible avec hydrologie et couvert confirmés du profil. Matière peu adaptée aux sols ordinaires de la vallée.
- **Représentation et collisions** Patches et coupe, collider de sol construit par terrain. Cibles de portance seulement sur données et besoin gameplay autorisé.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `alternate` · valley-sandstone = `alternate` · carbonate-karst = `alternate` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Distinguer de mor et de vase en coupe. Rejeter texture brun-noir unique et plateau flottant sur eau.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-30](../../../validation/scenarios.md#rg-30). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Profils photographiés, dont Spodosols et Histosols. Approche USDA, aucune correspondance automatique avec la carte. Vérifier le crédit de chaque photo. [USDA NRCS — The Twelve Orders of Soil Taxonomy](../../../sources.md#nrcs-profiles)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Horizons O, A, E, B, C et R, notation génétique. Source à citer, droits des illustrations à vérifier. [FAO — Soil horizon designations](../../../sources.md#fao-horizons)
- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)
- Photo d’une coupe de tourbe par R. M. Flores. L’Everglades est un comparateur de coupe, choisir un analogue tempéré pour le site. [USGS Professional Paper 1625-A — Figure WF-35](../../../sources.md#usgs-peat)

Pour engager cette production, utiliser le [prompt de GEO-138](PROMPT.md).
