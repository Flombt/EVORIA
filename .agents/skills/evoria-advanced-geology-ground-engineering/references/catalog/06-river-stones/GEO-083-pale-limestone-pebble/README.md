---
id: GEO-083
category: 06-river-stones
priority: P2
---

# GEO-083 — Galet calcaire clair

**EN** Pale limestone pebble (alias de production). **Type** mesh/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Surface usée, petites traces de dissolution possibles.
- **Usage** Rivière carbonatée.
- **Parent, composants ou comparateurs** GEO-019, possible GEO-020 si banc correspondant.
- **Fiches liées** [GEO-019 Calcaire compact](../../02-sedimentary/GEO-019-compact-limestone/README.md) · [GEO-020 Calcaire oolithique](../../02-sedimentary/GEO-020-oolitic-limestone/README.md)

## Diagnostic et échelle

Claste de carbonate usé qui peut montrer petits creux de dissolution. Leur présence et géométrie dépendent du site. La matière claire garde du relief.

- **Échelle de production** a,b,c cibles 74 × 52 × 34 mm, creux cibles 1–4 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher galet calcaire avéré avec photos diffuse et rasante, repère de dimension et une face tachée de dépôt.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Arrondir contours de façon irrégulière et modeler quelques creux naturels, sans porosité uniforme. Ajouter pan d’appui érodé.
- **PBR, UV et bake** Valeur claire non écrêtée, normal faible et map de dissolution distincte de l’eau. Filtrer les creux minuscules en mips.
- **Variantes** Pâle massif, variante piquée seulement si source site et patine au pied.

## Implantation, états et rendu Unity

- **Placement** Utiliser dans rivière carbonatée et regrouper avec apport de même bassin, exclure l’inférence à la couleur seule.
- **Représentation et collisions** Instance ou patch. LOD garde silhouette, pas de collider par galet. Contrôler contraste sous réfraction fournie par l’eau.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `alternate` · valley-sandstone = `alternate` · carbonate-karst = `preferred` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Opposer à quartz laiteux et contrôler fonte des contours au blanc studio. Regarder sans et avec eau.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)

Pour engager cette production, utiliser le [prompt de GEO-083](PROMPT.md).
