# GEO-124 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier boueux** dans EVORIA. Ouvre le [README de GEO-124](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 2,6 × 1,6 m, creux cibles 1–6 cm et épaisseur d’état à confirmer. GEO-116 ou autre texture fine selon témoin, GEO-133. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Faire creux et bordures de tassement dans terrain. Deux couches contrôlables, matrice et film local. État de dessiccation séparé si observé.
2. **Prépare ses variantes et sa matière.** Humide discontinu, petites flaques si demande hydro et état sec du même tracé. Masque de roughness progressif à la matrice. Piscine/reflets appartiennent au rendu eau. Conserver normal et couleur sèche étalonnées.
3. **Si l’intégration Unity est demandée.** Collider de sol et tag boue paramétrés par contact. Le test du Player distingue coût des deux états. Après pluie dans zones de rétention, l’eau et le temps viennent du fournisseur choisi. Fallback scène sec ou état d’essai horodaté.
4. **Vérifie le résultat spécifique dans Blender.** Identifier où l’eau disparaît en séchant, éviter vernis uniforme et changement de collision avec la couleur seule.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-22](../../../validation/scenarios.md#rg-22), [RG-25](../../../validation/scenarios.md#rg-25), [RG-26](../../../validation/scenarios.md#rg-26), [RG-27](../../../validation/scenarios.md#rg-27), [RG-30](../../../validation/scenarios.md#rg-30), [RG-38](../../../validation/scenarios.md#rg-38). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
