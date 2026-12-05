# GEO-126 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bord de sentier herbe-terre** dans EVORIA. Ouvre le [README de GEO-126](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Bande irrégulière 2,6 × 0,9 m, zone de mélange cible 0,25–0,7 m. GEO-117/GEO-110 et patch d’herbes du skill flore. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Tracer deux champs de transition avec lobes croisés, petites poches et touffes dérivées du masque sol avec exclusions locales.
2. **Prépare ses variantes et sa matière.** Ouverture plus nette sous passage, bord diffus peu foulé et poche de terre nue dans l’herbe. Normal sol/herbe cohérente au passage de layer. Pas de ruban vert dans l’albédo. Texture organique et instances de flore séparées.
3. **Si l’intégration Unity est demandée.** Terrain Layers et scatter végétation existant, profiler sur le Player les bords comme la bande. Terrain collision continu. Diminuer densité vers passage selon fréquentation et lumière. Garder cohérence entre semis flore et valeur du sol à même point.
4. **Vérifie le résultat spécifique dans Blender.** Comparer centre et bord depuis la marche. Détecter lignes de peinture, clumps de grille et coutures de normales.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-39](../../../validation/scenarios.md#rg-39), [RG-40](../../../validation/scenarios.md#rg-40). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
