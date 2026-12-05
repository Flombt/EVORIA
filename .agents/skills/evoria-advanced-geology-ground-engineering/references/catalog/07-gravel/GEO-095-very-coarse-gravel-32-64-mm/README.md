---
id: GEO-095
category: 07-gravel
priority: P2
---

# GEO-095 — Gravier très grossier 32–64 mm

**EN** Very coarse gravel 32–64 mm (alias de production). **Type** granulat/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Clastes visibles en silhouette au premier plan.
- **Usage** Torrent et talus.
- **Parent, composants ou comparateurs** GEO-077/GEO-078 ou fragments anguleux locaux, comparaison GEO-085.
- **Fiches liées** [GEO-077 Petit galet siliceux](../../06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [GEO-078 Galet moyen aplati](../../06-river-stones/GEO-078-medium-flattened-pebble/README.md) · [GEO-085 Gros caillou de torrent](../../06-river-stones/GEO-085-coarse-torrent-cobble/README.md)

## Diagnostic et échelle

Gros gravier avec silhouettes individuelles utiles. Classer via b, distinguer le seuil cobble de cette subdivision et conserver la variation des axes.

- **Échelle de production** b 32–<64 mm dans pebbles, patch 1,30 × 0,90 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photo de lit ou talus avec échelle et ombre rasante où quelques clastes dépassent. Identifier proportion de grosses tailles.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Fabriquer silhouettes de premiers plans et volume d’appui sur la matrice. Organiser groupes d’orientation et vides qui ne coupent pas la continuité du terrain.
- **PBR, UV et bake** Normals de peau et bake secondaire cohérents en atlas, conserver silhouette et zones d’appui au modèle simplifié.
- **Variantes** Variation oblongue, trapue et zone d’amas avec grains plus fins séparés selon profil.

## Implantation, états et rendu Unity

- **Placement** Réserver au torrent et à talus compatibles, utiliser masques de transit et de dépôt. Adapter à écoulement fourni.
- **Représentation et collisions** Groupe de meshes en cellules et proxy de terrain. Benchmark ombres et LOD sans saut de densité ni collision individuelle.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Conserver signature de silhouette au ras et mesurer b pour éviter confusion avec caillou de torrent.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-24](../../../validation/scenarios.md#rg-24), [RG-35](../../../validation/scenarios.md#rg-35), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-095](PROMPT.md).
