# GEO-128 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Raccourci roche-terre érodé** dans EVORIA. Ouvre le [README de GEO-128](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 3,4 × 1,6 m, sol aminci localement à 1–8 cm comme cible. GEO-140, GEO-139, fragments GEO-096 et matrice GEO-110, GEO-113. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire affleurement structurel, plaques de terre en contours d’évidement et fragments aux pieds. Garder opposition amont/aval dans la forme.
2. **Prépare ses variantes et sa matière.** Segment aminci et transition vers chemin normal, plus roc dénudé si mesure le met en évidence. Surface de roche de GEO-140, terre variée en hauteur et terreau fin. Masques jouables sur plateaux et couches proches, tester normales.
3. **Si l’intégration Unity est demandée.** Proxy de pente et mesh de raccord où relief réel, rapporter passage contrôleur. Bake petits fragments et LOD du socle. Usage ponctuel documenté dans la topographie de jeu. Limiter la diffusion des raccourcis et vérifier le raccord sur les autres zones.
4. **Vérifie le résultat spécifique dans Blender.** Valider profil de pente, contact que le joueur peut marcher, et absence de réseau rectiligne ou de couches flottantes.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-23](../../../validation/scenarios.md#rg-23), [RG-36](../../../validation/scenarios.md#rg-36). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
