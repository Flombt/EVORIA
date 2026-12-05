---
id: GEO-084
category: 06-river-stones
priority: P2
---

# GEO-084 — Galet sombre compact

**EN** Compact dark pebble (alias de production). **Type** mesh/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Texture fine et patine ; lithologie à préciser.
- **Usage** Bassin compatible.
- **Parent, composants ou comparateurs** GEO-010 en bassin volcanique, GEO-032 dans profil sédimentaire qualifié ou autre parent distinct.
- **Fiches liées** [GEO-010 Basalte compact](../../01-igneous/GEO-010-compact-basalt/README.md) · [GEO-032 Siltite](../../02-sedimentary/GEO-032-siltstone/README.md)

## Diagnostic et échelle

Sombre est un choix de lecture, pas une lithologie. Chaque variante fixe un parent compact, une vraie fabrique à échelle et une patine correspondant à son dépôt.

- **Échelle de production** a,b,c cibles 80 × 55 × 36 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher lot de galets sombres dont identification du parent est indépendante. Photographier sec, mouillé et au rasant.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Fabriquer forme arrondie à pans bas, contraste de bords, petite zone fraîche où le grain dépend du parent.
- **PBR, UV et bake** Matière faible valeur mais lisible en diffuse. Caler rugosité sèche et humide, pas de matériau unique noir pour toutes les variantes.
- **Variantes** Basalte compact sombre et alternative fine sédimentaire seulement si chaque témoin est sourcé.

## Implantation, états et rendu Unity

- **Placement** Lier provenance avant de choisir la densité. Adapter la forme à la pente et au socle correspondant.
- **Représentation et collisions** Instance et matériau parent par lot, limiter shader si pas de contribution humide mesurée. Sans collider individuel.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer sombre sec/rasant sous réglages identiques et vérifier choix lithologique expliqué.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08), [RG-24](../../../validation/scenarios.md#rg-24), [RG-26](../../../validation/scenarios.md#rg-26). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collection de témoins basaltiques, dont S339 01. Lire la notice de l’échantillon choisi avant de transférer texture ou minéraux. Réemploi des médias à vérifier. [Open University — S339 01 Basalt et collection OU](../../../sources.md#ou-basalt)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)

Pour engager cette production, utiliser le [prompt de GEO-084](PROMPT.md).
