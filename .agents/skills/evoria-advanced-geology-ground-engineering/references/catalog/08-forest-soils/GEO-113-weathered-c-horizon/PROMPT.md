# GEO-113 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Horizon C altéré** dans EVORIA. Ouvre le [README de GEO-113](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe 0,90 × 0,60 m avec fragments cibles 5–80 mm pour témoin granitique. Matériau parental altéré GEO-001 ou alternatif, transition GEO-102 et R. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire matrice avec fragments hérités et zones à structure du parent conservée quand attestées. Ouvrir la coupe à différents niveaux d’altération.
2. **Prépare ses variantes et sa matière.** Granite désagrégé et C à fragments d’un parent alternatif sourcé. Roche parent et fraction meuble à grain cohérent, transition de rugosité graduée. Bake matrice et réelles silhouettes de fragments.
3. **Si l’intégration Unity est demandée.** Patch de coupe, collider de terrain et limites conservées au LOD. Texture de fond à l’échelle de fragments. Au bas de coupe ou talus, lier à source de dépôts compatibles. Continuer vers roche intacte ou transition exposée documentée.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier passage matériau altéré–socle et absence de tracé universel de niveau. Comparer aux colluvions transportées.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
