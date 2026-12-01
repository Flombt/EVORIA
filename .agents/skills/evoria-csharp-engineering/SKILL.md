---
name: evoria-csharp-engineering
description: >-
  Implémenter ou diagnostiquer du C# runtime Unity dans Evoria pour les composants, les données sérialisées, le cycle de vie, les dépendances et les allocations.
---

# Ingénierie C# Unity

Pour les composants d’assets naturels, respecter les propriétaires de données et la composition des états du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

## Concevoir le changement

1. Repère le composant, son assembly et les scènes ou prefabs qui le configurent. Décris la responsabilité, les invariants et le propriétaire des données. La caméra existante illustre la séparation entre logique et données réglables. [Architecture de la Fondation](../../../docs/ARCHITECTURE.md)
2. Compose des `MonoBehaviour` pour adapter la scène. Garde les transformations calculables dans des méthodes ou types C# testables. Stocke les réglages partagés dans des `ScriptableObject` et garde l’état mutable propre à chaque instance. Expose des champs privés sérialisés et des accès en lecture lorsque l’inspecteur doit les régler. Préserve les valeurs existantes lors des renommages, avec `FormerlySerializedAs` si le champ reste compatible.
3. Initialise et vérifie les références locales dans `Awake`. Utilise `Start` pour une initialisation qui dépend des `Awake` des autres objets déjà présents. Associe les abonnements et ressources réactivables à `OnEnable` et `OnDisable`. Libère dans `OnDestroy` les ressources détenues jusqu’à destruction. Ne déduis pas un ordre pour deux instances du même type.
4. Lis les entrées et avance la logique par image dans `Update`. Réserve `FixedUpdate` à la physique cadencée, puis `LateUpdate` au suivi qui dépend des poses calculées durant l’image. Teste à plusieurs cadences et avec des images lentes. Pour une capsule `CharacterController`, suis la cadence du code de mouvement existant.
5. Réutilise les assemblies et les dépendances concrètes. Choisis une interface pour un échange qui a plusieurs implémentations utiles, un événement typé pour une notification dont la durée de vie est claire et une collection adaptée aux recherches et à l’ordre attendus. Mesure `GC.Alloc` et les temps des chemins fréquents avant d’introduire Jobs, Burst ou des conteneurs natifs.

## Exemple et validation

Pour un vent partagé, garde la configuration dans un asset et l’état courant dans un composant environnemental. Fournis une valeur échantillonnée à la végétation et déclenche les abonnements seulement si un changement discret le justifie. Une mise à jour répétée après réactivation signale d’abord un abonnement à vérifier. Confirme la configuration en EditMode, le comportement à l’activation en PlayMode et le coût sur le parcours qui utilise le système. Étends les mêmes invariants aux réglages graphiques et aux futurs consommateurs de faune ou de restauration lorsqu’ils entrent dans leur jalon.

Pour d’autres systèmes et les migrations sérialisées, consulte les [exemples de configuration et de cycle de vie](references/runtime-patterns.md). Associe `evoria-testing-debugging` pour une régression et `evoria-technical-architecture` si une frontière d’assembly change. Pour Burst, consulte aussi la documentation livrée avec le package résolu. [Cycle de vie Unity](https://docs.unity.com/en-us/engine/6000.6/manual/scripting/managing-update-order/execution-order), [Jobs Unity](https://docs.unity.com/en-us/engine/6000.6/manual/scripting/programming-distribute-work-threads/job-system/overview)
