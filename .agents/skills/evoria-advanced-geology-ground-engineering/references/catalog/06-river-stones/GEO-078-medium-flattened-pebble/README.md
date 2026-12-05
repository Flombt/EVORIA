---
id: GEO-078
category: 06-river-stones
priority: P1
---

# GEO-078 — Galet moyen aplati

**EN** Medium flattened pebble (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Forme discoïde non parfaite, faces usées.
- **Usage** Banc de rivière.
- **Parent, composants ou comparateurs** Parent siliceux GEO-001/GEO-045 ou autre parent du bassin.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-045 Quartzite](../../03-metamorphic/GEO-045-quartzite/README.md)

## Diagnostic et échelle

Claste dont le petit axe est nettement inférieur aux deux autres. Adoucir le bord par usure, préserver courbures différentes entre dessus et dessous.

- **Échelle de production** a,b,c cibles 85 × 57 × 23 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Collecter photos dessus, chant et dessous au réglet, et groupe naturel de galets aplatis en dépôt.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter disque incomplet non circulaire, sections aux épaisseurs changeantes et lèvre qui ne ferme pas une symétrie parfaite.
- **PBR, UV et bake** UV à travers le chant sans étirement du grain. Brillance de l’usure limitée selon témoin, petites dépressions à la normal.
- **Variantes** Aplati souple, un côté plus épais et lèvre à légère cassure.

## Implantation, états et rendu Unity

- **Placement** Poser sur grande face ou en imbrication attestée. Ruissellement et film humide viennent du système fluide.
- **Représentation et collisions** LOD protège le chant en vue rase, motif en patch au loin. Collider de banc pour la marche, aucun dans le galet.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Contrôler rapport d’axes et effet 'pancake'. Comparer aux plaques anguleuses GEO-043.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Spécimen de plage pour la forme du claste et sa matière. Sélectionner des témoins fluviaux distincts pour le placement. Réemploi à vérifier. [Open University — Carbis Bay Pebble](../../../sources.md#ou-pebble)

Pour engager cette production, utiliser le [prompt de GEO-078](PROMPT.md).
