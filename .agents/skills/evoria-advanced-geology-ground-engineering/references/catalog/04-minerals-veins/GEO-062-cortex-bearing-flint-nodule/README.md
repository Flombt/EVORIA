---
id: GEO-062
category: 04-minerals-veins
priority: P2
---

# GEO-062 — Nodule de silex à cortex

**EN** Cortex-bearing flint nodule (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Cœur sombre et enveloppe altérée claire.
- **Usage** Banc crayeux ou calcaire compatible.
- **Parent, composants ou comparateurs** Cœur GEO-034, hôte crayeux ou calcaire GEO-024 GEO-019.
- **Fiches liées** [GEO-019 Calcaire compact](../../02-sedimentary/GEO-019-compact-limestone/README.md) · [GEO-024 Craie](../../02-sedimentary/GEO-024-chalk/README.md) · [GEO-034 Silex](../../02-sedimentary/GEO-034-flint/README.md)

## Diagnostic et échelle

Nodule siliceux à peau d’aspect différent du cœur. Le cortex montre la relation au milieu encaissant et/ou à l’altération selon spécimen. Une cassure expose les deux.

- **Échelle de production** Nodule cible 0,15 × 0,10 × 0,08 m, enveloppe 2–10 mm selon témoin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** GeoScenic pour silex en bande dans la craie et nodule cassé à échelle connue. Inspecter l’épaisseur et les contours réels.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Former un volume lobé, enceinte irrégulière et coupe conchoïdale qui interrompt le cortex en suivant la vraie épaisseur.
- **PBR, UV et bake** Masque d’enveloppe érosion, cœur plus lisse et cortex mat. UV cohérent avant et après bisection. Limiter le contraste au témoin.
- **Variantes** Entier en place, fragment parti et cassure fraîche bicolore.

## Implantation, états et rendu Unity

- **Placement** Enchâsser en contexte crayeux ou libérer des fragments seulement via provenance du banc adapté.
- **Représentation et collisions** Prefab du nodule si gros et isolé, sinon insert d’hôte ou patch. Conserver contour lobé et liserés principaux au LOD.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer cœur, cortex et hôte. Refuser un anneau blanc uniforme ou une ligne de matière qui flotte hors du volume.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-062](PROMPT.md).
