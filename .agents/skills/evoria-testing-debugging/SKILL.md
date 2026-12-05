---
name: evoria-testing-debugging
description: >-
  Reproduire ou vérifier un défaut Unity dans Evoria avec journaux, Unity Test Framework, NUnit, suites EditMode et PlayMode et contrôles du Player.
---

# Tests et diagnostic Unity

Pour une création ou une reprise Blender, suivre les [vérifications essentielles](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#vérifications-essentielles). Utiliser ce skill pour les contrôles Unity demandés.

1. Établis une reproduction minimale sur l’éditeur exact et la scène ou le Player concernés. Note les réglages et la séquence d’actions. Traite la première erreur causale du journal, puis vérifie qu’elle explique les symptômes observés. Pour un package, compare manifest, lock, cache installé et journaux de résolution.
2. En EditMode, vérifie les calculs purs, les références sérialisées, les prefabs et les réglages de démarrage. En PlayMode, vérifie le chargement, le cycle de vie, les entrées et collisions. Réutilise les suites dans `Assets/_Project/Tests/`. Ajoute un test de régression ciblé lorsque les vérifications existantes ne capturent pas la cause.
3. Cherche les scripts et références manquants, erreurs de compilation et exceptions avant de corriger des symptômes en cascade. Pour un matériau rose, vérifie le pipeline actif, l’assignation, la passe ou variante compilée et son inclusion dans le Player. Un test sans contexte graphique ne suffit pas pour cette étape.
4. Rejoue le cas, la suite concernée et le contrôle du Player quand le défaut s’y produit. Sauvegarde XML et journaux dans la sortie prévue. Le résultat distingue test exécuté, échec, vérification manuelle et vérification en attente. [Exécution des suites de la Fondation](../../../docs/VALIDATION.md#reproduire-les-tests-par-ligne-de-commande)

## Exemple et validation

Si `L_PrototypeValley` se charge mais que le rig reste immobile, vérifie la référence à `ExplorationCameraSettings` en EditMode, puis les entrées virtuelles et la collision en PlayMode. Si le test passe mais que le curseur reste libre, reproduis dans le Player au premier plan. Consigne le premier écart observé et le retest qui le résout.

Associe `evoria-csharp-engineering` pour la cause C#, `evoria-shaderlab-materials` ou `evoria-hdrp-rendering` pour un défaut graphique et `evoria-config-build-tooling` pour la CLI et les packages. [Unity Test Framework](https://docs.unity3d.com/Packages/com.unity.test-framework@1.8/manual/index.html)
