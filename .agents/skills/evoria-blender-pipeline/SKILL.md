---
name: evoria-blender-pipeline
description: >-
  Créer, préparer ou exporter des modèles Blender pour Unity dans Evoria, notamment la géométrie organique, les UV, le baking, les pivots et les exports FBX ou glTF.
---

# Production Blender et intégration Unity

Suivre le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). Créer ou corriger la source en `MODEL_ONLY` et appliquer l’[aperçu Blender](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md). Pour l’eau, suivre aussi le [standard aquatique V2](../evoria-advanced-waterways-engineering/references/production/physics-first.md).

1. Fixe la taille en mètres, la direction voulue en scène, le point de pose et les composants du modèle. Pour un arbre ou une souche, garde un pivot au contact du sol et réserve aux LOD la même base, les mêmes orientations et les mêmes emplacements de matériaux. Vérifie la direction et l’échelle dans Blender.
2. Travaille silhouette et détails organiques en sculpture ou modélisation, puis retopologie et UV de jeu. Garde les modificateurs et Geometry Nodes éditables dans la source. Vérifie normales, tangentes, faces dégénérées, maillages miroir et UV autour des coutures. Bake le détail avec la triangulation pertinente pour conserver la base des normales à l’import.
3. Incorpore les textures, mets les données de pose et les réglages dans le `.blend`, puis rouvre-le et contrôle le modèle en vue 3D, y compris son mouvement s’il en possède. Publie la source vérifiée selon la [convention commune](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#bibliothèque-centrale-des-modèles-3d).

Appliquer [`NON_DESTRUCTIVE_OPTIMIZATION`](../../../docs/art/PERFORMANCE_STANDARD.md#optimisation-non-destructive) à toute optimisation. Enregistrer l’ouverture sur la géométrie, les matériaux et l’animation de référence. Une variante qui peut changer l’apparence, y compris un LOD ou un proxy, relève d’une mission distincte et explicitement autorisée.

Sélectionner les méthodes Blender par sujet et opération avec le [coordinateur professionnel](../evoria-blender-professional-toolkit/SKILL.md). Utiliser l’exécution locale décrite par ce skill pour les scripts ciblés.

Si le `.blend` comprend un sol de prairie, de tapis végétal, de sous-bois ou de terrain naturel, appliquer [Soil Microstructure First V2](../evoria-advanced-soil-earth-engineering/SKILL.md). Vérifier matrice et granulats à nu sous `PREVIEW_SOIL`, puis le raccord et les appuis sur le relief évalué.

## Export ou intégration sur demande

1. Évalue les modificateurs et instances nécessaires sur la sortie d’export. Exporte la liste positive des meshes et animations de jeu. Pour le FBX, teste et documente axes, facteurs d’échelle, transformations et options d’animation du preset sur la version utilisée. Pour glTF, vérifie d’abord un importeur compatible et la conversion des matériaux. Pour un import demandé, contrôle les dimensions, le pivot, les LOD, les matériaux HDRP et les animations. Vérifie la direction et l’échelle avec le repère asymétrique de 1 m.
2. Automatise les exports répétés avec le même preset et les mêmes contrôles lorsque le lot le justifie. Vérifie les attributs LFS avant intégration et conserve le chemin et le `.meta` d’un asset réimporté.

## Exemple et validation

Pour une racine qui traverse un talus, garde la silhouette dans le LOD proche et bake le relief de l’écorce. Si la normale paraît creuse après import, compare l’orientation, la triangulation et la convention de normal map avant de rebaker. Si l’intégration Unity est demandée, mesure la racine, règle son contact avec le talus et inspecte la couture proche et les LOD en mouvement.

Associe `evoria-photorealistic-assets` pour l’admission et `evoria-python-automation` pour une chaîne automatisée. [Manuel Blender](https://docs.blender.org/manual/en/latest/), [Import de modèles Unity](https://docs.unity.com/en-us/engine/6000.6/manual/assets-and-media/asset-types/models/importing/importing-model-files)
