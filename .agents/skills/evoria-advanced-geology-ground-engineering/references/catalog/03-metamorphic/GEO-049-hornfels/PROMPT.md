# GEO-049 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Cornéenne** dans EVORIA. Ouvre le [README de GEO-049](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,21 × 0,15 × 0,10 m avec transition de grain selon auréole. Métamorphisme de contact, protolithe documenté éventuellement GEO-033. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Bloquer une masse résistante peu fissile dans le témoin choisi, quelques cassures vives et un gradient textural seulement pour contact attesté.
2. **Prépare ses variantes et sa matière.** Massive fine, variante tachetée et test d’encaissant si documenté. Normal fine et masque tache local si présent. Conserver réponse distincte de l’encaissant et vérifier le bake du gradient à plusieurs échelles.
3. **Si l’intégration Unity est demandée.** Matériau témoin et éventuellement coupe de contact. LOD simplifie microtexture, collider du module global. Réserver à l’auréole cartographiée, à l’échantillon laboratoire ou fragment local lié. Pas de volume autour d’un granite choisi sans preuve.
4. **Vérifie le résultat spécifique dans Blender.** Comparer argilite et cornéenne sans inventer des minéraux. L’origine de contact doit figurer dans le profil.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-03](../../../validation/scenarios.md#rg-03), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
