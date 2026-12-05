---
id: GEO-023
category: 02-sedimentary
priority: P3
---

# GEO-023 — Dolomie

**EN** Dolostone / dolomite rock (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Texture cristalline variable, patine et fractures.
- **Usage** Massif dolomitique alternatif.
- **Parent, composants ou comparateurs** Roche à dolomite, comparer la roche GEO-022 et le minéral calcite GEO-058.
- **Fiches liées** [GEO-022 Calcaire dolomitique](../../02-sedimentary/GEO-022-dolomitic-limestone/README.md) · [GEO-058 Calcite](../../04-minerals-veins/GEO-058-calcite/README.md)

## Diagnostic et échelle

Dolomie désigne une roche dominée par le minéral dolomite selon la convention de classement. Texture finement ou plus grossièrement cristalline selon origine et évolution, aucune teinte universelle.

- **Échelle de production** Témoin 0,23 × 0,16 × 0,12 m, détail cristallin mesuré en macro. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Associer mesure et identification de dolomie BGS. Chercher frais et altéré, faces granuleuses ou vides de dissolution réellement présents.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Organiser une mosaïque microcristalline plus ou moins nette et découper des joints sans supposer de cristaux délimités à l’œil dans tous les cas.
- **PBR, UV et bake** Rugosité et teinte liées à la texture documentée. Éviter les map spéculaires issues de l’image non corrigée.
- **Variantes** Texture fine et faciès cristallin sous la même lumière, à partir de deux témoins.

## Implantation, états et rendu Unity

- **Placement** Massif dolomitique ou niveaux cartographiés. Qualifier fissures et écoulement séparément des propriétés visuelles.
- **Représentation et collisions** Matériau parent et bloc de référence, LOD conserve cassure porteuse. Comparer à l’échelle de texture du calcaire compact.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser calcaire teinté comme méthode d’identification et porosité uniforme ajoutée. Confirmer matière dominée par dolomite.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-023](PROMPT.md).
