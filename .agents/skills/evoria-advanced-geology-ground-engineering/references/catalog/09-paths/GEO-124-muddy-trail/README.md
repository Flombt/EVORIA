---
id: GEO-124
category: 09-paths
priority: P1
---

# GEO-124 — Sentier boueux

**EN** Muddy trail (alias de production). **Type** surface/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Matrice fine, creux et rugosité distincte à l'état sec.
- **Usage** Chemin après pluie, état du système fluides.
- **Parent, composants ou comparateurs** GEO-116 ou autre texture fine selon témoin, GEO-133.
- **Fiches liées** [GEO-116 Sol argileux forestier](../../08-forest-soils/GEO-116-clayey-forest-soil/README.md) · [GEO-133 Boue argileuse](../../10-sediments/GEO-133-clay-rich-mud/README.md)

## Diagnostic et échelle

Surface fine humide dans les dépressions, compaction et traces locales possibles. Distinguer film, boue statique et matériau qui se déplace.

- **Échelle de production** Coupon 2,6 × 1,6 m, creux cibles 1–6 cm et épaisseur d’état à confirmer. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer plan sec, post-pluie et macro d’un creux. Relever pente et granulométrie avant de choisir la teinte et le masque.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Faire creux et bordures de tassement dans terrain. Deux couches contrôlables, matrice et film local. État de dessiccation séparé si observé.
- **PBR, UV et bake** Masque de roughness progressif à la matrice. Piscine/reflets appartiennent au rendu eau. Conserver normal et couleur sèche étalonnées.
- **Variantes** Humide discontinu, petites flaques si demande hydro et état sec du même tracé.

## Implantation, états et rendu Unity

- **Placement** Après pluie dans zones de rétention, l’eau et le temps viennent du fournisseur choisi. Fallback scène sec ou état d’essai horodaté.
- **Représentation et collisions** Collider de sol et tag boue paramétrés par contact. Le test du Player distingue coût des deux états.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Identifier où l’eau disparaît en séchant, éviter vernis uniforme et changement de collision avec la couleur seule.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-22](../../../validation/scenarios.md#rg-22), [RG-25](../../../validation/scenarios.md#rg-25), [RG-26](../../../validation/scenarios.md#rg-26), [RG-27](../../../validation/scenarios.md#rg-27), [RG-30](../../../validation/scenarios.md#rg-30), [RG-38](../../../validation/scenarios.md#rg-38). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Descripteurs de texture, structure, délimitations, pierres, racines et drainage. Vérifier droits des figures. [FAO — Guidelines for Soil Description](../../../sources.md#fao-soils)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-124](PROMPT.md).
