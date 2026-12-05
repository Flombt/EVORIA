# GEO-102 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Arène granitique graveleuse** dans EVORIA. Ouvre le [README de GEO-102](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** Patch 1,00 × 0,80 m, grains cibles sable à b 12 mm selon coupe. Altération de GEO-001/GEO-002, lien GEO-113 et GEO-066. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer matrice sableuse et petits clastes désagrégés avec liens au grain de roche mère. Prévoir raccord de saprolite résiduelle en coupe.
2. **Prépare ses variantes et sa matière.** Fins quartzofeldspathiques et poche plus graveleuse autour du cœur de bloc altéré. Masques quartz/particules feldspathiques et fines. Moduler rugosité à échelle mesurée, cibles mm indépendantes de la texture du bloc.
3. **Si l’intégration Unity est demandée.** Terrain Layer réutilisable et patch de peau. Collider terrain, petits grains au bake. Mesurer mix avec dalle et sol à litière. Pente granitique, chemin haut et transition C/R. Réserver au profil correspondant ou unité source équivalente justifiée.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier continuité grain-grus-roche au zoom et distinguer le sable transporté de GEO-129.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-23](../../../validation/scenarios.md#rg-23). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
