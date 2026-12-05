---
name: evoria-advanced-visual-performance-engineering
description: Diagnostiquer et optimiser les sources 3D EVORIA en conservant leur apparence et leur comportement. Utiliser pour les coûts de Blender, les budgets des assemblages, l’aperçu et les variantes de jeu explicitement demandées.
---

# Quality First, Performance by Design

Appliquer le [standard commun de performance](../../../docs/art/PERFORMANCE_STANDARD.md) avec le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). Ouvrir le skill métier et la fiche de la référence. Chercher les sources et variantes approuvées dans le [registre](../../../docs/ASSET_REGISTER.md#bibliothèque-blender-prête) et dans `ASSETS_3D_READY/`. Pour l’exécution Blender, utiliser les méthodes ciblées du [coordinateur](../evoria-blender-professional-toolkit/SKILL.md).

## `NON_DESTRUCTIVE_OPTIMIZATION`

Appliquer ce mode par défaut. Verrouiller silhouettes, courbures, densité, couleurs, matériaux, normales, microreliefs, contacts et animation de la source approuvée. Ouvrir la livraison avec sa géométrie détaillée et ses matériaux d’origine. Un mode technique facultatif garde les ressources d’origine et reste désactivé au démarrage.

- **Avant.** Vérifier l’intégrité du maître et isoler le symptôme. Mesurer sur un coupon représentatif si le modèle complet dépasse la marge RAM ou VRAM.
- **Pendant.** Traiter un coût à la fois. Privilégier les données strictement identiques, les instances existantes et la séparation des invariants et de l’animation. Comparer à cadrage, moteur, qualité, lumière et instant identiques. Écarter un changement qui modifie visiblement le modèle ou le mouvement.
- **Après.** Rouvrir la livraison et vérifier la vue de démarrage, les cadrages utiles et les animations. Garder les optimisations dont le gain est mesuré sans perte visuelle. Conserver la référence lorsqu’un goulot reste irrésolu.

Toute simplification susceptible de changer l’apparence, tout proxy de substitution et tout nouveau LOD de ce type relèvent d’une mission distincte et explicitement autorisée. Un gain numérique ne remplace jamais la validation visuelle.

Garder `MODEL_ONLY` comme mode de livraison de la source. Réserver les étapes d’export, de qualification Player, de présentation et de développement du générateur aux périmètres demandés. La performance du Player est mesurée par [evoria-performance-engineering](../evoria-performance-engineering/SKILL.md).

## Lectures ciblées

| Situation | Ouvrir selon la décision |
|---|---|
| Choix du budget, lenteur, risque mémoire, reprise après interruption ou optimisation d’un fichier existant | [Diagnostic, budgets et reprise](references/diagnostic-et-reprise.md) |
| Géométrie répétée, Geometry Nodes, retopologie, bake, vent ou cache | [Géométrie et mouvement](references/geometrie-et-mouvement.md) |
| Coût de la matière, transmission, alpha, textures ou VRAM | [Matériaux et textures](references/materiaux-et-textures.md) |
| Prairie, tapis ou fleur répétée | [Herbes et couvert](references/actifs-naturels.md#herbes-et-couvert), puis géométrie, matériaux et budgets selon le coût |
| Terre nue ou parcelle végétalisée avec support | [Sol et microstructure](references/actifs-naturels.md#sol-et-microstructure), avec la fiche SOIL |
| Arbre, fleur isolée, roche, bois mort, mousse, lichen, champignon ou microdétail | [Approche par famille](references/actifs-naturels.md#arbres-flore-et-autres-composants) |
| Cascade, fluide, réseau ou cache lourd | [Eau et fluides](references/actifs-naturels.md#eau-et-fluides), géométrie et mouvement, puis aperçu local |
| Navigation, qualité à l’ouverture ou macro | [Profils Blender](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md#modes-de-performance-du-viewport) `WORK_FAST`, `QUALITY_PREVIEW`, `HERO_INSPECTION` |
| Assemblage, visibilité, streaming ou LOD de jeu dans une mission autorisée | [Assemblage et HDRP](references/assemblage-et-hdrp.md) |
