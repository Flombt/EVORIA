# GEO-033 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Argilite** dans EVORIA. Ouvre le [README de GEO-033](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,20 × 0,14 × 0,09 m, lamines de l’ordre du mm à vérifier. Roche argileuse consolidée. Comparer GEO-032 et GEO-043. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Conserver une masse fine. Disposer fractures de tailles progressives et faiblesses locales au lit si observées. Bonne lisibilité de l’émoussé sec.
2. **Prépare ses variantes et sa matière.** Témoin massif et variant à débit attesté, sans imposer de fissilité générale. Matériau mat à grain peu résolu, masque humidité lié à l’exposition et à la matière. Bake empreintes seulement si leur origine est sourcée.
3. **Si l’intégration Unity est demandée.** Module continu ou témoin. Les fines du débit restent par patch, collider unique si accessible. Unité sédimentaire fine, cohésion de surface intégrée au relief. Accumulations d’argile meuble restent à part.
4. **Vérifie le résultat spécifique dans Blender.** Comparer au clivage traversant de GEO-043 et aux fissures de boue sèche GEO-133.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-30](../../../validation/scenarios.md#rg-30). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
