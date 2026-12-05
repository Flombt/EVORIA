# GEO-142 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Corniche naturelle** dans EVORIA. Ouvre le [README de GEO-142](README.md), puis les méthodes nécessaires. [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Module 2,1 × 1,4 × 1,3 m, portée cible réglable après blockout. Parent GEO-141, jointement GEO-139 et retrait du pied GEO-136. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Prolonger le volume dans l’hôte et creuser une sous-face non uniforme. Fabriquer terminaison à recouvrement caché et respecter l’axe des joints.
2. **Prépare ses variantes et sa matière.** Large encoche et corniche plus courte à raccord propre au banc. UV de sous-face propres et optique d’abri sans noir peint. Normal d’altération différente au surplomb. Chute d’eau et ruissellement externes.
3. **Si l’intégration Unity est demandée.** Mesh pour surplomb non représentable par hauteur unique. Proxy de collision qui conserve vide libre ou exclusion de la zone. Vues du dessous en LOD. Ravin dans secteur compatible, hors trajet si géométrie ou collision du porte-à-faux ne le permet pas. Exclusion de neige sous-face selon donnée.
4. **Vérifie le résultat spécifique dans Blender.** Inspection dessous, collisions et continuité d’ombre en déplacement. Refuser plan flottant et faux plafond de collider.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-15](../../../validation/scenarios.md#rg-15), [RG-28](../../../validation/scenarios.md#rg-28), [RG-29](../../../validation/scenarios.md#rg-29), [RG-33](../../../validation/scenarios.md#rg-33), [RG-36](../../../validation/scenarios.md#rg-36). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
