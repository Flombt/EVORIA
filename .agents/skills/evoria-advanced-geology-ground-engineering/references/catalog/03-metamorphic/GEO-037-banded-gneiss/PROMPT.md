# GEO-037 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gneiss rubané** dans EVORIA. Ouvre le [README de GEO-037](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,28 × 0,20 × 0,14 m, bandes mm–cm selon témoin. Socle gneissique, comparer GEO-038 et GEO-039. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Plier des domaines 3D d’épaisseur et de continuité variables. Casser le volume après leur construction, ajouter joints obliques et quelques plans d’arrachement liés à la foliation.
2. **Prépare ses variantes et sa matière.** Bandes faiblement courbées et domaine à boudinage attesté sur référence. Projections orientées selon le repère du massif. Petits micas masqués et filtrés et quartz-feldspath à variation de grain sans aplats.
3. **Si l’intégration Unity est demandée.** Matériau orienté et témoin, LOD préserve rubanement et grands décrochements. Proxy de massif sur module. Réutiliser le repère structural de la paroi. Géométrie de blocs isolés et galets GEO-082 dérivée sans tourner les lits du massif.
4. **Vérifie le résultat spécifique dans Blender.** Comparer granite et calcaire sous même lumière. Le test doit montrer la continuité d’au moins trois faces et du raccord choisi.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
