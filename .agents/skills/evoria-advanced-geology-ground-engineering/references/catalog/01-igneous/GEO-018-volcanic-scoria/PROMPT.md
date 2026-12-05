# GEO-018 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Scorie volcanique** dans EVORIA. Ouvre le [README de GEO-018](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,20 × 0,14 × 0,10 m, poches cibles 3–25 mm. Fragment pyroclastique vacuolaire. Comparer GEO-017 et GEO-011. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer un claste cassé à arêtes inégales puis joindre des cavités asymétriques qui se recoupent. Garder du réseau porteur entre vides.
2. **Prépare ses variantes et sa matière.** Claste dense à cavités groupées, claste plus ouvert, état oxydé si le témoin le permet. Matrice sombre ou teinte oxydée hétérogène suivant référence. Bake l’intérieur peu profond, garder ouvertures en volume. Limiter les scintillements dans les pores.
3. **Si l’intégration Unity est demandée.** Proxy de groupe si patch grossier, petite instance si lisible à l’écran. Transition LOD testée en lumière rasante. Placer seulement dans une retombée ou dépôt volcanique autorisé. L’état humide remodèle le contraste sans produire un revêtement brillant général.
4. **Vérifie le résultat spécifique dans Blender.** Refuser de remplir un sentier granitique avec cette scorie. Comparer épaisseur des parois et contours à GEO-017.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10), [RG-35](../../../validation/scenarios.md#rg-35), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
