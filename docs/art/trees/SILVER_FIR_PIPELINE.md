# Sapin pectiné · production et inspection

Cette recette documente le sapin existant. Toute création ou reprise ordinaire suit le [standard Model First](../ASSET_PRODUCTION_STANDARD.md#model-first). Utiliser les étapes d’export et Unity lorsqu’elles sont demandées.

Le [catalogue](catalog.json) donne les chemins et le statut de `TREE_SILVER_FIR_HERO_01`. [Source Blender](../../../ASSETS_3D_READY/Trees/TREE_SILVER_FIR_HERO_01.blend) · [Assets Unity](../../../Assets/_Project/Environment/Trees/Pinaceae/Abies/alba)

## Source et rendus Blender

Dans Blender 5.2.1 LTS, `SOURCE_GUIDES` porte les courbes du fût, des branches et des racines avec leur parent, leur ordre, leur tangente, leur âge apparent et leur flexion. `HIGH_POLY` rassemble le modelé du bois et les distributions Geometry Nodes. Les collections `FOLIAGE_MODULES`, `ACCESSORIES`, `ROOT_MODULES` et `GAME_LOD` donnent accès aux rameaux, aux organes et habitats, aux stations et aux maillages de jeu. Les images sont empaquetées. Les vues de `REVIEW` comprennent les études rapprochées des aiguilles et des cônes.

Générer depuis la racine dans un dossier de travail neuf. `--guides` recharge les points et rayons de courbes de la source indiquée. Les retouches directes de maillage, de Geometry Nodes ou de matériaux restent éditables dans le fichier Blender. `--reuse-maps` permet de reprendre une génération interrompue dans son dossier de travail avec les mêmes textures.

~~~powershell
$firBlender = 'D:/Applications/Blender/blender.exe'
$firTool = 'Tools/Blender/Trees/produce_silver_fir.py'
$firOut = '.evoria-work/silver-fir/regeneration'
rtk proxy $firBlender -b --python-exit-code 7 --python $firTool -- blockout --output $firOut
rtk proxy $firBlender -b --python-exit-code 7 --python $firTool -- build --output $firOut
$firSource = "$firOut/TREE_SILVER_FIR_HERO_01.blend"
rtk proxy $firBlender -b $firSource --python-exit-code 7 --python $firTool -- review --output "$firOut/review"
rtk proxy $firBlender -b $firSource --python-exit-code 7 --python $firTool -- bake --output "$firOut/bake"
~~~

Ajouter `--neutral` pour l’éclairage neutre et `--views 14-root-flat 15-root-slope 16-root-rocky` pour les contacts au sol. `RootStations.json` contient les enveloppes comparées à la surface. Le tuilage axial de l’écorce porte 2 048 px sur 1,38 m, soit 1 484 texels/m au nominal. Le matériau de jeu lit `SurfaceUV`, la normale répétable et la Mask Map. Le bake de contrôle utilise les îlots `BakeUV` pour le relief, l’AO, la courbure et les normales. L’atlas des rameaux projette les maillages d’aiguilles dessus et dessous. Il garde le détourage, les normales, la brillance et l’épaisseur. [Mask Maps HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)

## Prefab et conditions

Poser le pivot à la surface, fût vertical. Inspecter le côté descendant sur une pente. Le modèle possède sept volumes de collision indépendants pour le tronc, les cinq racines et un moignon bas. La litière possède son propre prefab.

Le vent utilise le skinning natif. Le fût comporte trois segments mobiles au-dessus de l’ancrage. Les charpentières et rameaux partagent la hiérarchie de pose entre LOD. En couleurs de sommets, R donne l’exposition, G la progression sur l’axe, B la phase de famille et A la souplesse ou l’exposition des cartes. La déformation utilise les poids des os. Les renderers skinnés émettent les vecteurs de mouvement.

En Play, le composant `SilverFirEnvironment` expose la saison, le vent monde en m/s, le mouillage normalisé et la charge de neige. Les interfaces sont `SetWind`, `SetSurfaceWetness`, `SetSeason` et `SetSnowLoad`. Le laboratoire réemploie les éclairages existants et transmet l’état humide au sujet. Les aiguilles persistent en hiver.

## Import et build Windows

Le menu **Evoria / Tree Laboratory / Import European Silver Fir** configure l’import, reconstruit les matériaux, inscrit le profil de diffusion et place le prefab. Les modifications propres à une instance peuvent être gardées dans un prefab dérivé. [Import Unity 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/assets-and-media/asset-types/models/importing/importing-model-files) · [LOD Group](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/lod/lod-group/lod-group-configure)

~~~powershell
$firUnity = 'C:/Program Files/Unity/Hub/Editor/6000.6.2f1/Editor/Unity.exe'
$firProject = (Get-Location).Path
$firRun = Join-Path $firProject '.evoria-work/silver-fir/player'
$firExe = Join-Path $firProject 'Builds/SilverFir/SilverFir.exe'
New-Item -ItemType Directory -Force $firRun | Out-Null
rtk proxy $firUnity -batchmode -nographics -quit -projectPath $firProject -executeMethod Evoria.Trees.Editor.SilverFirLibraryBuilder.Import -silver-fir-audit "$firRun/Import.txt" -logFile "$firRun/Import.log"
rtk proxy $firUnity -batchmode -nographics -quit -projectPath $firProject -executeMethod Evoria.Trees.Editor.SilverFirLibraryBuilder.BuildPlayer -silver-fir-build $firExe -logFile "$firRun/Build.log"
rtk proxy $firExe -force-d3d12 -screen-fullscreen 0 -screen-width 2560 -screen-height 1440 -evoria-silver-fir $firRun -logFile "$firRun/Player.log"
~~~

`-evoria-silver-fir-captures-only` rejoue les vues et le parcours. `-evoria-silver-fir-benchmark-only` mesure le peuplement. Le compteur de fin de rendu mesure le temps entre la soumission HDRP et la lecture d’un pixel. [Lecture GPU Unity](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/rendering/asyncgpureadbackrequest/waitforcompletion)
