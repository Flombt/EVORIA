# Pipeline du chêne de référence

Le [standard Model First](../ASSET_PRODUCTION_STANDARD.md#model-first) fixe la livraison d’une création ou d’une reprise. Les recettes ci-dessous décrivent le chêne existant et ses étapes de reproduction. Utiliser uniquement les étapes Unity demandées.

Pour un nouvel arbre en .blend, configurer l’[aperçu Blender](../../../.agents/skills/evoria-advanced-lighting-engineering/references/blender-asset-preview.md) sur la source éditable.

## Sources et retouches

Ouvrir `ASSETS_3D_READY/Trees/TREE_OAK_HERO_01.blend` dans Blender 5.2.1. Le fichier contient les textures empaquetées, les collections LOD0 à LOD3, les microhabitats, la sculpture, les modèles de feuilles et de pousses ainsi que les guides du tronc, des charpentières et des racines. Activer `Scaffolds`, `High definition wood` ou `Leaf and shoot studies` dans l’Outliner pour les inspecter. La sculpture conserve deux modificateurs éditables pour la subdivision et le déplacement photographique.

Le profil `oak_hero.json` définit les axes en mètres sous la forme `[x,y,z,rayon]`, la hauteur, le diamètre, la densité, la cavité et la seed. Les points des axes sont des choix de composition. Le générateur construit les sous-axes alternes, réalise des limbes et dispose des pousses sur les axes terminaux. La seed reproduit la distribution et les UV. Les courbes de la collection `Scaffolds` servent à inspecter l’intention et à reporter un déplacement dans le profil. Une retouche du maillage dans le `.blend` se conserve à l’export direct.

Pour préparer une variation de terrain, déplacer les fins de racines en conservant le pivot au collet et les ancrages aux points où les grosses racines rentrent en terre. Tester la longueur que le sol recouvre autour du pied. La cuvette du laboratoire libère localement un segment de racine. Les surfaces proches et les colliders se contrôlent à nouveau après une retouche importante.

## Génération reproductible

Depuis la racine du dépôt. Adapter le chemin Blender à l’installation et choisir un dossier de travail neuf.

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$work = '.evoria-work/trees/reproduction'
python Tools/Blender/Trees/fetch_scans.py "$work/scans"
& $blender -b --factory-startup --python-exit-code 1 --python Tools/Blender/Trees/produce_oak.py -- `
  --scans "$work/scans" --assets "$work/assets" --output "$work/TREE_OAK_HERO_01.blend"
```

`--blockout` produit les cinq poses de contrôle avant texture. Pour rejouer une preuve historique demandée séparément, `--render-only` avec le `.blend` ouvert reprend les poses nommées. Ajouter `--neutral` pour l’éclairage diffus de référence. La pose `12-leaf-study` ouvre le rameau de contrôle isolé. Le script sélectionne OptiX s’il détecte une carte compatible, puis revient au CPU si nécessaire. `--export-only` relit les collections du `.blend` ouvert et préserve les retouches. Le script écrit les FBX et l’audit dans un nouvel emplacement pour protéger les sources éditées.

```powershell
& $blender -b ASSETS_3D_READY/Trees/TREE_OAK_HERO_01.blend --python-exit-code 1 `
  --python Tools/Blender/Trees/produce_oak.py -- --export-only --assets "$work/reexport"
& $blender -b ASSETS_3D_READY/Trees/TREE_OAK_HERO_01.blend -t 12 --python-exit-code 1 `
  --python Tools/Blender/Trees/bake_collar.py -- --output "$work/collar" --study "$work/OakCollar_Bake.blend"
```

## Surfaces et données

- `SurfaceUV` est le premier canal d’UV. Le bois utilise les directions d’axes projetées sur le maillage fusionné, avec des transitions locales. Les feuilles et les pousses utilisent seize cases d’un atlas 2K. L’écorce utilise une dalle d’environ 1 m. Les habitats partagent un atlas de trois surfaces.
- Les couleurs de sommets `Wind` sont linéaires. R encode l’ancrage lié à la hauteur, G la souplesse par ordre de branche, B une phase issue des axes parents et A la flexion locale des limbes. Les valeurs de mouvement s’échantillonnent sur le même support que la géométrie. Le laboratoire les importe et les contrôle. La déformation temps réel et son raccord à la météo restent des travaux du jalon vivant.
- Les Mask Maps HDRP sont linéaires. R correspond à la métallicité, réglée à zéro, G à l’occlusion, B au masque de détail et A à la smoothness. La couleur est en sRGB. Les normales OpenGL sont importées en `Normal Map`, avec tangentes MikkTSpace calculées sur le maillage triangulé. Les alphas des limbes et pousses utilisent un seuil de 0,42 avec conservation de couverture des mips. [HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)
- `T_Oak_Leaf_Thickness` porte l’épaisseur en R, une propension locale au mouillage en G et la sénescence en B. HDRP/Lit lit l’épaisseur et le Volume enregistre `DP_OakLeaf`. Les paramètres d’humidité et de sénescence sont disponibles pour une future intégration. Les trois autres atlas portent chacun la couleur, la normale et la Mask Map. [Profil de diffusion HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/diffusion-profile-reference.html)
- L’étude `OakCollar_Bake.blend` porte les UV uniques `BakeUV` et le receveur extrait du LOD0. Cycles transfère les normales tangentes et l’AO, puis les attributs de hauteur déplacée et de courbure calculés sur le haut maillage. Le matériau HDRP en production utilise les normales répétables du scan et le relief géométrique du LOD0. Les cartes du collet servent au contrôle et à la future retouche de ce secteur.

## Unity et inspection

FBX triangulé, échelle 1, axe avant `-Z`, haut `Y`. Le pivot est à l’origine au collet. L’étalon asymétrique `UnitReference_1m` et `Axis_Front` / `Axis_Right` permettent de contrôler l’échelle et de rejouer les poses après conversion. Utiliser les suffixes `_LOD0` à `_LOD3` pour les meshes, `COL_` pour les collisions et `Anchor_` pour les attaches. Préfixes `M_` pour les matériaux, `T_` pour les textures, `DP_` pour le profil de diffusion. Le prefab et le FBX portent l’identifiant de l’arbre. Garder les chemins et les `.meta` en remplaçant les binaires.

Ouvrir `Assets/_Project/Scenes/TreeLaboratory.unity`. En Play, cliquer dans la vue Jeu et utiliser ZQSD ou WASD. Échap libère le curseur. F1 à F6 sélectionnent jour, aube, contre-jour, couvert, surfaces humides et nuit. Le mouillage modifie la couleur et la microbrillance de l’écorce dans cette scène d’essai. Les positions de capture sont dans `Laboratory Diagnostics` et le repère métrique dans le décor. Les microhabitats ont leur propre groupe de visibilité et peuvent être désactivés depuis le prefab.

Le menu `Evoria > Tree Laboratory > Import Oak and Create Laboratory` configure l’import des FBX et des textures et génère le prefab et un laboratoire absent. Il réapplique les réglages standard aux matériaux et au prefab de production. Pour conserver une variante Unity éditée, travailler sur une instance ou un prefab dérivé. `Validate Oak Import` contrôle le modèle et les canaux importés. Chaque scène qui réemploie les feuilles doit ajouter `DP_OakLeaf` à son Volume de diffusion actif. [LOD Group Unity](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/lod/lod-group/lod-group-configure)

## Build de vérification et mesures

Le build Windows installe uniquement la scène de laboratoire dans son Player de développement. Les captures et le CSV sont écrits sous `.evoria-work`. Tous les chemins se résolvent depuis la racine du projet et les destinations peuvent être adaptées.

```powershell
$unity = Join-Path $env:ProgramFiles 'Unity/Hub/Editor/6000.6.2f1/Editor/Unity.exe'
$project = (Get-Location).Path
$build = Join-Path $project 'Builds/TreeLaboratory/TreeLaboratory.exe'
$audit = Join-Path $project '.evoria-work/trees/player'
New-Item -ItemType Directory -Force $audit | Out-Null
$buildRun = Start-Process -FilePath $unity -ArgumentList @(
    '-batchmode', '-nographics', '-quit', '-projectPath', "`"$project`"",
    '-executeMethod', 'Evoria.Trees.Editor.TreeLaboratoryBuilder.BuildPlayer',
    '-tree-lab-build-path', "`"$build`"", '-logFile', "`"$audit/build.log`""
) -WorkingDirectory $project -WindowStyle Hidden -PassThru -Wait
if ($buildRun.ExitCode) { throw 'Échec du build du laboratoire.' }
$playerRun = Start-Process -FilePath $build -ArgumentList @(
    '-force-d3d12', '-screen-width', '2560', '-screen-height', '1440',
    '-screen-fullscreen', '0', '-popupwindow', '-evoria-tree-lab', "`"$audit`"",
    '-logFile', "`"$audit/Player.log`""
) -WorkingDirectory $project -WindowStyle Hidden -PassThru -Wait
if ($playerRun.ExitCode) { throw 'Échec du Player du laboratoire.' }
```

Pour reproduire les captures seules, ajouter `-evoria-tree-captures-only` au Player. Pour comparer les performances, maintenir le profil Ultra et le même cadrage, attendre la fermeture du Player et comparer `FrameSamples.csv` et `Configuration.txt` avec la référence. La colonne `render_complete_ms` mesure la soumission HDRP jusqu’à la fin confirmée par la lecture GPU d’un pixel. [API Unity](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/rendering/asyncgpureadbackrequest/waitforcompletion)

Pour rejouer le recul et l’approche, ajouter `-evoria-tree-motion-only`. Ce parcours conserve le choix automatique des LOD et consigne la position, la distance et les triangles de chaque image dans `LodPath.csv`.
