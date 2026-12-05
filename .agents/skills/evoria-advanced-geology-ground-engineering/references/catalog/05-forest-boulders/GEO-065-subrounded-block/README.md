---
id: GEO-065
category: 05-forest-boulders
priority: P2
---

# GEO-065 — Bloc subarrondi

**EN** Subrounded block (alias de production). **Type** mesh. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Volume irrégulier aux arêtes usées.
- **Usage** Pente basse, dépôt ancien.
- **Parent, composants ou comparateurs** GEO-001 ou GEO-037, comparer GEO-064 GEO-066.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-064 Bloc subanguleux](../../05-forest-boulders/GEO-064-subangular-block/README.md) · [GEO-066 Bloc arrondi d'altération](../../05-forest-boulders/GEO-066-spheroidally-weathered-corestone/README.md)

## Diagnostic et échelle

Usure étendue mais inégale, relief résiduel des axes et rares zones à fracture récente. Le pronostic de transport exige le contexte.

- **Échelle de production** Bloc 0,72 × 0,57 × 0,43 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher un bloc subarrondi dans dépôt ancien et un profil latéral avec repère, pas uniquement un dessus.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter l’enveloppe autour de trois axes inégaux et combiner lobes et aplats résiduels. Ajouter un éclat vieux/frais dissymétrique.
- **PBR, UV et bake** Microrelief et patine anisotropes par exposition. Éliminer le changement de densité UV sur les pans adoucis.
- **Variantes** Profil trapu et asymétrique plus allongé avec pan restant.

## Implantation, états et rendu Unity

- **Placement** Pente basse ou dépôt ancien. Légers basculements selon le pan le plus porteur, garder fondation enterrée hors visibilité.
- **Représentation et collisions** Proxy convexe simplifié qui couvre la base et LOD réduit les lobes faibles sans arrondir toute la silhouette.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser ellipsoïde lissé au bruit. Vérifier silhouette lisible et effet de lumière en profil à ras de terre.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)

Pour engager cette production, utiliser le [prompt de GEO-065](PROMPT.md).
