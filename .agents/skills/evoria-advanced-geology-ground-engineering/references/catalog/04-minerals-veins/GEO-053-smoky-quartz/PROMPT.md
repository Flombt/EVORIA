# GEO-053 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Quartz fumé** dans EVORIA. Ouvre le [README de GEO-053](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Fragment 0,08 × 0,055 × 0,045 m, limites de couleur à relever sur témoin. Quartz GEO-052, filon ou cavité granitique GEO-059. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un fragment cassé avec bord mince, bases incomplètes et une face prismatique seulement si le témoin la justifie.
2. **Prépare ses variantes et sa matière.** Brun léger et gris plus dense à partir de spécimens distincts. Assombrissement dépendant de l’épaisseur et petites zones internes. Gérer la roughness par type de surface. Aucun effet métallique.
3. **Si l’intégration Unity est demandée.** Mesh témoin avec repli opaque si transmission coûteuse. Collision d’un éventuel hôte uniquement. Occurence rare, scénario de filon compatible validé par le profil de site. Garder état sec de référence.
4. **Vérifie le résultat spécifique dans Blender.** Refuser noir opaque uniforme ou saturation ambre vive. Comparer épaisseurs et texture à GEO-052.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-08](../../../validation/scenarios.md#rg-08), [RG-33](../../../validation/scenarios.md#rg-33). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
