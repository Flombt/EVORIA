# GEO-090 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Lit de galets enchâssés** dans EVORIA. Ouvre le [README de GEO-090](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Patch 1,2 × 1,0 m, clastes b 30–130 mm, émergence cible 20–60 % du petit axe. GEO-077 et GEO-085, matrice GEO-099 ou GEO-134 suivant granulométrie. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Établir couche de matrice continue, insérer et occlure les clastes par support. Étudier bords de tuiles en traversant deux patches.
2. **Prépare ses variantes et sa matière.** Cœur grossier et bord à fines, lit partiellement exondé avec même géométrie. Matières de gravier et fines sur base commune. Blending de normales avec masques de hauteur. Optique de l’eau externe.
3. **Si l’intégration Unity est demandée.** Terrain Layer à distance, patch hybride au premier plan. Collider unifié de fond, aucun par claste. Positionner en fond visible, donner repère source, profondeur et sélection de tailles selon zones fournies.
4. **Vérifie le résultat spécifique dans Blender.** Test à ras de l’eau et à l’air sec. Contrôler coutures, immersion et absence d’effets de ciment ou de pavage.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
