---
name: evoria-cinematic-camera
description: >-
  Modifier la caméra d’exploration existante d’Evoria ou diagnostiquer une régression des entrées, du curseur, des collisions ou du confort. Utiliser aussi pour l’inspection en caméra libre et les poses de capture reproductibles.
---

# Caméra subjective et prises de vue

Pour comparer les conditions lumineuses ou contrôler une présentation d’asset, utiliser les vues du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Pars de `ExplorationCamera` et `ExplorationCameraSettings`. Conserve la caméra seule à hauteur humaine, avec 1,65 m et un champ horizontal de 90° comme référence de Fondation. Vérifie que la conversion en champ vertical suit le ratio. Sépare le lacet du rig du pitch borné de la caméra. [Contrôles et réglages existants](../../../docs/ARCHITECTURE.md)
2. Préserve l’Input System sur positions physiques ZQSD/WASD, le retour du curseur avec Échap ou perte de focus, et la capture au clic. Garde la vitesse diagonale bornée et distingue une vitesse par seconde d’un delta de souris. Ajuste le `CharacterController` avec pentes, marches, gravité et obstacles sur le trajet réel.
3. Pour une caméra libre demandée, donne-lui une activation explicite et sépare son état de la capsule au sol. Au retour à l’exploration, rétablis une pose valide, les entrées et la capture prévues. Pour les captures, note pose, FOV et scénario, et masque les éléments d’interface concernés. [Format des vues de référence](../../../docs/GRAPHICS_PIPELINE.md#vues-et-parcours-de-référence)
4. Calibre le confort à l’arrêt, en rotation, en marche et lors des changements de mode. Garde les oscillations et accélérations maîtrisées. Expose la profondeur de champ et le flou de mouvement selon l’usage de la vue.

## Exemple et validation

Pars du point de départ de `L_PrototypeValley`, teste diagonale, rampe, bordures, clic, Échap, perte de focus et reprise. Un mouvement saccadé sur la rampe demande d’isoler le contact au sol de l’échantillonnage caméra. Rejoue les suites existantes et vérifie le curseur dans un Player au premier plan. Pour un preset de capture, recharge la pose et compare le cadrage avec le même ratio.

Pour concevoir une locomotion avec mouvements secondaires, des profils de confort ou des transitions perceptives entre milieux, consulte [Immersion à la première personne](../evoria-advanced-first-person-immersion/SKILL.md). Associe `evoria-csharp-engineering` pour la logique et `evoria-testing-debugging` pour reproduire une régression. [Unity Input System](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/manual/index.html)
