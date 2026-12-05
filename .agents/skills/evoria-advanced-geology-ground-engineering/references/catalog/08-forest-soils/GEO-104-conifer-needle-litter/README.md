---
id: GEO-104
category: 08-forest-soils
priority: P1
---

# GEO-104 — Litière d'aiguilles

**EN** Conifer needle litter (alias de production). **Type** matériau/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Aiguilles accumulées, cônes rares, couches.
- **Usage** Sous conifères.
- **Parent, composants ou comparateurs** Organes arbre de conifère, substrats GEO-105/GEO-106.
- **Fiches liées** [GEO-105 Litière fragmentée](../../08-forest-soils/GEO-105-fragmented-forest-litter/README.md) · [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md)

## Diagnostic et échelle

Aiguilles mortes en couches et fines, éventuellement cônes et débris documentés. Les aiguilles d’arbres différents ne partagent pas systématiquement taille et groupement.

- **Échelle de production** Éprouvette 1 × 1 m, longueur et largeur d’aiguilles selon espèce source. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photo de litière sous conifère déterminé, macro orientée avec règle et profondeur. Relever ancienneté et disposition des cônes.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Distribuer courbes et aiguilles avec regroupements irréguliers et orientations par sous-zone. Limiter grandes instances aux organes reconnaissables.
- **PBR, UV et bake** Texture de base fondue avec fines, normal fine adaptée au mip, teintes issues de l’état mort et absorptions documentées pour quelques organes.
- **Variantes** Poche récente sous arbre et mélange dégradé vers GEO-105 en périphérie.

## Implantation, états et rendu Unity

- **Placement** Sous conifères du biome, densité guidée par couronne, vent et abri lorsque données disponibles, pas uniformément sous toutes les essences.
- **Représentation et collisions** Matériau dominant à mi-distance, géométrie regroupée pour aiguilles proches et cônes rares. Collider du sol seul.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Contrôler le relief en rase lumière et éviter spaghettis rectilignes, tapis uniforme et spec scintillante.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-27](../../../validation/scenarios.md#rg-27), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)
- Illustrations et profils pour comparer couleur, texture et épaisseur. Vérifier la licence de l’image choisie et sa provenance. [USDA NRCS — A Soil Profile](../../../sources.md#nrcs-horizon-photo)

Pour engager cette production, utiliser le [prompt de GEO-104](PROMPT.md).
