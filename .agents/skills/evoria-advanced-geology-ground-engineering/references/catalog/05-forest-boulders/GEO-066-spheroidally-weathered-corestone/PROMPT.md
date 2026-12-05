# GEO-066 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc arrondi d'altération** dans EVORIA. Ouvre le [README de GEO-066](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 1,15 × 0,88 × 0,68 m, écorce cible localisée 2–7 cm selon analogue. Socle jointé GEO-001, résidu d’altération et arène GEO-102. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Éroder d’abord les coins d’un bloc jointé. Ajouter quelques feuillets partiellement connectés à la peau, pas de coquilles régulières imbriquées.
2. **Prépare ses variantes et sa matière.** Cœur à écaille résiduelle et version exposée après départ de l’arène. Peau rugueuse et mate contrastant avec le cœur frais lorsqu’il affleure. Bake fines fentes et garder une écaille qui découpe la silhouette.
3. **Si l’intégration Unity est demandée.** Collision continue de cœur, écailles décoratives. LOD préserve contour résultant des joints d’origine. Mettre en relation avec l’arène et le socle altéré local. Poser partiellement ancré, laisser l’altérite couvrir les zones exposées plausibles.
4. **Vérifie le résultat spécifique dans Blender.** Opposer au galet fluvial et rendre coupe patine/cœur. Refuser pelures concentriques parfaites.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
