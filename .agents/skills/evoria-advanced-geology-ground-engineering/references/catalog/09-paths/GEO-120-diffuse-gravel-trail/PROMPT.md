# GEO-120 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier de gravier diffus** dans EVORIA. Ouvre le [README de GEO-120](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 3,2 × 1,8 m, b 4–25 mm selon fraction retenue. GEO-092/GEO-093/GEO-098, côté GEO-127. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer un champ de densité longitudinal lié aux cupules et drainage. Composer taches non symétriques et quelques zones terre nue.
2. **Prépare ses variantes et sa matière.** Gauche chargée et zone ponctuellement dispersée à variantes de bord. Height blend des gravillons émergeant et terre, UV à échelle du b. Paramètres mouillage et rugosité par composante.
3. **Si l’intégration Unity est demandée.** Terrain Layer et rares patches singuliers. Collider terrain, tag dominant par surface, benchmark densité. Sur chemin à gravier local, faire décroître densité au voisinage de l’habitat feuillu. Réserver eau stagnante aux creux réels testés.
4. **Vérifie le résultat spécifique dans Blender.** Comparer à GEO-117, détecter répétition des taches, risque de bande unie et collage abrupt dans litière.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
