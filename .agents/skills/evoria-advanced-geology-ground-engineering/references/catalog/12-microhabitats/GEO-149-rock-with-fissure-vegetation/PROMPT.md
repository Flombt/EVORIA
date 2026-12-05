# GEO-149 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Roche à végétation de fissure** dans EVORIA. Ouvre le [README de GEO-149](README.md), puis les méthodes nécessaires. [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Bloc ou module 0,85 × 0,62 × 0,48 m, ouverture cible 2–9 cm adaptée à l’attache. GEO-070/GEO-139, petite poche GEO-110 et végétal de fissure validé par flore. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Creuser une fente qui va au-delà du masque, modeler une poche de sédiment non suspendue et publier points d’ancrage et zones interdites.
2. **Prépare ses variantes et sa matière.** Fissure simple ombragée et sortie exposée avec organisme adapté, si prouvé. Roche et sol à échelle cohérente, joints avec vraie ombre. Végétal et réponse vent de flore, matériau minéral en fonction de l’eau partagée.
3. **Si l’intégration Unity est demandée.** Garder objets et LOD du végétal séparés. Collider de la masse seulement, contrôler poche et lisière au LOD de la roche. Sur sommet ou paroi compatible, contraintes d’orientation et profondeur saine. Contacter les racines sans traversée de plein au point d’ancrage.
4. **Vérifie le résultat spécifique dans Blender.** Désactiver plante pour regarder poche et ancre, tester vue de revers et pas de tiges en sortie d’un pan plein.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-16](../../../validation/scenarios.md#rg-16), [RG-18](../../../validation/scenarios.md#rg-18), [RG-27](../../../validation/scenarios.md#rg-27), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
