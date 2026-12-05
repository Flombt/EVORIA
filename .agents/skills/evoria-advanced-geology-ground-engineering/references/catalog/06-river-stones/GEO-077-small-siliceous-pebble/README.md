---
id: GEO-077
category: 06-river-stones
priority: P1
---

# GEO-077 — Petit galet siliceux

**EN** Small siliceous pebble (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Arrondi irrégulier, grain et cassures résiduelles.
- **Usage** Lit et berge compatibles.
- **Parent, composants ou comparateurs** GEO-051 ou GEO-001 selon dépôt. Contraste GEO-083.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md) · [GEO-083 Galet calcaire clair](../../06-river-stones/GEO-083-pale-limestone-pebble/README.md)

## Diagnostic et échelle

Petit claste siliceux arrondi de façon inégale, avec reste de cassure possible. Siliceux décrit la matière. Rondeur et longueur de transport restent indépendantes.

- **Échelle de production** a,b,c cibles 38 × 25 × 17 mm, b mesuré. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre Carbis Bay Pebble comme exemple d’observation et choisir un galet local au réglet vu dessus et profil.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter bombement et pan d’appui plats mais irréguliers. Réserver une arête résiduelle courte et quelques creux d’usure.
- **PBR, UV et bake** Matière liée au parent, patine douce. Grain compressé au bake sans revêtement brillant. Garder deux projections pour le profil.
- **Variantes** Trapu usé, subarrondi avec pan et quartzifère choisi.

## Implantation, états et rendu Unity

- **Placement** Assortir à la provenance du bassin, interstices du banc et humidité du bord. Utiliser densité liée à la carte d’écoulement et dépôt.
- **Représentation et collisions** Petites instances ou patch. Pas de collider par galet. LOD passe au relief de surface selon pixels réels.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier l’axe intermédiaire, les contacts de groupe, lecture humide et sèche au même cadre.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-11](../../../validation/scenarios.md#rg-11), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Spécimen de plage pour la forme du claste et sa matière. Sélectionner des témoins fluviaux distincts pour le placement. Réemploi à vérifier. [Open University — Carbis Bay Pebble](../../../sources.md#ou-pebble)

Pour engager cette production, utiliser le [prompt de GEO-077](PROMPT.md).

## Livraison et contrôle

En revue visuelle au 1ᵉʳ décembre 2026. La référence mesure 38 × 25 × 17 mm après import. Le banc de laboratoire regroupe 144 galets de parent GEO-051. Le témoin fluvial et les champs du bassin restent à qualifier. [Rapport et preuves](../../../../../../../docs/art/geology/GEO-077/RAPPORT.md) · [Manifeste](../../../../../../../ArtSource/Geology/GEO-077/AssetManifest.json)
