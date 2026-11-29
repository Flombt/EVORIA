# Validation de TREE_RED_MANGROVE_HERO_01

Production du 29 novembre 2026 avec Blender 5.2.1 LTS et Unity 6000.6.2f1, HDRP 17.6.0. L’identité et les proportions ont été contrôlées sur le profil d’un adulte de bord de chenal. [Fiche botanique et planche de références](../../art/trees/TREE_RED_MANGROVE_HERO_01.md)

## Anatomie et fabrication

Le profil métrique utilise la seed `715923`. Le blockout a d’abord révélé une cime aplatie par le plafond de génération et une trouée marquée au-dessus de la branche basse côté chenal. Le profil suivant a arrondi les hauteurs de cime, ajouté une charpentière intérieure et repris une divergence du réseau racinaire. Les vues orthographiques et la vue depuis le repère à 1,70 m donnent les preuves du changement.

La couronne finale compte 125 éventails, 737 axes secondaires fins, 3 307 pousses et 23 918 limbes dans sa distribution source. Les attaches portent des pétioles, des stipules, des cymes et des propagules mesurées à l’échelle. Les grandes jonctions du bois sont fusionnées par voxelisation de la structure seule, puis reprojetées en UV de fil. Les racines les plus fines conservent leur propre maillage. Les guides, les modules, les points d’instance Geometry Nodes, les trois niveaux de jeu et le haut maillage éditable sont organisés par collections dans la source.

## Cartes et canaux

| Donnée | Échelle de production | Usage |
|---|---|---|
| Écorce du fût et rhizophores | Deux surfaces répétables 2 048². Pas axial de 0,84 m, soit environ 2 438 texels/m en longueur. | Base Color sRGB, normale tangentielle et Mask Map. Les couleurs des tissus, la hauteur et la rétention sont calculées sans intégrer d’ombre directionnelle. |
| Feuilles et pousses | Atlas 2 048², 16 cellules avec marge d’environ 22 px par côté. | Recto et verso en géométrie aux deux niveaux proches. Pousses découpées au LOD2. Épaisseur en R, rétention en G, sénescence locale en B. |
| Organes et organismes fixés | Atlas 1 536², cellules 512². | Pétiole et rameau, stipule, calice, pétale, fruit, deux maturités de propagule, biofilm et coquilles. |
| Mask Map HDRP | Cartes linéaires. | R métallicité à zéro, G occlusion locale, B masque de détail, A smoothness. |
| Couleur de sommet `Wind` | R flexion relative en hauteur, G ordre des branches, B phase, A flexion le long du limbe. | Les poids d’armature animent axes, charpentières et pousses. Le canal UV secondaire porte la rétention et l’exposition. |

Les cartes originales sont générées par NumPy et Blender. Les photographies servent à la revue botanique. Le laboratoire réemploie le matériau de sol du projet et le shader HDRP/Lit. [Registre des ressources](../../ASSET_REGISTER.md) · [Convention des Mask Maps HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)

## Reproduction

Choisir un dossier de staging neuf. Les commandes se lancent depuis la racine d’Evoria. Le modèle source se rouvre avec ses images empaquetées. Les points, rayons et relations des guides édités peuvent être reportés dans un nouveau JSON, puis les maillages et les capsules régénérés à partir de ce profil.

```powershell
$mangroveBlender = 'D:/Applications/Blender/blender.exe'
$mangroveWork = 'D:/EVORIA-Work/mangrove-reproduction'
$mangroveScript = 'Tools/Blender/Trees/produce_mangrove.py'
rtk proxy $mangroveBlender -b -t 6 --factory-startup --python-exit-code 1 --python $mangroveScript -- --blockout --output "$mangroveWork/blockout/Blockout.blend" --renders "$mangroveWork/blockout"
rtk proxy $mangroveBlender -b -t 6 --factory-startup --python-exit-code 1 --python $mangroveScript -- --assets "$mangroveWork/assets" --output "$mangroveWork/TREE_RED_MANGROVE_HERO_01.blend"
rtk proxy $mangroveBlender -b "$mangroveWork/TREE_RED_MANGROVE_HERO_01.blend" --python-exit-code 1 --python $mangroveScript -- --render-only --neutral --renders "$mangroveWork/neutral"
rtk proxy $mangroveBlender -b "$mangroveWork/TREE_RED_MANGROVE_HERO_01.blend" --python-exit-code 1 --python $mangroveScript -- --render-only --station mud --tide 0.38 --renders "$mangroveWork/tide" --views 05-hero 07-roots
rtk proxy $mangroveBlender -b "$mangroveWork/TREE_RED_MANGROVE_HERO_01.blend" --python-exit-code 1 --python $mangroveScript -- --bake-only --assets "$mangroveWork/bake" --output "$mangroveWork/MangroveCollar_Bake.blend"
```

Le mode `--profile-from-guides --output <nouveau.json>` lit les guides du fichier Blender ouvert. Le mode `--export-only --assets <nouveau-dossier>` exporte les maillages édités du fichier ouvert. Pour régénérer les données de pose et les capsules après déplacement des racines, reprendre la production avec le profil reporté.

Dans Unity, le menu **Evoria > Tree Laboratory > Import Red Mangrove Hero** importe les FBX et les cartes depuis `Assets/_Project/Environment/Trees/Rhizophoraceae/Rhizophora/mangle/`, crée les prefabs, vérifie l’instance dans une scène neuve et place le sujet dans `TreeLaboratory.unity`. Le prefab porte son propre ensemble de LOD, ses capsules et ses attaches. Le matériau du limbe utilise le profil `DP_MangroveLeaf` enregistré dans le Volume par défaut du projet. L’accessoire flottant possède son propre prefab.

Le poste de revue se rejoint avec **F12** depuis le laboratoire. **F11** alterne les trois hauteurs d’eau de 0,05, 0,38 et 0,75 m. Le plan d’eau du laboratoire matérialise le test de niveau. L’actif HDRP de Fondation a la simulation d’eau désactivée. La réponse du bois dépend du niveau transmis et du mouillage. Les paramètres `SetWind`, `SetSurfaceWetness`, `SetTideLevel`, `SetSalinityStress` et `SetPhenology` restent accessibles au futur système de monde.

```powershell
$mangroveUnity = Join-Path $env:ProgramFiles 'Unity/Hub/Editor/6000.6.2f1/Editor/Unity.exe'
$mangroveProject = (Get-Location).Path
$mangrovePlayer = Join-Path $mangroveProject '.evoria-work/mangrove/Windows/TreeLaboratory.exe'
rtk proxy $mangroveUnity -batchmode -nographics -quit -projectPath $mangroveProject -executeMethod Evoria.Editor.MangroveLibraryBuilder.Import -mangrove-audit "$mangroveWork/UnityImport.txt" -logFile "$mangroveWork/UnityImport.log"
rtk proxy $mangroveUnity -batchmode -nographics -quit -projectPath $mangroveProject -executeMethod Evoria.Trees.Editor.TreeLaboratoryBuilder.BuildPlayer -tree-lab-build-path $mangrovePlayer -logFile "$mangroveWork/Build.log"
rtk proxy $mangrovePlayer -batchmode -force-d3d12 -screen-width 2560 -screen-height 1440 -screen-fullscreen 0 -evoria-mangrove-lab "$mangroveWork/Player" -logFile "$mangroveWork/Player.log"
```

Ajouter `-evoria-tree-motion-only` au lancement du Player pour rejouer le recul automatique de contrôle des LOD. Pour le test de flexion et des appuis, lancer le même Player avec `-evoria-mangrove-wind-audit <dossier>` comme argument de diagnostic.
