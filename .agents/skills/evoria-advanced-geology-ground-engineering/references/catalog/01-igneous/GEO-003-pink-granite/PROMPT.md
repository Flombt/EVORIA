# GEO-003 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Granite rose** dans EVORIA. Ouvre le [README de GEO-003](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,11 m avec domaines 3–10 mm. Granite à feldspath potassique, GEO-054 et GEO-001. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Définir des feldspaths potassiques en domaines tabulaires imbriqués, quartz interstitiel et ponctuation de biotite. Ouvrir un angle de cassure d’apparence claire.
2. **Prépare ses variantes et sa matière.** Domaine pâle à feldspaths espacés et domaine plus chaud à feldspaths groupés. Isoler le rose dans les phases qui le portent. Échantillonner une zone fraîche à lumière neutre. Diminuer le contraste des roses dans la patine si la photo le montre.
3. **Si l’intégration Unity est demandée.** Matériau partagé, repère RGB sous même exposition que GEO-001. Aucune collision dédiée au matériau. Employer uniquement dans une unité/faciès cartographié ou un échantillon de collection. La teinte locale se décline par phase, jamais par teinture d’instance uniforme.
4. **Vérifie le résultat spécifique dans Blender.** Refuser la dérive vers un grès rouge ou un rocher rose monochrome. Contrôler aussi les hautes lumières des grains clairs.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
