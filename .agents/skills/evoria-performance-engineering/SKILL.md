---
name: evoria-performance-engineering
description: >-
  Mesurer, diagnostiquer ou optimiser les performances d’Evoria en Player Unity, pour les temps CPU et GPU, la mémoire, le streaming et les budgets par système.
---

# Performances du Player Unity

Pour la conception, le coût d’une source Blender ou la préparation d’un assemblage, partir du [Skill de performance visuelle](../evoria-advanced-visual-performance-engineering/SKILL.md). En Player, comparer les mêmes états, canaux et conditions de rendu pour vérifier le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Reproduis le ralentissement avec un Player, une qualité, une résolution et un parcours identifiés. Pour Ultra, la cible de travail est 60 images/s en 2560 × 1440 sur le poste de référence RTX 5070 Ti Laptop 12 Go, Core Ultra 7 255HX et 32 Go de RAM. Vérifie sur quel matériel et à quelle résolution interne la mesure est faite. [Protocole de profilage](references/profiling-run.md)
2. Compare CPU main/render, GPU et attentes de présentation. Utilise Unity Profiler, GPU Profiler et Frame Debugger selon le symptôme. Examine allocations, draw calls, SetPass, géométrie, ombres et overdraw. Pour une croissance mémoire, compare des captures Memory Profiler et contrôle le streaming. Utilise RenderDoc si l’API cible et le diagnostic d’une passe s’y prêtent.
3. Isole une hypothèse à la fois. Pour la végétation ou les meshes, compare LOD, occlusion, instanciation, SRP Batcher et GPU Resident Drawer selon l’éligibilité réelle. Pour les textures, mesure mips résidents et streaming. Teste résolution dynamique et upscaleurs comme DLSS si matériel et pipeline le permettent, avec un contrôle de stabilité temporelle et un repli documenté.
4. Fixe des enveloppes par sous-système à partir des captures. Rejoue le même parcours après modification avec les mêmes réglages. Garde l’amélioration si le gain apparaît dans les métriques pertinentes et que la qualité du parcours est maintenue. Distingue les résultats de développement des mesures de référence du Player.

## Exemple et validation

Si Ultra ralentit en approchant du bassin, mesure séparément une vue vers l’eau et une vue vers le sous-bois, puis isole la passe dominante. Un gain qui apparaît seulement en réduisant la résolution suggère un coût lié aux pixels à confirmer. Consigne CPU, GPU, temps de trame, mémoire et captures avant/après. Accompagne toute inférence sur le matériel d’une vérification sur la cible.

Associe `evoria-hdrp-rendering` pour l’identification des passes et `evoria-visual-quality-audit` pour les effets visibles. [Analyse et profilage Unity](https://docs.unity.com/en-us/engine/6000.6/manual/analysis)
