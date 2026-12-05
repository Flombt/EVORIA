# GEO-100 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravier à fines argileuses** dans EVORIA. Ouvre le [README de GEO-100](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** Patch 0,90 × 0,70 m, b 5–30 mm cibles, texture de matrice à vérifier. GEO-116 et GEO-092/GEO-094, contraste GEO-099. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire base cohésive et grains qui la percent. Sculpter petites arêtes de matrice autour d’agrégats, éviter des sillons partout.
2. **Prépare ses variantes et sa matière.** Cohésif friable en sec, compact humide et quelques grains à surface libre. Masque de lissage humide de matrice seulement, contraste de stone parent. Profondeurs modérées comme cibles. Craquelures seulement au séchage attesté.
3. **Si l’intégration Unity est demandée.** Terrain collision, patch de détail, tag boue ou gravier selon contact. Test d’humidité et densité en Player futurs. Terrain compatible et bas-fonds limités. Eau en circulation séparée, gérer transition vers terre et gravier.
4. **Vérifie le résultat spécifique dans Blender.** Comparer GEO-099 et GEO-116. Refuser visibilité de boue spéculaire uniforme et clastes collés.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26), [RG-30](../../../validation/scenarios.md#rg-30), [RG-37](../../../validation/scenarios.md#rg-37). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
