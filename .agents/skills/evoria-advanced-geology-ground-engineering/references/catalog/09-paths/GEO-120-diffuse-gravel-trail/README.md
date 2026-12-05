---
id: GEO-120
category: 09-paths
priority: P2
---

# GEO-120 — Sentier de gravier diffus

**EN** Diffuse gravel trail (alias de production). **Type** surface/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Densité variable, pas bande décorative uniforme.
- **Usage** Chemin à matériau local.
- **Parent, composants ou comparateurs** GEO-092/GEO-093/GEO-098, côté GEO-127.
- **Fiches liées** [GEO-092 Gravillon fin 4–8 mm](../../07-gravel/GEO-092-fine-gravel-4-8-mm/README.md) · [GEO-093 Gravillon moyen 8–16 mm](../../07-gravel/GEO-093-medium-gravel-8-16-mm/README.md) · [GEO-098 Gravier mélangé à terre](../../07-gravel/GEO-098-gravel-mixed-with-soil/README.md) · [GEO-127 Bord de sentier gravier-litière](../../09-paths/GEO-127-gravel-to-litter-trail-edge/README.md)

## Diagnostic et échelle

Couverture de clastes variable par retrait de fines, tassement et apport local. Le gravier ne recouvre pas toute la largeur de façon constante.

- **Échelle de production** Coupon 3,2 × 1,8 m, b 4–25 mm selon fraction retenue. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Plan haut d’un chemin à densité variable, macro et profil de bords irréguliers. Noter provenance des grains.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer un champ de densité longitudinal lié aux cupules et drainage. Composer taches non symétriques et quelques zones terre nue.
- **PBR, UV et bake** Height blend des gravillons émergeant et terre, UV à échelle du b. Paramètres mouillage et rugosité par composante.
- **Variantes** Gauche chargée et zone ponctuellement dispersée à variantes de bord.

## Implantation, états et rendu Unity

- **Placement** Sur chemin à gravier local, faire décroître densité au voisinage de l’habitat feuillu. Réserver eau stagnante aux creux réels testés.
- **Représentation et collisions** Terrain Layer et rares patches singuliers. Collider terrain, tag dominant par surface, benchmark densité.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à GEO-117, détecter répétition des taches, risque de bande unie et collage abrupt dans litière.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-120](PROMPT.md).
