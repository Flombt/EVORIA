# GEO-112 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Horizon B d'accumulation ou transformation** dans EVORIA. Ouvre le [README de GEO-112](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe 0,80 × 0,55 m, épaisseur, limites et agrégats mesurés. GEO-110, GEO-111 en dessus si présents et matériau C GEO-113. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire structure du pédon choisi, blocs anguleux ou autre morphologie conforme. Rendre gradients et poches à vraie profondeur de coupe.
2. **Prépare ses variantes et sa matière.** Deux sections éclairées du même profil, variant rédox si autre profil identifié. Masques distincts des revêtements et de la matrice. Bake pores fins et joints de peds, relief réel pour les volumes visibles.
3. **Si l’intégration Unity est demandée.** Coupe modulaire à collider continu où accessible, material layer seulement si exposition probable. Pas de collision par agrégat. Placer dans coupe artificielle légitime du laboratoire ou berge érodée cohérente. Garder profondeur et continuité adjacentes.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier caractère diagnostique et éviter B orange uniforme assigné à tout sol. Les contacts et racines restent cohérents.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-33](../../../validation/scenarios.md#rg-33). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
