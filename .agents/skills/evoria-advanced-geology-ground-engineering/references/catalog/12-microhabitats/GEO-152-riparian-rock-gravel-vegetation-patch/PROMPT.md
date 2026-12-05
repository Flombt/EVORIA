# GEO-152 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Patch de rive roche-gravier-végétation** dans EVORIA. Ouvre le [README de GEO-152](README.md), puis les méthodes nécessaires. [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Emprise cible 2,5 × 1,8 m, fraction b 4–45 mm et hauteur de rive à mesurer. GEO-086, GEO-090, GEO-094, GEO-134, terre GEO-110 et végétation de berge existante. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Ébaucher trois zones raccordées, abri en pied de blocs, support de galets et poches de substrat. Publier masques de plantation séparés et échelle des fractions.
2. **Prépare ses variantes et sa matière.** Bord en pente douce et variante à interruption par bloc, test avec eau et végétation désactivées indépendamment. Partager matière minérale et sol, mélanger reliefs et états sur un datum commun. Réutiliser plantes et leurs matériaux, eau en scène à part.
3. **Si l’intégration Unity est demandée.** Patch hybride, cellules culling, terrain collision et proxy de gros blocs. Benchmark mixte avec tous fournisseurs disponibles ou fixtures déclarées. Aligner niveau, courant, source de claste et choix d’espèces. Conserver une zone de variation de rive, état bas et haut testés.
4. **Vérifie le résultat spécifique dans Blender.** Contrôler stabilité des raccords et de l’écologie quand niveau change, rejeter eau ou plantes figées dans le mesh et densité uniforme.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-17](../../../validation/scenarios.md#rg-17), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-39](../../../validation/scenarios.md#rg-39), [RG-40](../../../validation/scenarios.md#rg-40). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
