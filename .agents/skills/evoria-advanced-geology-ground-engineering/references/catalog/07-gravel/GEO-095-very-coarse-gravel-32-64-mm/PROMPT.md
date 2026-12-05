# GEO-095 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravier très grossier 32–64 mm** dans EVORIA. Ouvre le [README de GEO-095](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** b 32–<64 mm dans pebbles, patch 1,30 × 0,90 m. GEO-077/GEO-078 ou fragments anguleux locaux, comparaison GEO-085. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Fabriquer silhouettes de premiers plans et volume d’appui sur la matrice. Organiser groupes d’orientation et vides qui ne coupent pas la continuité du terrain.
2. **Prépare ses variantes et sa matière.** Variation oblongue, trapue et zone d’amas avec grains plus fins séparés selon profil. Normals de peau et bake secondaire cohérents en atlas, conserver silhouette et zones d’appui au modèle simplifié.
3. **Si l’intégration Unity est demandée.** Groupe de meshes en cellules et proxy de terrain. Benchmark ombres et LOD sans saut de densité ni collision individuelle. Réserver au torrent et à talus compatibles, utiliser masques de transit et de dépôt. Adapter à écoulement fourni.
4. **Vérifie le résultat spécifique dans Blender.** Conserver signature de silhouette au ras et mesurer b pour éviter confusion avec caillou de torrent.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-24](../../../validation/scenarios.md#rg-24), [RG-35](../../../validation/scenarios.md#rg-35), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
