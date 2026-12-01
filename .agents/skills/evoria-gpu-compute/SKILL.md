---
name: evoria-gpu-compute
description: >-
  Concevoir, intégrer ou profiler un compute shader Evoria avec dispatch, buffers, synchronisation et lecture GPU, pour du calcul parallèle justifié par des mesures.
---

# Calcul parallèle sur le GPU

Pour les buffers qui alimentent un asset naturel, reprendre les unités et les frontières entre données de modèle, d’état et de rendu du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Mesure l’implémentation de référence et note le volume de travail, la fréquence et où le résultat est consommé. Vérifie `SystemInfo.supportsComputeShaders` et les besoins du kernel. Transfère le calcul si le gain de bout en bout justifie le dispatch et les copies. Une sortie consommée directement par un shader ou un rendu procédural favorise le maintien des données sur le GPU.
2. Définis l’agencement C# et HLSL, les types, le stride, la capacité maximale et qui possède chaque `GraphicsBuffer` ou `ComputeBuffer`. Lie toutes les ressources utilisées par le kernel et initialise celles lues avant la première écriture. Réutilise les allocations et redimensionne quand la capacité l’exige.
3. Interroge `GetKernelThreadGroupSizes`, arrondis le nombre de groupes à l’entier supérieur et borne les lectures et écritures au nombre d’éléments valide. Ignore un dispatch de taille nulle. Si le kernel utilise une barrière de groupe, fais converger tous les threads vers la barrière et protège les accès hors limites.
4. Organise l’ordre des producteurs et consommateurs et vérifie les synchronisations entre files si le rendu utilise plusieurs queues. Pour une lecture CPU nécessaire, vérifie la prise en charge d’`AsyncGPUReadback`, la latence et les erreurs. Garde la ressource valide jusqu’à la fin de l’opération qui l’utilise, puis libère-la selon le cycle de vie du propriétaire.

## Exemple et validation

Un champ de rafales peut fournir une texture basse résolution échantillonnée par les shaders de végétation. Compare avec un échantillonnage analytique en vertex et prévois ce chemin de repli si le calcul GPU est incompatible ou plus coûteux. Teste zéro élément, un groupe incomplet, un redimensionnement et la désactivation pendant une lecture demandée. Compare quelques résultats à une référence CPU avec une tolérance adaptée. Mesure CPU, GPU, mémoire et transferts sur DirectX 12 et Metal selon les cibles disponibles.

Associe `evoria-performance-engineering` pour la mesure comparative et `evoria-hlsl-graphics` si les mêmes données alimentent aussi des passes de rendu. [Compute shaders Unity](https://docs.unity.com/en-us/engine/6000.6/manual/materials-and-shaders/shaders/writing-custom/class-compute-shader)
