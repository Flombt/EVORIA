# GEO-073 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc semi-enterré** dans EVORIA. Ouvre le [README de GEO-073](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc complet 0,95 × 0,70 × 0,54 m, essais d’enfouissement 0,12–0,26 m. GEO-001 avec surface GEO-106/GEO-110 et forme GEO-063/GEO-066. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire le corps entier et un pivot à plan de pose documenté. Préparer un masque de contact basé sur la hauteur réelle et interfaces irrégulières, garder une surface enterrable.
2. **Prépare ses variantes et sa matière.** Témoin enterré bas, volume plus émergent en pente et bord à litière. Baker patine de roche, exporter masques de raccord hauteur, terre et ombre séparés. Vérifier échelle UV du sol dans un patch adjacent.
3. **Si l’intégration Unity est demandée.** Proxy d’appui simplifié sans marcher sur un bord caché. Les bounds incluent le volume d’ancrage, LOD conserve contour au collet. Tester deux pentes et une coupe. Ajuster appuis, écart toléré et zone d’exclusion racines selon terrain. Aucune couronne de terre régulière.
4. **Vérifie le résultat spécifique dans Blender.** Rechercher halo, lévitation et vraie intersection au rasant à 10–30 cm. Contrôle du contact avant/après LOD.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-21](../../../validation/scenarios.md#rg-21), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
