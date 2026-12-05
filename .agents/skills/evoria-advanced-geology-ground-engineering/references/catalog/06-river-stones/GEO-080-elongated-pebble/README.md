---
id: GEO-080
category: 06-river-stones
priority: P2
---

# GEO-080 — Galet allongé

**EN** Elongated pebble (alias de production). **Type** mesh/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Axe long et extrémités usées.
- **Usage** Banc alluvial.
- **Parent, composants ou comparateurs** Parent local cohérent, selon profil GEO-037/GEO-026/GEO-001.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md)

## Diagnostic et échelle

Le grand axe est marqué, extrémités émoussées suivant la fabrique et l’usure. Les roches foliées peuvent conserver des différences sur leurs deux bouts.

- **Échelle de production** a,b,c cibles 110 × 41 × 26 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Mesurer longs et petits axes sur galets allongés d’un banc. Photographier bouts, chant et matrice au réglet.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter axe dévié et section différente à chaque extrémité. Ajouter de rares pans hérités de la rupture si l’usure le permet.
- **PBR, UV et bake** Texture à continuité longitudinale sans étirement du grain. Masque abrasion des extrémités séparé de profondeur humide.
- **Variantes** Variante arquée, terminal émoussé et section mince plus aplatie.

## Implantation, états et rendu Unity

- **Placement** Banc alluvial local, orientations relatives modélisées à partir d’un témoin. Éviter tous parallèles au courant par simple heuristique.
- **Représentation et collisions** Instances du même matériau par lot, collider collectif, LOD conserve asymétrie longueur/bout.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser capsule cylindrique et repère a,b,c incohérent entre export et fiche. Vérifier test de groupe.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Spécimen de plage pour la forme du claste et sa matière. Sélectionner des témoins fluviaux distincts pour le placement. Réemploi à vérifier. [Open University — Carbis Bay Pebble](../../../sources.md#ou-pebble)

Pour engager cette production, utiliser le [prompt de GEO-080](PROMPT.md).
