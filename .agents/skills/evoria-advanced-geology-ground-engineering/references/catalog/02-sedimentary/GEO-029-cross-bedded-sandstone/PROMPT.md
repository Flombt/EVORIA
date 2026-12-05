# GEO-029 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Grès à stratification oblique** dans EVORIA. Ouvre le [README de GEO-029](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Module témoin 0,80 × 0,45 × 0,35 m, lamines visibles à l’échelle mm–cm selon témoin. Grès cimenté GEO-026 ou GEO-028, organisé en faisceaux de lamines. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire surfaces de dépôt inclinées courbes, troncatures et reprise par un second faisceau dans un champ 3D. Fracturer ensuite et garder les bouts.
2. **Prépare ses variantes et sa matière.** Faisceau simple, troncature composée et angle de bloc montrant deux coupes différentes. Projeter UV et masques dans l’espace stratigraphique. Garder certains ressauts différenciés, bake les lamines fines et fusion par continuité spatiale.
3. **Si l’intégration Unity est demandée.** Mesh roche et matière. LOD1 garde troncature principale, collider simplifié pour la paroi. Tester raccord entre deux pièces. Modules raccordés dans le même repère. Rotation interdite pour découpler les lits d’un même banc sauf reblocage structurel.
4. **Vérifie le résultat spécifique dans Blender.** Rejeter rayures identiques sur chaque face. Valider angle apparent et continuité entre modules.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-33](../../../validation/scenarios.md#rg-33). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
