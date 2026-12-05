# GEO-150 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sol mêlé de brindilles et fragments d'écorce** dans EVORIA. Ouvre le [README de GEO-150](README.md), puis les méthodes nécessaires. [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Patch 1,2 × 1 m, débris cibles 2–18 cm selon essence et observation. Matrice GEO-105/GEO-106 et matériaux de bois/écorce des arbres. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Composer modules de fragments avec tranches plausibles et petites courbures. Instancier de manière stable et enterrer partiellement au contact.
2. **Prépare ses variantes et sa matière.** Mélange de brindilles et poches d’écorce dominantes, version lisière à débris espacés. Réutiliser matériaux bois/écorce suivant lot, masque de dégradation et normal d’extrémité. Garder ombres réelles des plus gros fragments.
3. **Si l’intégration Unity est demandée.** Atlas/instancing par lot. Collider terrain sauf obstacle ligneux de taille effectivement nécessaire, mesurer bakes et alpha éventuel. Sous-bois et pied d’arbres, accumulations dans creux et abri. Traitement flore des feuilles et colonisations éventuelles.
4. **Vérifie le résultat spécifique dans Blender.** Comparer à GEO-105, vérifier contacts, échelle botanique et retirabilité des morceaux indépendants.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-16](../../../validation/scenarios.md#rg-16), [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
