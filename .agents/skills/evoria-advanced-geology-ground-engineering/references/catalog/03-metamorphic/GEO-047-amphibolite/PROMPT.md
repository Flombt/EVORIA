# GEO-047 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Amphibolite** dans EVORIA. Ouvre le [README de GEO-047](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,24 × 0,16 × 0,11 m, lattes cibles 2–8 mm si visibles. Assemblage amphiboles et plagioclases, GEO-055. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Concevoir les prismes foncés et grains clairs dans une trame commune, orientée uniquement si témoin folié. Arrêter leur relief sur joint.
2. **Prépare ses variantes et sa matière.** Massive et variante orientée si témoins disponibles. Variation de rugosité par phase et micro-normal des grains. Aucune métallisation des amphiboles.
3. **Si l’intégration Unity est demandée.** LOD garde dominante sombre texturée via mip et rupture majeure. Témoin sans collider de jeu. Réserver à lentille ou massif mafique métamorphisé. Relier texture à son contact si celui-ci est visible.
4. **Vérifie le résultat spécifique dans Blender.** Contraster avec gabbro et basalte. Refuser points blancs uniformes sans géométrie de fabrique.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
