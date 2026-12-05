# GEO-023 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Dolomie** dans EVORIA. Ouvre le [README de GEO-023](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,23 × 0,16 × 0,12 m, détail cristallin mesuré en macro. Roche à dolomite, comparer la roche GEO-022 et le minéral calcite GEO-058. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Organiser une mosaïque microcristalline plus ou moins nette et découper des joints sans supposer de cristaux délimités à l’œil dans tous les cas.
2. **Prépare ses variantes et sa matière.** Texture fine et faciès cristallin sous la même lumière, à partir de deux témoins. Rugosité et teinte liées à la texture documentée. Éviter les map spéculaires issues de l’image non corrigée.
3. **Si l’intégration Unity est demandée.** Matériau parent et bloc de référence, LOD conserve cassure porteuse. Comparer à l’échelle de texture du calcaire compact. Massif dolomitique ou niveaux cartographiés. Qualifier fissures et écoulement séparément des propriétés visuelles.
4. **Vérifie le résultat spécifique dans Blender.** Refuser calcaire teinté comme méthode d’identification et porosité uniforme ajoutée. Confirmer matière dominée par dolomite.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
