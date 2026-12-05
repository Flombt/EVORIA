---
id: GEO-035
category: 02-sedimentary
priority: P3
---

# GEO-035 — Tuf calcaire

**EN** Calcareous tufa (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Dépôt carbonaté poreux, empreintes végétales possibles.
- **Usage** Source carbonatée seulement si hydrochimie compatible.
- **Parent, composants ou comparateurs** Précipité carbonaté conditionné par l’eau, contraste GEO-036.
- **Fiches liées** [GEO-036 Travertin](../../02-sedimentary/GEO-036-travertine/README.md)

## Diagnostic et échelle

Dépôt carbonaté d’eau douce à porosité souvent ouverte, selon la convention choisie. Des empreintes organiques peuvent subsister. La présence d’eau seule ne qualifie pas le dépôt.

- **Échelle de production** Patch témoin 0,45 × 0,30 × 0,16 m, pores cibles 2–25 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer guide des sources pétrifiantes NPWS et photo de coupe de tuf de site identifié avec macro et réglet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter des reliefs d’encroûtement et vides irréguliers connectés. Se limiter à quelques empreintes végétales en creux correspondant à un témoin.
- **PBR, UV et bake** Rugosité carbonatée hétérogène, occlusion gardée graduelle. Bake les pores fins et garder les cavités inspectables, masque d’eau externe.
- **Variantes** Patch spongieux, croûte plus fermée selon témoin et peau humide à paramètres distincts.

## Implantation, états et rendu Unity

- **Placement** Limiter aux points de précipitation documentés. Les sources granitiques sans chimie attestée restent exclues.
- **Représentation et collisions** Module fixe, collision enveloppe les cavités fines. La géométrie de l’eau et sa mousse restent sous le propriétaire fluides.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser mousse figée ou travertin en marches généralisé. Vérifier volume des pores et continuité du substrat.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10), [RG-25](../../../validation/scenarios.md#rg-25), [RG-31](../../../validation/scenarios.md#rg-31). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Sources pétrifiantes observées, définitions de tuf et travertin et photos contextuelles. Droits des figures à vérifier. [NPWS — Irish Wildlife Manual 94, Petrifying Springs](../../../sources.md#npws-tufa)
- Résurgences et circulation. Repères hydrologiques, droits des images à vérifier individuellement. [USGS Water Science School — Springs and the Water Cycle](../../../sources.md#usgs-springs)

Pour engager cette production, utiliser le [prompt de GEO-035](PROMPT.md).
