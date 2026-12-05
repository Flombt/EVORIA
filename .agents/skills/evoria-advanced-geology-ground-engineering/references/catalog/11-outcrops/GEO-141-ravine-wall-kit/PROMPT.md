# GEO-141 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Paroi de ravin** dans EVORIA. Ouvre le [README de GEO-141](README.md), puis les méthodes nécessaires. [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Jeu de pièces, section témoin 6 × 3 × 2 m comme répétition locale. GEO-139 avec joints parent GEO-001/GEO-037/GEO-026, matériaux de pied GEO-136. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Modéliser parois principale et tournante, pied et terminaison. Réutiliser le repère des plans et prévoir raccord à roche et terrain. Déformer compatiblement au montage.
2. **Prépare ses variantes et sa matière.** Paroi droite, angle rentrant, sortie et pièce terminale vers éboulis. Blending physiquement raccordé de normales et d’échelle. Bake cavités fines, servir vrai volume aux fractures vues de côté. Masques de ruissellement séparés.
3. **Si l’intégration Unity est demandée.** Segmentation de culling par secteur, colliders accessibles uniquement. LOD conserve joints et contour, vérifier ombres dans profils. Dans le ravin planifié, choix de linéaire et dénivelé du terrain. Tester eau et brume via systèmes propriétaires.
4. **Vérifie le résultat spécifique dans Blender.** Tester trois modules, continuité de la foliation ou des joints et raccord au pied. Mesurer silhouette du ravin au panorama.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-31](../../../validation/scenarios.md#rg-31), [RG-35](../../../validation/scenarios.md#rg-35), [RG-40](../../../validation/scenarios.md#rg-40). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
