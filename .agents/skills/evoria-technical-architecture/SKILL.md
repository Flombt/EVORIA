---
name: evoria-technical-architecture
description: >-
  Concevoir ou réviser les frontières de systèmes, assemblies, données et dépendances d’Evoria en fonction du jalon et des évolutions concrètes.
---

# Architecture technique d’Evoria

Pour un système qui produit ou consomme les données d’un asset naturel, prendre les frontières et propriétaires du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Cartographie le flux actuel depuis la scène, le propriétaire de chaque donnée et les dépendances réellement importées. Pars de `Evoria.Exploration` pour la caméra et de la configuration HDRP existante. [Architecture de la Fondation](../../../docs/ARCHITECTURE.md)
2. Définis les frontières utiles au changement. Exploration/Camera possède les entrées et le rig. Terrain possède relief et masques. Environment peut agréger des signaux de Weather lorsque plusieurs consommateurs existent. Vegetation, Water, Wildlife et Audio interprètent ces signaux selon leur domaine. Rendering possède la configuration du pipeline et Tools reste côté éditeur. Réserve Core aux contrats effectivement partagés.
3. Choisis une direction de dépendance. Un consommateur peut recevoir un état d’environnement par un composant ou un contrat testé sans que son producteur connaisse tous les effets. Sépare les réglages sérialisés de l’état runtime, les données artistiques des outils de génération et les sorties réimportables des sources.
4. N’introduis une assembly ou une extension que si la frontière évite un cycle, isole une plateforme ou sert des consommateurs identifiés. Documente la décision, son coût et le plan de migration des références. Laisse aux futurs jalons les interactions de restauration, la progression et la simulation des écosystèmes.

## Exemple et validation

Pour un futur vent commun, les plantes et l’audio peuvent lire une même valeur de direction et d’intensité sans se référencer. Vérifie qui résout cette dépendance quand une scène se charge, ce qui arrive si le producteur est désactivé et si le Player compile sans assembly Editor. Une extension écologique ultérieure pourra fournir un état ou des données supplémentaires au point d’intégration retenu.

Associe `evoria-csharp-engineering` pour concrétiser la frontière et `evoria-documentation-management` pour consigner la décision. [Assemblies Unity](https://docs.unity.com/en-us/engine/6000.6/manual/programming-environment/script-compilation/assembly-definition-files)
