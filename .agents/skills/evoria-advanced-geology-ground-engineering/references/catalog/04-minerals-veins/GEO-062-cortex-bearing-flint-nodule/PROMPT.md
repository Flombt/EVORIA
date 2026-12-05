# GEO-062 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Nodule de silex à cortex** dans EVORIA. Ouvre le [README de GEO-062](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Nodule cible 0,15 × 0,10 × 0,08 m, enveloppe 2–10 mm selon témoin. Cœur GEO-034, hôte crayeux ou calcaire GEO-024 GEO-019. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Former un volume lobé, enceinte irrégulière et coupe conchoïdale qui interrompt le cortex en suivant la vraie épaisseur.
2. **Prépare ses variantes et sa matière.** Entier en place, fragment parti et cassure fraîche bicolore. Masque d’enveloppe érosion, cœur plus lisse et cortex mat. UV cohérent avant et après bisection. Limiter le contraste au témoin.
3. **Si l’intégration Unity est demandée.** Prefab du nodule si gros et isolé, sinon insert d’hôte ou patch. Conserver contour lobé et liserés principaux au LOD. Enchâsser en contexte crayeux ou libérer des fragments seulement via provenance du banc adapté.
4. **Vérifie le résultat spécifique dans Blender.** Comparer cœur, cortex et hôte. Refuser un anneau blanc uniforme ou une ligne de matière qui flotte hors du volume.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
