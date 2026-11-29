# Revue du séquoia géant

`TREE_GIANT_SEQUOIA_HERO_01` est un sujet adulte conçu pour l’inspection technique de la bibliothèque botanique. [Fiche du sujet et références](../../art/trees/TREE_GIANT_SEQUOIA_HERO_01.md)

## Reproduction

Environnement de travail du 29 novembre 2026. Blender `5.2.1 LTS` (`9e2066aef7ef`), Unity `6000.6.2f1` (`770e33f6875c`) et HDRP `17.6.0`. Les sources et pièces d’étude sont hors du dossier `Assets`. La photo d’écorce est locale et créditée au registre. Les rendus Blender référencent également les cartes existantes `T_Lab_Ground_*`.

Depuis la racine du projet, choisir une sortie neuve pour produire une nouvelle source. En cas d’interruption des transferts Cycles, `--resume-transfer` reprend les tuiles déjà créées avec le même profil et les mêmes entrées. `--cpu` sélectionne Cycles CPU.

```powershell
$sequoiaBlender = 'D:/Applications/Blender/blender.exe'
$sequoiaWork = '.evoria-work/sequoia/reproduction'
$sequoiaTool = 'Tools/Blender/Trees/produce_sequoia.py'
rtk proxy $sequoiaBlender -b --factory-startup -t 10 --python-exit-code 1 --python $sequoiaTool -- --output $sequoiaWork --cpu --views 07-panorama 08-collet 10-bark-20cm 11-crown 12-foliage-upper 13-foliage-under 14-cones-and-seeds
```

La source éditée peut être réexportée directement. Le preset FBX triangule les meshes, conserve les couleurs et les poids linéaires, utilise une échelle de 1 avec avant `-Z` et haut `Y`, et exclut caméras et lumières. Le cube étalon et les trois repères d’axe contrôlent les mètres et l’orientation. Unity recalcule les tangentes MikkTSpace sur le mesh importé.

```powershell
$sequoiaSource = 'ArtSource/Trees/Cupressaceae/Sequoiadendron/giganteum/TREE_GIANT_SEQUOIA_HERO_01.blend'
rtk proxy $sequoiaBlender -b $sequoiaSource --python-exit-code 1 --python $sequoiaTool -- --export-only --output "$sequoiaWork/reexport"
rtk proxy $sequoiaBlender -b $sequoiaSource --python-exit-code 1 --python $sequoiaTool -- --render-only --neutral --output "$sequoiaWork/neutral" --views 07-panorama 08-collet 10-bark-20cm
```

Dans Unity, le menu **Evoria > Tree Laboratory > Import Giant Sequoia** applique les réglages d’import, reconstruit les matériaux HDRP, enregistre les prefabs et pose le HERO sur le laboratoire en utilisant un rayon sur son sol. **Validate Giant Sequoia Import** instancie le prefab dans une scène de prévisualisation vide pour vérifier ses liens et propriétés. Pour substituer des exports, garder les chemins et les fichiers `.meta` des deux FBX et des textures.

```powershell
$sequoiaUnity = 'C:/Program Files/Unity/Hub/Editor/6000.6.2f1/Editor/Unity.exe'
$sequoiaProject = (Get-Location).Path
$sequoiaEvidence = Join-Path $sequoiaProject '.evoria-work/sequoia/player'
$sequoiaExe = Join-Path $sequoiaProject 'Builds/SequoiaLab/SequoiaLab.exe'
New-Item -ItemType Directory -Force $sequoiaEvidence | Out-Null
rtk proxy $sequoiaUnity -batchmode -nographics -quit -projectPath $sequoiaProject -executeMethod Evoria.Trees.Editor.TreeLaboratoryBuilder.BuildPlayer -tree-lab-build-path $sequoiaExe -logFile "$sequoiaEvidence/build.log"
rtk proxy $sequoiaExe -force-d3d12 -screen-fullscreen 0 -screen-width 2560 -screen-height 1440 -evoria-sequoia-lab $sequoiaEvidence -logFile "$sequoiaEvidence/Player.log"
```

Le mode `-evoria-tree-captures-only` exécute les contrôles et les vues statiques, puis ferme le Player. `-evoria-sequoia-motion-only` mesure les triangles le long d’un aller-retour de 17 à 226 m à LOD automatique. Le benchmark utilise des arbres espacés de 27 m. Les compteurs couvrent les passes de la scène complète.

## Matériaux et cartes

La dalle d’écorce fait 1,10 × 2,40 m. Les cartes 2K livrent une densité nominale d’environ 1 862 texels/m en travers des fibres et 853 texels/m sur leur longueur. La densité locale varie avec l’évasement et la projection aux soudures. La couleur PBR procède de pigments reconstitués, complétés par une chroma photographique locale. La normale emploie un signal photographique passe-haut et le relief synthétique. Le champ de hauteur d’auteur conserve ce relief hors du Player.

Les pousses issues de quatre géométries sont transférées dans huit cases de 512 × 512 d’un atlas 2 048 × 1 024, avec éclairage neutralisé pour la couleur. Un texel représente approximativement 1,66 mm dans la projection source. Une légère extension d’alpha préserve les fines extrémités après minification. Les cartes HDRP gardent les couleurs en sRGB et les données en linéaire. Dans `Mask`, R est la métallicité, G l’occlusion, B la couverture du détail et A la smoothness. Les normales sont OpenGL. Les pousses lointaines utilisent la découpe alpha avec conservation de couverture à 0,36. [Convention HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)
