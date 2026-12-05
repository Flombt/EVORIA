# GEO-014 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Rhyolite** dans EVORIA. Ouvre le [README de GEO-014](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,25 × 0,17 × 0,12 m, bandes submillimétriques à quelques mm pour la variante fluidale. Volcanite felsique. Comparer GEO-013 et verre GEO-016. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Courber des surfaces de flux dans le volume. Tronquer par la fracture et laisser des bandes disparaître vers les domaines non rubanés.
2. **Prépare ses variantes et sa matière.** Rhyolite massive, fluidale localisée et éclat montrant la continuité du motif. Calculer couleur et micro-normal des bandes par même espace 3D. Patch de texture orienté selon le flux, étalement contrôlé en bout de pli.
3. **Si l’intégration Unity est demandée.** Matériau orienté et témoin. LOD maintient les plis proches du contour, sans animer un matériau de roche solide. Employer dans contexte volcanique felsique. Les orientations sont choisies par faciès s’il est en place, et libérées si claste isolé.
4. **Vérifie le résultat spécifique dans Blender.** Refuser des lignes uniformes horizontales ou l’assimilation au rubanement du gneiss. Observer le nœud de flexion au profil.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-07](../../../validation/scenarios.md#rg-07). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
