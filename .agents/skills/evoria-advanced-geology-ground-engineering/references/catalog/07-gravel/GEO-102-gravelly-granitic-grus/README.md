---
id: GEO-102
category: 07-gravel
priority: P1
---

# GEO-102 — Arène granitique graveleuse

**EN** Gravelly granitic grus (alias de production). **Type** granulat/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains libérés par altération, quartz et feldspath.
- **Usage** Pente granitique et sentier.
- **Parent, composants ou comparateurs** Altération de GEO-001/GEO-002, lien GEO-113 et GEO-066.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-002 Granite à gros grains](../../01-igneous/GEO-002-coarse-grained-granite/README.md) · [GEO-066 Bloc arrondi d'altération](../../05-forest-boulders/GEO-066-spheroidally-weathered-corestone/README.md) · [GEO-113 Horizon C altéré](../../08-forest-soils/GEO-113-weathered-c-horizon/README.md)

## Diagnostic et échelle

L’arène granitique est un produit meuble local d’altération et désagrégation. Quartz, feldspaths altérés et micas subsistants varient. Ne pas traiter les grains comme des galets fluviaux uniformes.

- **Échelle de production** Patch 1,00 × 0,80 m, grains cibles sable à b 12 mm selon coupe. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer granite altéré USGS et un profil BRGM ou photo d’arène locale exposée au réglet, distinguer les cristaux dégagés.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer matrice sableuse et petits clastes désagrégés avec liens au grain de roche mère. Prévoir raccord de saprolite résiduelle en coupe.
- **PBR, UV et bake** Masques quartz/particules feldspathiques et fines. Moduler rugosité à échelle mesurée, cibles mm indépendantes de la texture du bloc.
- **Variantes** Fins quartzofeldspathiques et poche plus graveleuse autour du cœur de bloc altéré.

## Implantation, états et rendu Unity

- **Placement** Pente granitique, chemin haut et transition C/R. Réserver au profil correspondant ou unité source équivalente justifiée.
- **Représentation et collisions** Terrain Layer réutilisable et patch de peau. Collider terrain, petits grains au bake. Mesurer mix avec dalle et sol à litière.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `conditional` · valley-sandstone = `alternate` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier continuité grain-grus-roche au zoom et distinguer le sable transporté de GEO-129.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-23](../../../validation/scenarios.md#rg-23). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)
- Carte et notices pour un analogue de site français. Lire feuille, échelle et formation avant de rapprocher deux lithologies. Droits de chaque donnée et fond à vérifier. [BRGM — InfoTerre](../../../sources.md#brgm-geology)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)

Pour engager cette production, utiliser le [prompt de GEO-102](PROMPT.md).
