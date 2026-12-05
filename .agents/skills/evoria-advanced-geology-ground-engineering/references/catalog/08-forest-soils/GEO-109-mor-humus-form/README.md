---
id: GEO-109
category: 08-forest-soils
priority: P2
---

# GEO-109 — Sol à humus de type mor

**EN** Mor humus form (alias de production). **Type** matériau/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Accumulation organique distincte selon conditions.
- **Usage** Sol acide compatible, non partout.
- **Parent, composants ou comparateurs** GEO-104/GEO-105 et horizon minéral du profil, possible GEO-111.
- **Fiches liées** [GEO-104 Litière d'aiguilles](../../08-forest-soils/GEO-104-conifer-needle-litter/README.md) · [GEO-105 Litière fragmentée](../../08-forest-soils/GEO-105-fragmented-forest-litter/README.md) · [GEO-111 Horizon E éluvial](../../08-forest-soils/GEO-111-eluvial-e-horizon/README.md)

## Diagnostic et échelle

Humus à accumulation organique distincte selon le référentiel, avec mélange minéral faible dans les horizons organiques caractéristiques. Ne confond pas avec tourbe et ne déduit pas le pH de la couleur.

- **Échelle de production** Coupe témoin 0,70 × 0,50 m, épaisseur de couche organique relevée. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Choisir coupe mor identifiée, vue de la limite organique-minérale et macro d’un domaine fibreux au réglet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Modéliser une nappe organique distincte aux épaisseurs variables. Garder les détails de décomposition, racines et limites relevées.
- **PBR, UV et bake** Textures par types organiques, contrastes de matrice et détail fibreux, pas de noir uniforme. Masques d’état séparés.
- **Variantes** Témoin avec épaisseur relevée et variante locale plus mince si attestée.

## Implantation, états et rendu Unity

- **Placement** Réserver à station compatible et profil confirmé. Documenter couvert, drainage, matière et interprétation du site.
- **Représentation et collisions** Éprouvette stratifiée et layer de surface si demandé. Collision du terrain, LOD conserve discontinuité de section.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à GEO-108 et GEO-138 en coupe et contexte. Vérifier les critères structuraux de la nomenclature.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-27](../../../validation/scenarios.md#rg-27). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)
- Horizons O, A, E, B, C et R, notation génétique. Source à citer, droits des illustrations à vérifier. [FAO — Soil horizon designations](../../../sources.md#fao-horizons)
- Profils photographiés, dont Spodosols et Histosols. Approche USDA, aucune correspondance automatique avec la carte. Vérifier le crédit de chaque photo. [USDA NRCS — The Twelve Orders of Soil Taxonomy](../../../sources.md#nrcs-profiles)

Pour engager cette production, utiliser le [prompt de GEO-109](PROMPT.md).
