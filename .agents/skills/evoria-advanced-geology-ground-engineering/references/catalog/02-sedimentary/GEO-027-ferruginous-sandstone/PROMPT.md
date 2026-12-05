# GEO-027 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Grès ferrugineux** dans EVORIA. Ouvre le [README de GEO-027](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,15 × 0,10 m, grain cible 0,2–0,8 mm selon témoin. Grès de la famille GEO-026, pigment ou ciment ferrugineux documenté. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer un volume de grains cimentés. Distribuer bandes de ciment ocre ou front d’altération depuis une fissure seulement selon la coupe.
2. **Prépare ses variantes et sa matière.** Peau colorée avec cœur plus clair, et ciment ocre en profondeur si l’observation autorise les deux. Séparer grain clair et masque ferro-local. Metallic reste diélectrique pour oxydes non métalliques choisis, normal suit la porosité du ciment.
3. **Si l’intégration Unity est demandée.** LOD via grain au bake, slot unique si masques suffisants. Contrôler dérive orange en plein jour et ombre. Banc documenté, ne pas peindre un chenal ocre automatique. Les taches de ruissellement sont un autre état GEO-151.
4. **Vérifie le résultat spécifique dans Blender.** Comparer matériau sec et mouillé à la même exposition et distinguer GEO-061, nodule, du ciment en volume.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10), [RG-26](../../../validation/scenarios.md#rg-26). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
