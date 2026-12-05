# GEO-134 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Dépôt mixte sable-gravier** dans EVORIA. Ouvre le [README de GEO-134](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Patch 1,8 × 1,2 m, sable 0,0625–<2 mm et gravier b cibles 4–45 mm. GEO-099, GEO-129, GEO-130 et GEO-092–095, dépôt à l’échelle du banc. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Tracer lobes du banc, alternance de matrice sableuse et taches de clastes, sections de bord raccordables. Conserver de vrais contacts.
2. **Prépare ses variantes et sa matière.** Lobe sableux, tache grossière et transition modulaire en rive. Matières sable/gravier raccordées à la même densité. Bake matrice et ombres locales en AO matérielle seulement. UV suivent l’emprise du banc.
3. **Si l’intégration Unity est demandée.** Rendu hybride via layer, petites instances en cellules, collider de fond unifié. Benchmark du tri et densité centre/bord. Banc alluvial du même profil, position lié au champ de dépôt et non au bruit de la rivière entière. Variante exondée testée.
4. **Vérifie le résultat spécifique dans Blender.** Valider carte tri en plan, continuité au lit et absence de motifs périodiques ou grains flottants.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-13](../../../validation/scenarios.md#rg-13), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
