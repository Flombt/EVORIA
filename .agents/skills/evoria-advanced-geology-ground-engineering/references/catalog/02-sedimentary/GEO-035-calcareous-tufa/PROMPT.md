# GEO-035 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Tuf calcaire** dans EVORIA. Ouvre le [README de GEO-035](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Patch témoin 0,45 × 0,30 × 0,16 m, pores cibles 2–25 mm. Précipité carbonaté conditionné par l’eau, contraste GEO-036. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter des reliefs d’encroûtement et vides irréguliers connectés. Se limiter à quelques empreintes végétales en creux correspondant à un témoin.
2. **Prépare ses variantes et sa matière.** Patch spongieux, croûte plus fermée selon témoin et peau humide à paramètres distincts. Rugosité carbonatée hétérogène, occlusion gardée graduelle. Bake les pores fins et garder les cavités inspectables, masque d’eau externe.
3. **Si l’intégration Unity est demandée.** Module fixe, collision enveloppe les cavités fines. La géométrie de l’eau et sa mousse restent sous le propriétaire fluides. Limiter aux points de précipitation documentés. Les sources granitiques sans chimie attestée restent exclues.
4. **Vérifie le résultat spécifique dans Blender.** Refuser mousse figée ou travertin en marches généralisé. Vérifier volume des pores et continuité du substrat.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10), [RG-25](../../../validation/scenarios.md#rg-25), [RG-31](../../../validation/scenarios.md#rg-31). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
