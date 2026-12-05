# GEO-103 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Litière feuillue fraîche** dans EVORIA. Ouvre le [README de GEO-103](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Éprouvette 1 × 1 m, dimensions des feuilles héritées des taxons documentés. Appuis GEO-106/GEO-110 et feuilles du skill flore/arbres. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Réutiliser feuilles source et placer poses, courbures et contacts dans plusieurs niveaux. Créer couche basse matérielle continue et quelques feuilles géométriques près.
2. **Prépare ses variantes et sa matière.** Litière claire éparse et épaisse en poches, selon spécimen et saison. Feuille morte et matrice ont roughness distinctes. Masques par profondeur et état. Contrôler coût de découpe et bake multivue.
3. **Si l’intégration Unity est demandée.** Patch léger et Terrain Layer de fond. Pas de colliders pour feuilles. Éviter doubles surfaces alpha au bord. Peuplement feuillu, accumulations au pied de la pente et des racines. Déterminer saison et stade des feuilles par le système partenaire.
4. **Vérifie le résultat spécifique dans Blender.** Comparer à GEO-105 et vérifier tailles, points d’appui et transition avec sol nu sans bord de dalle.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
