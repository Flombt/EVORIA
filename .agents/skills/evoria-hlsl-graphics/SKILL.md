---
name: evoria-hlsl-graphics
description: >-
  Écrire ou diagnostiquer du HLSL dans Evoria pour les fonctions Shader Graph, la déformation de sommets, les espaces de coordonnées et les artefacts de shader HDRP.
---

# Programmation graphique HLSL

Pour un shader d’asset naturel, préparer les entrées PBR et les champs d’état selon le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Reproduis le défaut ou établis la référence avec HDRP/Lit ou Shader Graph. Ajoute une fonction HLSL si une opération partagée, une déformation ou un contrôle précis de l’échantillonnage le justifie. Consulte les includes du package résolu avant d’appeler une fonction spécifique à HDRP.
2. Note l’espace de chaque entrée et sortie. Distingue positions et directions, espace objet et monde relatif à la caméra, puis calcule les normales avec les transformations prévues pour une échelle non uniforme. Vérifie la base tangente, son signe et la renormalisation après interpolation ou fusion.
3. Choisis l’étage vertex pour les opérations interpolables et le fragment pour les détails qui dépendent du pixel. Déplace seulement ce que le maillage échantillonne suffisamment. Pour le PBR, garde les entrées physiques du modèle Lit et vérifie séparément diffuse, Fresnel, spéculaire et transmission selon le matériau.
4. Contrôle la cohérence du déplacement entre la couleur, les ombres, la profondeur et les vecteurs de mouvement. Vérifie les bornes de rendu et les dérivées ou mipmaps après déformation des UV. Garde les positions en précision suffisante et compare le coût des lectures, des variantes et des passes sur la cible.

## Exemple et diagnostic

Pour une branche souple, ancre les sommets à la base avec un poids du mesh et échantillonne une phase de vent en coordonnées stables. Compare deux instances déplacées et une instance à échelle non uniforme. Un motif qui glisse au mouvement caméra indique un espace à vérifier. Si l’ombre diverge ou que le TAA laisse une traînée, inspecte les passes et les vecteurs plutôt que d’ajuster la couleur du matériau.

Isole un canal avec une sortie de diagnostic, puis retire cette sortie du shader livré. Examine la passe qui échoue dans le journal de compilation et le Frame Debugger. Accepte la modification après compilation dans le Player cible et comparaison de vues statiques et en mouvement, avec le coût GPU annoté si le chemin est fréquent.

Associe `evoria-shaderlab-materials` pour les propriétés et le graphe, et `evoria-gpu-compute` pour un kernel piloté par C#. [Optimisation des shaders](https://docs.unity.com/en-us/engine/6000.6/manual/materials-and-shaders/shaders/sl-shader-performance), [Shader Graph](https://docs.unity3d.com/Packages/com.unity.shadergraph@17.6/manual/index.html)
