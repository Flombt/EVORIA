---
id: GEO-112
category: 08-forest-soils
priority: P2
---

# GEO-112 — Horizon B d'accumulation ou transformation

**EN** B horizon of accumulation or alteration (alias de production). **Type** matériau/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Structure et couleurs selon processus réel.
- **Usage** Coupe de berge ou talus documenté.
- **Parent, composants ou comparateurs** GEO-110, GEO-111 en dessus si présents et matériau C GEO-113.
- **Fiches liées** [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-111 Horizon E éluvial](../../08-forest-soils/GEO-111-eluvial-e-horizon/README.md) · [GEO-113 Horizon C altéré](../../08-forest-soils/GEO-113-weathered-c-horizon/README.md)

## Diagnostic et échelle

B se définit par traits d’accumulation, transformation, structure ou combinaison selon sous-horizon retenu. Couleurs et revêtements argileux ou oxydes requièrent observation.

- **Échelle de production** Coupe 0,80 × 0,55 m, épaisseur, limites et agrégats mesurés. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre coupe annotée avec désignation du B, macro de structure/péd et éventuels revêtements, puis vue au réglet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire structure du pédon choisi, blocs anguleux ou autre morphologie conforme. Rendre gradients et poches à vraie profondeur de coupe.
- **PBR, UV et bake** Masques distincts des revêtements et de la matrice. Bake pores fins et joints de peds, relief réel pour les volumes visibles.
- **Variantes** Deux sections éclairées du même profil, variant rédox si autre profil identifié.

## Implantation, états et rendu Unity

- **Placement** Placer dans coupe artificielle légitime du laboratoire ou berge érodée cohérente. Garder profondeur et continuité adjacentes.
- **Représentation et collisions** Coupe modulaire à collider continu où accessible, material layer seulement si exposition probable. Pas de collision par agrégat.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier caractère diagnostique et éviter B orange uniforme assigné à tout sol. Les contacts et racines restent cohérents.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-33](../../../validation/scenarios.md#rg-33). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Horizons O, A, E, B, C et R, notation génétique. Source à citer, droits des illustrations à vérifier. [FAO — Soil horizon designations](../../../sources.md#fao-horizons)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Illustrations et profils pour comparer couleur, texture et épaisseur. Vérifier la licence de l’image choisie et sa provenance. [USDA NRCS — A Soil Profile](../../../sources.md#nrcs-horizon-photo)

Pour engager cette production, utiliser le [prompt de GEO-112](PROMPT.md).
