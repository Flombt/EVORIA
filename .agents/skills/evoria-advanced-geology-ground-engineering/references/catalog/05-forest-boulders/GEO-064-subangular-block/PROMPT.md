# GEO-064 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc subanguleux** dans EVORIA. Ouvre le [README de GEO-064](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 0,64 × 0,47 × 0,39 m. Même unité que GEO-063, comparer GEO-065. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Partir d’une forme à pans séparés. Ajuster rayon d’adoucissement par orientation et exposition, garder au moins un éclat franc.
2. **Prépare ses variantes et sa matière.** Émoussé sur un sommet, coin encore franc et variante à demi enfouie. Mettre en contraste masque de peau et surface cassée. Retopo avec densité vers ruptures de courbure, bake aspérités.
3. **Si l’intégration Unity est demandée.** LOD1 garde les ruptures entre pans, collision enveloppe partielle raccordée au sol. Appui sur pan secondaire le long d’un talus. Répartir variantes par zones de chute et de dépôt, pas à l’espacement uniforme.
4. **Vérifie le résultat spécifique dans Blender.** Comparer par silhouettes au GEO-063 et GEO-065, sans attribuer une durée d’usure. Contrôler appui en pente.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
