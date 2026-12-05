---
id: GEO-082
category: 06-river-stones
priority: P2
---

# GEO-082 — Galet gneissique rubané

**EN** Banded gneiss pebble (alias de production). **Type** mesh/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Foliation usée par abrasion.
- **Usage** Rivière à bassin métamorphique.
- **Parent, composants ou comparateurs** GEO-037 et potentiellement GEO-038 suivant provenance.
- **Fiches liées** [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-038 Orthogneiss](../../03-metamorphic/GEO-038-orthogneiss/README.md)

## Diagnostic et échelle

Rubanement traverse le claste usé, une plage de minéraux clairs et sombres se resserre selon la coupe. Bords arrondis gardent l’identité structurale.

- **Échelle de production** a,b,c cibles 87 × 58 × 35 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre galet gneissique identifié, photos des bandes dans deux coupes d’orientation et une vue mouillée distincte.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire un champ de foliation dans le galet avant troncature arrondie. Garder de légers reliefs différentiels là où présents.
- **PBR, UV et bake** Orienter normal et masques dans le repère du galet. Diminuer le contraste de peau si la perte est observée, sans teinte arbitraire.
- **Variantes** Bandes larges traversantes et bande fine localisée, même parent.

## Implantation, états et rendu Unity

- **Placement** Bassin métamorphique validé, ou provenance allogène documentée pour une autre vallée. Éviter un mélange gratuit avec des galets granitiques.
- **Représentation et collisions** Instance ou patch, filtrer fines bandes au mip sans effacer les principales. Aucune collision par galet.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Faire tourner le claste et comparer à GEO-037. Écarter rayures copiées dans l’espace monde des instances.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-24](../../../validation/scenarios.md#rg-24). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Spécimen de plage pour la forme du claste et sa matière. Sélectionner des témoins fluviaux distincts pour le placement. Réemploi à vérifier. [Open University — Carbis Bay Pebble](../../../sources.md#ou-pebble)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)

Pour engager cette production, utiliser le [prompt de GEO-082](PROMPT.md).
