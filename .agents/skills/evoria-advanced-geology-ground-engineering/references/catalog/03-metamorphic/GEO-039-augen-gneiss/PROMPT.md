# GEO-039 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gneiss œillé** dans EVORIA. Ouvre le [README de GEO-039](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,28 × 0,20 × 0,13 m, yeux cibles 1–4 cm. Gneiss à porphyroclastes, souvent feldspath GEO-054, relié à GEO-037. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Déformer le champ de foliation autour de lentilles ellipsoïdales et créer leurs queues si attestées. Couper ensuite les volumes sur plusieurs faces.
2. **Prépare ses variantes et sa matière.** Coupe longitudinale à yeux ouverts, coupe transverse plus compacte et patine partielle. Masque feldspath dans le volume, contraste grain-matrice et éclats mesurés. Densifier UV au voisinage des lentilles exposées.
3. **Si l’intégration Unity est demandée.** LOD garde taille et position des grands yeux et simplifie leurs queues de grain. Collider global du volume hôte. Employer dans unité gneissique portant ce faciès. Garder orientation cohérente au raccord et distinguer un galet abrasé.
4. **Vérifie le résultat spécifique dans Blender.** Refuser les yeux décoratifs dessinés sur une seule face. Comparer les coupes d’un même bloc.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
