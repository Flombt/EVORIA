# GEO-070 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc à fissures profondes** dans EVORIA. Ouvre le [README de GEO-070](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 1,65 × 1,12 × 0,84 m, fissures cibles 1–9 cm de bouche. GEO-001 ou autre parent jointé, GEO-139 en place. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Soustraire nappes fléchies aux sections variables, avec terminaison réelle ou continuation vérifiée. Nettoyer fonds, nœuds et arêtes non manifold destinées à être fermées.
2. **Prépare ses variantes et sa matière.** Joint dominant avec branche basse et variante à bouche élargie par altération. Bake rayures et micro-pits, conserver ouverture volumique et parois vraiment éclairées. UV des parois contrôlées sans noir peint.
3. **Si l’intégration Unity est demandée.** LOD protège les deux fissures de silhouette principales. Collider garde obstacles franchissables, simplifie creux fins. Orienter structure dans groupe de même socle. Sédiment ou mousse peut occuper seulement une poche stable et accessible.
4. **Vérifie le résultat spécifique dans Blender.** Regarder par l’ouverture en mouvement. Refuser fissures noires plates et fond inaccessible invisible à tort.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-09](../../../validation/scenarios.md#rg-09), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
