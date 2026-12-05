---
id: GEO-113
category: 08-forest-soils
priority: P1
---

# GEO-113 — Horizon C altéré

**EN** Weathered C horizon (alias de production). **Type** matériau/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Fragments de matériau parental et matrice.
- **Usage** Transition vers roche mère.
- **Parent, composants ou comparateurs** Matériau parental altéré GEO-001 ou alternatif, transition GEO-102 et R.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-102 Arène granitique graveleuse](../../07-gravel/GEO-102-gravelly-granitic-grus/README.md)

## Diagnostic et échelle

Matériau parental peu affecté par les processus des horizons sus-jacents selon définition, avec degré d’altération variable. Il ne faut pas représenter C comme roche dure déjà nue.

- **Échelle de production** Coupe 0,90 × 0,60 m avec fragments cibles 5–80 mm pour témoin granitique. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Choisir coupe C vers R avec contexte, mesurer proportion de fragments et texture du matériau altéré, photo de cassure si présente.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire matrice avec fragments hérités et zones à structure du parent conservée quand attestées. Ouvrir la coupe à différents niveaux d’altération.
- **PBR, UV et bake** Roche parent et fraction meuble à grain cohérent, transition de rugosité graduée. Bake matrice et réelles silhouettes de fragments.
- **Variantes** Granite désagrégé et C à fragments d’un parent alternatif sourcé.

## Implantation, états et rendu Unity

- **Placement** Au bas de coupe ou talus, lier à source de dépôts compatibles. Continuer vers roche intacte ou transition exposée documentée.
- **Représentation et collisions** Patch de coupe, collider de terrain et limites conservées au LOD. Texture de fond à l’échelle de fragments.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier passage matériau altéré–socle et absence de tracé universel de niveau. Comparer aux colluvions transportées.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Horizons O, A, E, B, C et R, notation génétique. Source à citer, droits des illustrations à vérifier. [FAO — Soil horizon designations](../../../sources.md#fao-horizons)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)

Pour engager cette production, utiliser le [prompt de GEO-113](PROMPT.md).
