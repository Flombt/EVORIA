# GEO-115 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sol limoneux forestier** dans EVORIA. Ouvre le [README de GEO-115](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Patch 1 × 1 m, classe limoneuse de terre fine issue d’une mesure. Matériau fin, liens GEO-110 et GEO-131 selon environnement. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Façonner matrice fine, petites mottes et plages encroûtées uniquement si observées. Garder fentes et ondulations de faible ampleur.
2. **Prépare ses variantes et sa matière.** A régulier agrégé et surface encroûtée locale après séchage, si deux contextes étayés. Relief plus fin que GEO-114, mips et variation de texture liée au tassement. Ajuster mat sec et état humide via provider.
3. **Si l’intégration Unity est demandée.** Layer de sol, patch si croûte particulière, collider du terrain. Mesurer normal et variation en rase lumière. Bas de pente ou profil à apport fin avéré. Tester la transition du dépôt récent au sol développé avec organique.
4. **Vérifie le résultat spécifique dans Blender.** Comparer matrice à GEO-114 et GEO-131. Refuser grains grossiers peints ou craquelures argileuses partout.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
