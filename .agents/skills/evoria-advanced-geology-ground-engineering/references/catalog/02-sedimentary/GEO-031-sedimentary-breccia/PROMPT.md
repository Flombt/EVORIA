# GEO-031 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Brèche sédimentaire** dans EVORIA. Ouvre le [README de GEO-031](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,35 × 0,25 × 0,20 m avec fragments 10–70 mm comme cibles. Clastes anguleux cimentés. Différencier GEO-030 et GEO-136. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire éclats aux cassures préexistantes, varier face et taille, les sceller dans la matrice et recouper par une fracture plus récente.
2. **Prépare ses variantes et sa matière.** Clastes presque jointifs ou fragments séparés par des poches de matrice selon référence. Matière hôte et matériaux clastiques par masques distincts. Limiter contraste entre ciment et clastes aux données, bake coutures localisées.
3. **Si l’intégration Unity est demandée.** Collider de volume consolidé. Retopo avec densité sur saillies et pointes entaillées, petits joints au bake. Produire banc analogue ou témoin, pas du talus meuble. Imposer continuité de la matrice aux coutures du banc.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier angles cassés non ronds et absence de rochers collés par-dessus la surface.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10), [RG-13](../../../validation/scenarios.md#rg-13). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
