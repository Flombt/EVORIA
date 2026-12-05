---
name: evoria-visual-quality-audit
description: >-
  Auditer un rendu réel d’Evoria, comparer des captures et identifier les défauts statiques ou temporels par gravité dans une scène ou un profil graphique.
---

# Audit de la qualité visuelle

Quand l’essai porte sur une source Blender, partir du [standard d’aperçu](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) et relever le profil, la vue et les images de timeline réellement inspectées. Pour établir une équivalence après optimisation, appliquer les [conditions de comparaison Blender](../../../docs/art/PERFORMANCE_STANDARD.md#livrer-et-vérifier).

Le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) définit la revue de livraison courante dans Blender. Pour un audit demandé, cibler les critères liés au défaut et limiter les preuves et l’inspection des exports au périmètre de l’audit.

1. Pour un audit Unity demandé, définis la scène, le build ou l’éditeur, l’API graphique, le profil et le scénario. Si l’audit prévoit des captures, consigne les poses de premier plan, de mi-distance et de panorama, avec FOV, exposition et résolution. Garde la même configuration pour juger deux versions. [Vues et parcours de référence](../../../docs/GRAPHICS_PIPELINE.md#vues-et-parcours-de-référence)
2. Au sol, cherche les contacts flottants, intersections, variations d’échelle, mips et répétitions. À mi-distance, inspecte groupements, ombres, brillance des surfaces, silhouettes et transitions de LOD. Au panorama, vérifie composition, étagement et cohérence des zones avec l’atmosphère.
3. Rejoue marche, passage lisière–prairie et rotation près de l’eau. Relève scintillement, ghosting, apparitions de LOD ou d’effets, instabilité d’exposition et reflets qui disparaissent. Isole une variable dans une seconde passe ou dans le Frame Debugger, sans changer les conditions qui reproduisent le défaut.
4. Consigne pour chaque constat gravité, vue, étapes de reproduction, preuve, cause confirmée ou hypothèse, correction proposée et critère de retest. Priorise selon l’impact sur le parcours, la lisibilité et la fréquence.

Pour valider une scène arborée, applique le contrôle du collet, des appuis et de l’empiètement des racines sur le décor à valider. [Contrôle des racines en contexte](../evoria-advanced-tree-ecosystem-engineering/references/terrain-root-integration.md#contrôle-des-racines-en-contexte)

## Exemple et validation

Un scintillement en regardant de biais la fougère peut venir du cutout, des normales ou d’un changement de LOD. Observe à l’arrêt et en marche sur le même trajet, isole la variable et cite l’instant concerné. Si la comparaison n’est réalisable que statiquement, inscris la revue en mouvement comme à vérifier. Un audit sans accès au rendu réel garde la validation visuelle en attente. Lors d’une qualification Unity prévue au projet, consigne les résultats vérifiés dans le [rapport du projet](../../../docs/VALIDATION.md).

Associe `evoria-cinematic-camera` pour le cadrage, `evoria-performance-engineering` pour les coûts et la compétence du système défectueux pour une correction demandée. [Frame Debugger Unity](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/profile-rendering/frame-debugger/debug)
