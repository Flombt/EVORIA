# GEO-147 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Pierre à mousse en plaques** dans EVORIA. Ouvre le [README de GEO-147](README.md), puis les méthodes nécessaires. [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Bloc 0,65 × 0,46 × 0,38 m, plaques d’emprise cible 5–22 cm selon taxon. GEO-063, GEO-073, mousse déterminée dans compétence flore. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Garder le rocher complet. Générer surfaces d’appui et masques irréguliers, avec épaisseur réelle des touffes près sans recalculer la botanique.
2. **Prépare ses variantes et sa matière.** Plaques épaisses et plages de bord fines conditionnées par le taxon retenu, vue avec et sans organisme. Roche PBR indépendante, masque de colonisation, Blender kit plaque/Instances du skill flore. Harmoniser lumière de contact, jamais albédo définitivement teinté de vert.
3. **Si l’intégration Unity est demandée.** Instances/mask de mousse avec changement de représentation suivant pixels, collision du bloc seulement. Mesurer les surcoûts alpha. Sous-bois humide par abri, disponibilité de station et support compatible. Pas de règle universelle d’orientation nord. Distinct de l’état humide de la roche.
4. **Vérifie le résultat spécifique dans Blender.** Désactiver mousse et vérifier la roche intacte, contrôle au ras de la marge et des appuis. Écarter couche verte uniforme.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-17](../../../validation/scenarios.md#rg-17), [RG-26](../../../validation/scenarios.md#rg-26), [RG-27](../../../validation/scenarios.md#rg-27), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
