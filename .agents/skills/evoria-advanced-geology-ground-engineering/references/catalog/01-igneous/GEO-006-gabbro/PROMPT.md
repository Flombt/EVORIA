# GEO-006 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gabbro** dans EVORIA. Ouvre le [README de GEO-006](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,23 × 0,17 × 0,13 m, grains 2–9 mm. Intrusion mafique, plagioclase et pyroxène selon témoin GEO-055. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Imbriquer domaines de plagioclase irrégulièrement orientés et pyroxène sombre. Garder une tranche partiellement recoupée par la fracture du bloc.
2. **Prépare ses variantes et sa matière.** Cassure sombre translucide localement sur certains grains si source, peau gris terre et lisière de fracture. Faire lire les reflets de clivage sur quelques grains seulement. Dégrader le brillant local vers la peau mate en gardant les couleurs profondes.
3. **Si l’intégration Unity est demandée.** Matériau parent pour bloc et coupe, résumer micro-pics au mip. Le gabbro reste reconnaissable par sa texture même au clay puis en PBR. Limiter aux intrusions mafiques choisies. Relier les fragments à une exposition parent et paramétrer la patine des faces anciennes.
4. **Vérifie le résultat spécifique dans Blender.** Refuser une matrice à texture basaltique uniforme ou une masse métallique. Opposer l’échelle de grains à GEO-010 et GEO-015.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
