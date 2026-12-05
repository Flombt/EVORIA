# GEO-061 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Concrétion ferrugineuse** dans EVORIA. Ouvre le [README de GEO-061](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Nodule cible 0,065 × 0,045 × 0,038 m, cortex mm à relever. Sol, matrice ou dépôt ferrugineux documenté, à comparer GEO-027 GEO-112. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Générer nodule irrégulier avec cortex aux épaisseurs variables et dérivés fragmentés. Trancher pour lire le cœur et sa relation à la matrice.
2. **Prépare ses variantes et sa matière.** Nodule entier et coupe avec cortex discontinu, matrice environnante séparée. Opaque diélectrique pour oxydes choisis, zones ocres masquées, rugosité du cortex et du cœur séparées. Bake le relief faible.
3. **Si l’intégration Unity est demandée.** À petite échelle, nodule en patch ou matériau. Variante section à géométrie visible, collision du terrain. Conserver une occurrence localisée liée au profil ou dépôt riche en fer attesté, désaturer les teintes hors support documenté.
4. **Vérifie le résultat spécifique dans Blender.** Rejeter globule brillant, profondeur uniformément ocre et identification chimique par albédo.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10), [RG-20](../../../validation/scenarios.md#rg-20). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
