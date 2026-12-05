---
id: GEO-079
category: 06-river-stones
priority: P1
---

# GEO-079 — Galet ovoïde

**EN** Ovoid pebble (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Axes inégaux, asymétrie discrète.
- **Usage** Lit de rivière.
- **Parent, composants ou comparateurs** Parent local choisi, GEO-001 ou GEO-045 possibles.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-045 Quartzite](../../03-metamorphic/GEO-045-quartzite/README.md)

## Diagnostic et échelle

Une forme ovoïde n’exige aucune symétrie de révolution. Renflement décentré, petites faces usées et appui naturel peuvent coexister.

- **Échelle de production** a,b,c cibles 76 × 50 × 36 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre deux silhouettes perpendiculaires d’un claste ovoïde avec réglet et macro du pan abrasé.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Ébaucher sections inégales le long du grand axe, déplacer un renflement et sculpter un aplatissement d’appui. Limiter bruit de forme.
- **PBR, UV et bake** Bake peau usée et défauts peu profonds. Le même matériau interne continue sur les deux pans, sans bruit isotrope amplifié.
- **Variantes** Renflement décalé à gauche ou en diagonale, terminal plus effilé sur une variante non miroir.

## Implantation, états et rendu Unity

- **Placement** Positionner via appui et matrice, varier lacet et inclinaison modérément. Comparer galets du même banc.
- **Représentation et collisions** Instance groupée, pas de rigidbody ni de collider autonome. LOD garde désaxement du contour.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser œuf parfait. Vérifier rapport a,b,c et géométrie d’appui à ras du lit.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Spécimen de plage pour la forme du claste et sa matière. Sélectionner des témoins fluviaux distincts pour le placement. Réemploi à vérifier. [Open University — Carbis Bay Pebble](../../../sources.md#ou-pebble)

Pour engager cette production, utiliser le [prompt de GEO-079](PROMPT.md).
