# Revue du banian indien · TREE_BANYAN_HERO_01

Sujet adulte de milieu tropical à mousson. Seed `140852482`, profil v1 et unités métriques. La fiche décrit les choix anatomiques, les références photographiques et les conditions de placement. [Fiche botanique et technique](../../art/trees/TREE_BANYAN_HERO_01.md)

## Vérifications de terrain

Le même tronc et les mêmes axes porteurs ont servi aux trois essais. Les extrémités des piliers et les racines terrestres sont ajustées au profil de sol de chaque essai. Des rayons verticaux interrogent les maillages de terrain aux neuf points d’enfouissement et le maillage fusionné est contrôlé près de chaque appui. [Sol plan](banyan/terrain/placement-level.png) · [Pente](banyan/terrain/placement-slope.png) · [Latérite](banyan/terrain/placement-laterite.png) · [Mesures des contacts](banyan/terrain/SiteContacts.json)

## Reproduction

Exécuter depuis la racine du projet avec Blender 5.2.1 LTS. Utiliser des dossiers de travail neufs et garder la source de production dans `ArtSource`.

```powershell
$banyanBlender = 'D:/Applications/Blender/blender.exe'
$banyanReview = 'D:/EvoriaBanyanReproduction'
$banyanTool = 'Tools/Blender/Trees/produce_banyan.py'
rtk proxy $banyanBlender -b --factory-startup --python-exit-code 1 --python $banyanTool -- build `
    --stage "$banyanReview/Production" --renders "$banyanReview/Daylight" `
    --views 07-hero 06-gallery 08-roots-2m 12-figs-50cm 13-leaf-underside 04-top
rtk proxy $banyanBlender -b "$banyanReview/Production/TREE_BANYAN_HERO_01.blend" -t 8 `
    --python-exit-code 1 --python Tools/Blender/Trees/bake_collar.py -- --tree banyan --size 1024 `
    --output "$banyanReview/CollarBake" --study "$banyanReview/BanyanCollar_Bake.blend"
rtk proxy $banyanBlender -b --factory-startup --python-exit-code 1 --python $banyanTool -- terrain `
    --renders "$banyanReview/Terrain"
```

Dans Unity, ouvrir `TreeLaboratory.unity` et sélectionner `TREE_BANYAN_HERO_01` dans la hiérarchie. La commande **Evoria → Tree Laboratory → Validate Indian Banyan** vérifie l’étalon, les LOD, les attributs et les ressources importées. Pour une pose en scène neuve, déposer le prefab au sol et éclairer avec le Volume HDRP du projet. Le profil de diffusion du banian est ajouté au Volume HDRP par défaut par la commande d’import.

Le Player de vérification crée une scène neuve le temps du build et place le prefab sur un plan. La commande ne nécessite aucun placement dans la carte d’Evoria. Pour limiter l’essai aux captures et au parcours LOD, ajouter `-evoria-banyan-captures-only` au Player.

```powershell
$banyanUnity = 'C:/Program Files/Unity/Hub/Editor/6000.6.2f1/Editor/Unity.exe'
$banyanProject = (Get-Location).Path
$banyanPlayer = "$banyanReview/Player/BanyanReview.exe"
rtk proxy $banyanUnity -batchmode -nographics -quit -projectPath $banyanProject `
    -executeMethod Evoria.Trees.Editor.BanyanReviewBuilder.BuildPlayer `
    -evoria-banyan-build $banyanPlayer -logFile "$banyanReview/build.log"
rtk proxy $banyanPlayer -force-d3d12 -screen-width 2560 -screen-height 1440 -screen-fullscreen 0 `
    -evoria-banyan-report "$banyanReview/Results" -logFile "$banyanReview/player.log"
```
