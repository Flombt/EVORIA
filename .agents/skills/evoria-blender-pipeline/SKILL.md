---
name: evoria-blender-pipeline
description: >-
  Créer, préparer ou exporter des modèles Blender pour Unity dans Evoria, notamment la géométrie organique, les UV, le baking, les pivots et les exports FBX ou glTF.
---

# Blender vers Unity

Pour produire une référence WAT, appliquer le [standard Blender aquatique V2](../evoria-advanced-waterways-engineering/references/production/physics-first.md) pour le livrable et la preuve. Le flux d’export ci-dessous s’applique si l’intégration est demandée.

Avant de livrer une source, appliquer le [standard d’aperçu Blender](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md). Pour les bakes et la sélection des objets de la scène source à exporter vers Unity, suivre le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Fixe la taille en mètres, la direction voulue en scène, le point de pose et les composants du modèle. Pour un arbre ou une souche, garde un pivot au contact du sol et réserve aux LOD la même base, les mêmes orientations et les mêmes emplacements de matériaux. Contrôle la direction et l’échelle dans Unity avec un repère asymétrique de 1 m.
2. Travaille silhouette et détails organiques en sculpture ou modélisation, puis retopologie et UV de jeu. Réalise les modificateurs et instances Geometry Nodes nécessaires sur une sortie d’export. Vérifie normales, tangentes, faces dégénérées, maillages miroir et UV autour des coutures. Bake le détail avec la triangulation pertinente pour conserver la base des normales à l’import.
3. Garde une source éditable et exporte les meshes et animations nécessaires. Pour le FBX, teste et documente axes, facteurs d’échelle, transformations et options d’animation du preset sur la version utilisée. Pour glTF, vérifie d’abord un importeur compatible et la conversion des matériaux. Fais un import témoin où tu peux observer les dimensions, le pivot, les LOD, les matériaux HDRP et les éventuelles animations.
4. Automatise les exports répétés avec le même preset et les mêmes contrôles lorsque le lot le justifie. Vérifie les attributs LFS avant intégration et conserve le chemin et le `.meta` d’un asset réimporté.

## Exemple et validation

Pour une racine qui traverse un talus, garde la silhouette dans le LOD proche et bake le relief de l’écorce. Si la normale paraît creuse après import, compare l’orientation, la triangulation et la convention de normal map avant de rebaker. Mesure la racine dans Unity, règle son contact avec le talus et inspecte la couture proche et les LOD en mouvement.

Associe `evoria-photorealistic-assets` pour l’admission et `evoria-python-automation` pour une chaîne automatisée. [Manuel Blender](https://docs.blender.org/manual/en/latest/), [Import de modèles Unity](https://docs.unity.com/en-us/engine/6000.6/manual/assets-and-media/asset-types/models/importing/importing-model-files)
