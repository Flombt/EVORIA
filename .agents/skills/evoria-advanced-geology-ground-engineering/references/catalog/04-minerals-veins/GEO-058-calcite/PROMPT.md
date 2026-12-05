# GEO-058 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Calcite** dans EVORIA. Ouvre le [README de GEO-058](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Fragment 0,075 × 0,05 × 0,045 m, plans centimétriques cibles. Carbonate de GEO-019/GEO-046 ou remplissage GEO-060. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer plans rhomboédriques irrégulièrement emboîtés, coupe fraîche et zone terreuse de dépôt séparée. Réserver cavité cristallisée au témoin qui l’atteste.
2. **Prépare ses variantes et sa matière.** Bloc clivé et petit agrégat cristallin de même source, l’un exigeant un milieu de croissance. Couleur claire, réflexion et transmission selon épaisseur. Normal de plans plutôt que de conques, aucun IOR deviné.
3. **Si l’intégration Unity est demandée.** Partage matériau avec GEO-060. Pas collider de phase. Repli opaque si transmission gratuite impossible à justifier par mesure. Dans unité carbonatée ou veine documentée même si hôte différent. Exiger source locale avant de placer comme dépôt d’eau.
4. **Vérifie le résultat spécifique dans Blender.** Comparer une coupe à GEO-051. Refuser cubique régulier ou veinule supposée équivalente à quartz.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-33](../../../validation/scenarios.md#rg-33). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
