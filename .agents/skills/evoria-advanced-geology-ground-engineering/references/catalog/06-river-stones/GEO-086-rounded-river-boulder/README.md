---
id: GEO-086
category: 06-river-stones
priority: P1
---

# GEO-086 — Bloc de rivière émoussé

**EN** Rounded river boulder (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grand volume érodé, ligne d'immersion séparée.
- **Usage** Rapides et bassin.
- **Parent, composants ou comparateurs** Parent du bassin GEO-001 ou GEO-037. Surface et immersion relatives au fluide.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md)

## Diagnostic et échelle

Grand claste aux reliefs adoucis et faces partiellement usées suivant origine. Ne pas confondre usure fluviale et altération sphéroïdale sur une seule image.

- **Échelle de production** a,b,c cibles 0,92 × 0,67 × 0,51 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher un gros bloc en rive avec échelle repérable, dessous et ligne d’eau à des niveaux différents si observables.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Conserver zones de contact et bord en creux. Sculpter quelques pans émoussés et asymétrie, garder une section crédible immergée.
- **PBR, UV et bake** Matière sèche neutre, variation humide par hauteur locale de l’eau et produits météo, sans ligne d’eau en Base Color. LOD conserve dégradés.
- **Variantes** Volume majoritairement immergé et variante avec plus de surface exposée à même géométrie.

## Implantation, états et rendu Unity

- **Placement** Ancrer sur le lit avec amont/aval lisibles et vérifier niveau/ombres. L’eau reçoit la géométrie d’obstacle compatible.
- **Représentation et collisions** Proxy simplifié du bloc et collider d’obstacle. LOD garde volume émergé à plusieurs niveaux d’eau, benchmark proche.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Tester ligne d’immersion évolutive et contact au fond. Refuser reflet doublé et base plate visible au rasant.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)

Pour engager cette production, utiliser le [prompt de GEO-086](PROMPT.md).
