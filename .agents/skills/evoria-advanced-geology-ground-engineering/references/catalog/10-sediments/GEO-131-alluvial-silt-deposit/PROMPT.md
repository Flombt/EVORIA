# GEO-131 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Limon alluvial** dans EVORIA. Ouvre le [README de GEO-131](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Wentworth ~0,004–<0,0625 mm nominal, patch 1 × 1 m et couches cibles mm–cm. Dépôt fin, GEO-115 si pédogenèse ultérieure, association GEO-137. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer drapé fin sur relief et petites laminations de coupe, avec cassures et creux très discrets. Garder matrice continue.
2. **Prépare ses variantes et sa matière.** Drapé humide récent et couche sèche fragile avec même échelle. Normal basse amplitude, moduler luisance par état et pas de grain grossier. Bakes calibrés sous comparateur de sable fin.
3. **Si l’intégration Unity est demandée.** Terrain Layer avec patch laminaire de coupe. Collider de la berge global. Tag terre/boue selon état réellement branché. Berge calme et décrue. Laisser écoulement et dépôt transporté au fournisseur. état déposé statique.
4. **Vérifie le résultat spécifique dans Blender.** Écarter vase noire, sable grossier et couche horizontale uniforme tout le long de la berge.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-26](../../../validation/scenarios.md#rg-26). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
