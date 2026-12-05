# GEO-108 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sol à humus de type moder** dans EVORIA. Ouvre le [README de GEO-108](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe témoin 0,70 × 0,50 m, OL/OF/OH selon relevé. GEO-103/GEO-105/GEO-106 et horizon minéral attendu dans le profil documenté. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Façonner litière, couche de fragments et zone fine avec limites organiques irrégulières. Continuer les horizons transversalement avec variations locales.
2. **Prépare ses variantes et sa matière.** Profil standard choisi et variante de transition locale mesurée. Matières de fragment et matrice plus fine en maps séparées, roughness par couche. Bake détails organiques et volume des plus grands débris.
3. **Si l’intégration Unity est demandée.** Matériau de surface et coupe, collider sur emprise terrain. LOD conserve limites principales de couche au contexte. Station forestière compatible confirmée par coupe, maintien ou retrait de litière saisonnière sur données flore.
4. **Vérifie le résultat spécifique dans Blender.** Opposer l’organisation des horizons à mull et mor, éviter un simple dégradé brun/noir.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
