# GEO-143 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Ledge de cascade (ressaut rocheux)** dans EVORIA. Ouvre le [README de GEO-143](README.md), puis les méthodes nécessaires. [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Module cible 3,8 × 2,7 × 1,9 m, lèvre et chenal aux cotes hydro du site. GEO-141, GEO-140, roche mère du secteur et fluides pour lame. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Façonner palier et chute avec deux bords irréguliers. Publier sections, courbe de lèvre et volumes d’obstacle, sans intégrer d’eau au mesh.
2. **Prépare ses variantes et sa matière.** Écoulement par lèvre principale et variante avec déviation latérale dans section documentée. PBR de roche avec limites mouillées dynamiques. Alterner roughness aux surfaces abritées et immergées, shader fluide garde ses réfractions/reflets.
3. **Si l’intégration Unity est demandée.** Mesh de roche modulaire et collider de surface simplifié, dissocié du fluide et mousse. LOD protège lèvre et saillies d’eau. Aligner débit, datum et jonction au ravin. Tester des chemins aval cohérents, valeurs de test identifiées si fournisseur absent.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier position de séparation, pas d’eau passant dans le solide ou montant, et raccord stable en variation du niveau.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-31](../../../validation/scenarios.md#rg-31), [RG-33](../../../validation/scenarios.md#rg-33), [RG-40](../../../validation/scenarios.md#rg-40). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
