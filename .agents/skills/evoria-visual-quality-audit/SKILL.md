---
name: evoria-visual-quality-audit
description: >-
  Auditer un rendu réel d’Evoria, comparer des captures et identifier les défauts statiques ou temporels par gravité dans une scène ou un profil graphique.
---

# Audit de la qualité visuelle

Quand l’essai porte sur une source Blender, partir du [standard d’aperçu](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) et relever le profil, la vue et les images de timeline réellement inspectées.

Pour auditer un asset naturel, contrôler la Base Color isolée, la réponse aux sources et les objets d’export selon le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Définis la scène, le build ou l’éditeur, l’API graphique, le profil et le scénario. Fais des captures reproductibles au premier plan, à mi-distance et en panorama, avec pose, FOV, exposition et résolution. Garde la même configuration pour juger deux versions. [Vues et parcours de référence](../../../docs/GRAPHICS_PIPELINE.md#vues-et-parcours-de-référence)
2. Au sol, cherche les contacts flottants, intersections, variations d’échelle, mips et répétitions. À mi-distance, inspecte groupements, ombres, brillance des surfaces, silhouettes et transitions de LOD. Au panorama, vérifie composition, étagement et cohérence des zones avec l’atmosphère.
3. Rejoue marche, passage lisière–prairie et rotation près de l’eau. Relève scintillement, ghosting, apparitions de LOD ou d’effets, instabilité d’exposition et reflets qui disparaissent. Isole une variable dans une seconde passe ou dans le Frame Debugger, sans changer les conditions qui reproduisent le défaut.
4. Consigne pour chaque constat gravité, vue, étapes de reproduction, preuve, cause confirmée ou hypothèse, correction proposée et critère de retest. Priorise selon l’impact sur le parcours, la lisibilité et la fréquence.

## Exemple et validation

Un scintillement en regardant de biais la fougère peut venir du cutout, des normales ou d’un changement de LOD. Capture l’arrêt et la marche sur le même trajet, isole la variable et cite l’image ou l’instant. Si la comparaison n’est réalisable que statiquement, inscris la revue en mouvement comme à vérifier. Un audit sans accès au rendu réel garde la validation visuelle en attente. Consigne les résultats vérifiés dans le [rapport du projet](../../../docs/VALIDATION.md).

Associe `evoria-cinematic-camera` pour le cadrage, `evoria-performance-engineering` pour les coûts et la compétence du système défectueux pour une correction demandée. [Frame Debugger Unity](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/profile-rendering/frame-debugger/debug)
