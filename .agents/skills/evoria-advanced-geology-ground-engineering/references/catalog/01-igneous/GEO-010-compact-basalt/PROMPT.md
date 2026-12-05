# GEO-010 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Basalte compact** dans EVORIA. Ouvre le [README de GEO-010](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,12 m, relief grain natif fin. Volcanite mafique, compagnon GEO-011 et contraste GEO-015. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Partir d’une masse avec rupture irrégulière mate et quelques éclats. Modéliser des joints seulement si visibles sur l’échantillon, avec terminaisons plausibles.
2. **Prépare ses variantes et sa matière.** Face fraîche, surface patinée et arête cassée au contact des deux. Normal fine et faible contraste d’albédo. Attacher petites zones de patine oxydée aux faces exposées et conserver le noir détaillé en diffuse.
3. **Si l’intégration Unity est demandée.** LOD1 garde la forme des joints principaux. Matériau diélectrique opaque et proxy de collision lié au bloc d’usage. Coulée ou fragments provenant d’un faciès compact identifié. En zone de rivière volcanique, GEO-084 conserve la texture sous abrasion.
4. **Vérifie le résultat spécifique dans Blender.** Rejeter grains grossiers de gabbro, trou répétitif et colonne hexagonale universelle. Comparer GEO-011 sous lumière rasante.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10), [RG-33](../../../validation/scenarios.md#rg-33). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
