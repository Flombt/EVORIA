# GEO-019 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Calcaire compact** dans EVORIA. Ouvre le [README de GEO-019](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,24 × 0,16 × 0,12 m, cavités cibles 1–8 mm seulement en peau. Socle à calcite dominante, comparer GEO-020 GEO-023 GEO-046. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un volume simple débité par joints irréguliers. Sculpter les rainures sur faces exposées avec interruptions au joint.
2. **Prépare ses variantes et sa matière.** Cassure compacte et surface anciennement exposée à microcuvettes non uniformes. Base gris crème diffuse, petite variation de porosité. Masquer dissolution séparément et conserver les normales entre épaulements.
3. **Si l’intégration Unity est demandée.** Matériau + témoin. Garder les rainures qui coupent le bord au LOD1, collider géré par le module hôte. Socle carbonaté continu, relief de dissolution local si attesté. Vérifier l’eau sans dépôt déduit de la seule couleur.
4. **Vérifie le résultat spécifique dans Blender.** Comparer craie et marbre à exposition égale, vérifier profils et aucune blancheur brûlée.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
