# GEO-151 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Roche à dépôts minéraux de ruissellement** dans EVORIA. Ouvre le [README de GEO-151](README.md), puis les méthodes nécessaires. [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Face 0,90 × 0,62 m, traces cibles de 2–12 cm de largeur selon observation. GEO-070/GEO-141 avec chimie du dépôt vérifiée, GEO-035, GEO-036 seulement si attestés. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Tracer réseau de lignes suivant géométrie et pente, l’interrompre aux surfaces qui divergent. Modéliser relief uniquement pour croûte visible.
2. **Prépare ses variantes et sa matière.** Trace effilée en surface et petit dépôt en relief si preuve source distincte. Overlay découplé avec masque de relief, porosité et teinte. Ne pas coder ligne d’immersion dans l’albédo. Reflet de l’eau externe.
3. **Si l’intégration Unity est demandée.** Matériau optionnel ou decal mesh adapté, comparer pass et culling. Collider de roche. LOD conserve une croûte saillante si significative. Source ou paroi si écoulement et dépôt attestés. Maintenir masque éditable et jumeau sans dépôt. L’état humide ne fixe pas une composition de précipité.
4. **Vérifie le résultat spécifique dans Blender.** Lire la continuité de chemin et le statut chimique. Vérifier absence de trace remontante et dépôt arbitraire sur granite.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-25](../../../validation/scenarios.md#rg-25), [RG-27](../../../validation/scenarios.md#rg-27), [RG-31](../../../validation/scenarios.md#rg-31), [RG-32](../../../validation/scenarios.md#rg-32). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
