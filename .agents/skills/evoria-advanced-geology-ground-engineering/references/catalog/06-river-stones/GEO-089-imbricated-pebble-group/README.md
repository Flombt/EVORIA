---
id: GEO-089
category: 06-river-stones
priority: P1
---

# GEO-089 — Groupe de galets imbriqués

**EN** Imbricated pebble group (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Orientation et contact cohérents avec dépôt.
- **Usage** Banc alluvial.
- **Parent, composants ou comparateurs** GEO-077 GEO-078 GEO-085, matrice liée au dépôt.
- **Fiches liées** [GEO-077 Petit galet siliceux](../../06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [GEO-078 Galet moyen aplati](../../06-river-stones/GEO-078-medium-flattened-pebble/README.md) · [GEO-085 Gros caillou de torrent](../../06-river-stones/GEO-085-coarse-torrent-cobble/README.md)

## Diagnostic et échelle

Des clastes se recouvrent et s’appuient, avec imbrication directionnelle seulement si observée. L’orientation de l’imbrication et le courant demandent documentation de terrain.

- **Échelle de production** Patch cible 1,0 × 0,7 m, clastes b 25–140 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Voir photos USGS de bar/riffle et chercher plan et coupe de groupe annotés. Relever tailles et axes des clastes.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Composer patch à clastes non uniformes, garder quelques vides et orientations liées aux appuis. Cas sans imbrication directionnelle si contexte variable.
- **PBR, UV et bake** Partage des parents, mélange de matières et fine matrice en atlas ou blend. Bake AO par patch de test uniquement en occlusion matérielle réutilisable.
- **Variantes** Assemblage ouvert, serré à imbrication et bord graduel vers sédiment fin.

## Implantation, états et rendu Unity

- **Placement** Banc alluvial avec champs de support et de courant si fournis. Finir bords irréguliers vers sable, terre ou liquide.
- **Représentation et collisions** Instances groupées près ou mesh de groupe. Proxy de surface si accessible. LOD conserve densité et silhouette, test culling de patch répété.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer hauteurs, vides et lecture du courant sans pavage. Détecter galets suspendus en clay.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Spécimen de plage pour la forme du claste et sa matière. Sélectionner des témoins fluviaux distincts pour le placement. Réemploi à vérifier. [Open University — Carbis Bay Pebble](../../../sources.md#ou-pebble)

Pour engager cette production, utiliser le [prompt de GEO-089](PROMPT.md).
