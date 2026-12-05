# GEO-060 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Veine de calcite** dans EVORIA. Ouvre le [README de GEO-060](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Hôte 0,42 × 0,30 × 0,22 m, veine cible 4–25 mm. GEO-058, hôte carbonaté GEO-019 ou autre hôte documenté. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer un ruban à bords irréguliers et, si documenté, de petits ponts dans fissure partiellement remplie. Casser la forme hôte et filon ensemble.
2. **Prépare ses variantes et sa matière.** Filon fermé frais et variante à bord altéré ou fente résiduelle justifiée. Contraste de rugosité minéral/matrice, clivage au bake, hauteur uniquement si altération différentielle visible. Pas de trait purement peint.
3. **Si l’intégration Unity est demandée.** Matériau parent et masque de veine, collider du module hôte. LOD protège intersections majeures. Conditionner au site et à la minéralogie constatée. Ne pas déduire une veine de calcite d’une trace blanche ou d’eau.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier continuité et nature du matériau par la preuve. Comparer le quartz sans copier sa conque.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
