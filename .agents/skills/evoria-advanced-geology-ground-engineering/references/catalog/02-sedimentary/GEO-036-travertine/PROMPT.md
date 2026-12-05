# GEO-036 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Travertin** dans EVORIA. Ouvre le [README de GEO-036](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,36 × 0,25 × 0,18 m, lamines et pores cibles de l’ordre mm–cm. Précipité carbonaté laminé ou poreux, comparer GEO-035. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire couches d’accrétion qui épousent un relief et s’épaississent localement. Garder quelques cavités et terminaison interne dans un décrochement.
2. **Prépare ses variantes et sa matière.** Coupe laminée compacte et variante à pores attestés en bord de dépôts. Aligner les UV au relief d’accrétion. Faire varier porosité et brillance par domaine, sans reflet d’eau peint. Masques secs/humides déclenchés par fournisseur.
3. **Si l’intégration Unity est demandée.** Module de substrat et matériau, LOD garde paliers, collider séparé du volume d’eau. Profil de source carbonatée avec chimie appropriée. Les terrasses thermales restent propres à un site compatible.
4. **Vérifie le résultat spécifique dans Blender.** Comparer à GEO-035 dans le même studio. Écarter le modèle de terrasse si la résurgence sélectionnée n’en fournit aucune preuve.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-25](../../../validation/scenarios.md#rg-25), [RG-31](../../../validation/scenarios.md#rg-31). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
