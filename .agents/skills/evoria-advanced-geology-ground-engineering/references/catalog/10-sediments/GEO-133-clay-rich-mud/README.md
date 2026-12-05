---
id: GEO-133
category: 10-sediments
priority: P2
---

# GEO-133 — Boue argileuse

**EN** Clay-rich mud (alias de production). **Type** dépôt/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Agrégats humides, creux et fissures au séchage.
- **Usage** Bas-fond à substrat compatible.
- **Parent, composants ou comparateurs** Dépôt à fines argileuses, GEO-116 GEO-124 comme comparateurs.
- **Fiches liées** [GEO-116 Sol argileux forestier](../../08-forest-soils/GEO-116-clayey-forest-soil/README.md) · [GEO-124 Sentier boueux](../../09-paths/GEO-124-muddy-trail/README.md)

## Diagnostic et échelle

Une boue à composante argileuse peut changer de forme en séchant. Réseau de fissures et déformation des bords selon matériau et histoire hydrique. La phase liquide mobile est distincte.

- **Échelle de production** Patch 1 × 0,8 m, cases de fissure cibles 2–12 cm seulement si relevées. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher même dépôt humide/sec avec repère du profil des fissures. Relever largeur, zones non fissurées et retrait réellement observé.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire état humide agrégé avec creux lissés, puis coupe sèche avec réseaux irréguliers interrompus, forme de plaques conditionnelle.
- **PBR, UV et bake** Masques d’état et variation lente de roughness, séparation des reflets d’eau. LOD1 conserve grandes fentes visibles, micro-pore au bake.
- **Variantes** Masse humide, peau sèche partiellement fendue et coupe de dépôt si témoin.

## Implantation, états et rendu Unity

- **Placement** Bas-fonds et creux sur substrat compatible. Maintenir le même datum pour immersion et saturation via fluides/météo.
- **Représentation et collisions** Couche et patch statique de dessiccation, collision de terrain. Coupler un solver seulement si fluides le fournit. Mesurer le delta des états.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer humidité/rugosité et changement géométrique. Rejeter craquelure hexagonale universelle ou faux solver par matériau.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26), [RG-27](../../../validation/scenarios.md#rg-27), [RG-30](../../../validation/scenarios.md#rg-30), [RG-38](../../../validation/scenarios.md#rg-38). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Descripteurs de texture, structure, délimitations, pierres, racines et drainage. Vérifier droits des figures. [FAO — Guidelines for Soil Description](../../../sources.md#fao-soils)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)

Pour engager cette production, utiliser le [prompt de GEO-133](PROMPT.md).
