---
id: GEO-110
category: 08-forest-soils
priority: P1
---

# GEO-110 — Horizon A organo-minéral

**EN** Organo-mineral A horizon (alias de production). **Type** matériau/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Agrégats, racines fines et grains.
- **Usage** Coupe ou zone érodée.
- **Parent, composants ou comparateurs** Au-dessus d’E/B/C éventuels, lien GEO-106 et GEO-107.
- **Fiches liées** [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md) · [GEO-107 Sol à humus de type mull](../../08-forest-soils/GEO-107-mull-humus-form/README.md)

## Diagnostic et échelle

Horizon minéral de surface ou sous O avec accumulation organique et/ou traits génétiques selon la nomenclature FAO. Agrégats, racines et grains varient.

- **Échelle de production** Coupe 0,80 × 0,45 m, épaisseur A à mesurer par profil. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Relever un A d’une coupe donnée avec taille des agrégats, abondance racines et limites, comparer sec/humide.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Générer agrégats mêlés à matrice minérale, racines à partir d’attaches réelles et petites poches. Sculptures de coupe en volume léger.
- **PBR, UV et bake** Lier Base Color et roughness aux agrégats et particules, bake pores fins. Masques de litière du dessus hors couleur de coupe.
- **Variantes** A riche en structure grumeleuse et A à grains plus visibles selon deux profils.

## Implantation, états et rendu Unity

- **Placement** Utiliser seulement visible sur sol nu ou coupe. Continuer vers zones végétalisées et parent pédologique avec masques alignés.
- **Représentation et collisions** Terrain Layer/patch et volume court sur coupe exposée. Collider de berge global, aucun par agrégat.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Contrôler texture et limites, ni terre brun uniforme ni O par simple teinte. Vérifier raccord vers GEO-111 ou GEO-112 seulement si le pédon le prévoit.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Horizons O, A, E, B, C et R, notation génétique. Source à citer, droits des illustrations à vérifier. [FAO — Soil horizon designations](../../../sources.md#fao-horizons)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Illustrations et profils pour comparer couleur, texture et épaisseur. Vérifier la licence de l’image choisie et sa provenance. [USDA NRCS — A Soil Profile](../../../sources.md#nrcs-horizon-photo)

Pour engager cette production, utiliser le [prompt de GEO-110](PROMPT.md).
