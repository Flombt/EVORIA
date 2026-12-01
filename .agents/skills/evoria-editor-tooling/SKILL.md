---
name: evoria-editor-tooling
description: >-
  Créer ou diagnostiquer des outils C# de l’éditeur Unity d’Evoria pour inspecter, générer ou modifier des scènes, des prefabs et des assets avec prévisualisation et annulation.
---

# Outils de l’éditeur Unity

Pour les outils qui importent ou assemblent des assets naturels, reprendre les contrôles d’export et de prefab du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Garde `UnityEditor` dans une assembly limitée à Editor. Choisis un `PropertyDrawer` pour une propriété réutilisée, un `CustomEditor` pour un composant et une `EditorWindow` pour une opération sur un périmètre de scène ou de projet.
2. Expose les paramètres et la portée avant exécution. Sépare la collecte et la prévisualisation de l’application. Pour un générateur, montre la seed, les entrées, les ajouts, les mises à jour et les objets à retirer. Identifie explicitement les sorties que l’outil détient et conserve les modifications artistiques hors de ce périmètre.
3. Utilise `SerializedObject` et `SerializedProperty` pour les modifications d’inspecteur. Enregistre les changements de scène avec les méthodes `Undo` adaptées à la création, au changement de parent ou à la modification. Vérifie les overrides des instances de prefabs et emploie `PrefabUtility` pour les opérations dédiées. Pour les créations ou réécritures sur disque, vérifie ce que l’annulation couvre et valide le lot avant écriture.
4. Prépare tout le plan avant de créer ou modifier. Mets à jour les assets existants via `AssetDatabase` afin de conserver leur identité. Si tu suspends les imports pour une opération groupée, rétablis-les en `finally`. À la relance, rapproche les sorties à partir d’identifiants stables au lieu d’ajouter une copie.

## Exemple et validation

Un outil de placement de rochers affiche les candidats selon la pente et les exclusions, puis applique le lot sur un parent propriétaire. Exécute deux fois avec les mêmes données et vérifie que l’aperçu du second passage est vide. Change un paramètre, annule et rétablis le lot dans l’éditeur, sauvegarde puis recharge la scène. Vérifie la persistance des références et la conservation des objets placés à la main.

Associe `evoria-procedural-generation` si les décisions de placement doivent être déterministes et `evoria-testing-debugging` pour vérifier un import ou une mise à jour de prefab. [Flux de travail Asset Database](https://docs.unity.com/en-us/engine/6000.6/manual/assets-and-media/asset-database/customizing-workflow)
