# GEO-146 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Talus rocheux de transition** dans EVORIA. Ouvre le [README de GEO-146](README.md), puis les méthodes nécessaires. [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Kit témoin 3,5 × 2,5 × 1,6 m, clastes selon pente parent et module. Socle GEO-139, dépôt GEO-135/GEO-136, sol GEO-113, GEO-110. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Employer deux à trois pièces complémentaires, avec socle continu, groupes de fragments et poches de sol à relief réel. Garder masques de reprise pour les bords.
2. **Prépare ses variantes et sa matière.** Transition abrupte près d’une rupture et variante diffuse à pied plus couvert. Matières homogènes avec les parents. Effacer coutures par hauteur et détail de sol plutôt que teinte de ruban. Normales cohérentes entre pièces.
3. **Si l’intégration Unity est demandée.** Culling par module, collider d’enveloppe compatible avec terrain et grosses pièces si réellement utiles. Contrôle LOD aux interfaces. Pied du sommet, chemin haut et transition vers matrice, partie hors trajet selon pentes. Profils futurs selon même logique de débit.
4. **Vérifie le résultat spécifique dans Blender.** Rejouer les contacts à plusieurs pentes, refuser talus uniforme et discontinuité de collisions au raccord.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-21](../../../validation/scenarios.md#rg-21), [RG-35](../../../validation/scenarios.md#rg-35), [RG-40](../../../validation/scenarios.md#rg-40). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
