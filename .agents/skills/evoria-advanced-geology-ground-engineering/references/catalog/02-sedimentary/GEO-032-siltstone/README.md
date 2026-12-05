---
id: GEO-032
category: 02-sedimentary
priority: P3
---

# GEO-032 — Siltite

**EN** Siltstone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains très fins, lits subtils ; surface mate.
- **Usage** Banc fin et talus compatible.
- **Parent, composants ou comparateurs** Roche à fraction limoneuse dominante selon référentiel, comparer GEO-033 GEO-131.
- **Fiches liées** [GEO-033 Argilite](../../02-sedimentary/GEO-033-argillite/README.md) · [GEO-131 Limon alluvial](../../10-sediments/GEO-131-alluvial-silt-deposit/README.md)

## Diagnostic et échelle

La fraction limon est fine. Des lits très fins et un toucher visuellement mat sont possibles. La siltite reste consolidée et se distingue du limon meuble.

- **Échelle de production** Témoin 0,19 × 0,14 × 0,09 m avec lamines cibles 1–6 mm si présentes. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher siltstone BGS identifié, surface fraîche et profil des rives altérées, cadrer à échelle le lit le plus lisible.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter peu de ressauts de lit dans un volume encore cohésif. Séparer fines différences d’érosion et plis éventuels de la structure interne.
- **PBR, UV et bake** Grain visuel très fin. Normal douce, masques de lit et de dépôt humide indépendants. Garder des UV orientées le long du lit dominant.
- **Variantes** Massive et finement laminée selon deux témoins retrouvés.

## Implantation, états et rendu Unity

- **Placement** Banc fin en alternance documentée. Décliner des fragments uniquement comme portion de talus, avec dépôt fin séparé.
- **Représentation et collisions** HDRP/Lit opaque et témoin. Sujet LOD1 garde lit dominant, collider global du module seulement.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `conditional` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier qu’il n’y a pas de gros grains de grès ni de plaques régulières d’ardoise. Comparer siltite et limon meuble.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)

Pour engager cette production, utiliser le [prompt de GEO-032](PROMPT.md).
