# GEO-074 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc sous racines** dans EVORIA. Ouvre le [README de GEO-074](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 0,82 × 0,60 × 0,47 m, attaches relevées en mètres. GEO-063 ou GEO-073 avec racines du système arbres. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter un appui contournable et une petite fente facultative. Publier surface, volumes d’exclusion et ancrages distincts de l’asset racinaire.
2. **Prépare ses variantes et sa matière.** Appui de côté, arête contournée et variante à fissure de taille adaptée. Roche parent et masque de contact réversible. Litière fine sous racine dans son propre patch. Aucun AO sombre fixe autour de la racine déplacée.
3. **Si l’intégration Unity est demandée.** Prefabs séparés. Collider de racine uniquement si le contrôleur l’exige, collider de bloc simplifié. LOD synchrone sur contact visible. Grand chêne ou autre arbre de station validée. Essayer racine latérale, portée au-dessus et poche en creux, sans traversée de volume plein.
4. **Vérifie le résultat spécifique dans Blender.** Tester retrait de la racine, puis croisement du trajet avec contact. Refuser croisement arbitraire et sol figé au rocher.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-16](../../../validation/scenarios.md#rg-16), [RG-19](../../../validation/scenarios.md#rg-19), [RG-36](../../../validation/scenarios.md#rg-36). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
