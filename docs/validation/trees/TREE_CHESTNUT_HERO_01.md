# TREE_CHESTNUT_HERO_01 · rapport de production et de revue

29 novembre 2026. *Castanea sativa*, sujet adulte non greffé de lisière drainante. Le LOD0 du FBX monte à **24,85 m au-dessus du collet** et couvre **17,60 × 17,67 m**. Le diamètre nominal à 1,30 m est de **1,25 m**. La seed est `862508`. [Fiche botanique et planche](../../art/trees/TREE_CHESTNUT_HERO_01.md) · [Registre des arbres](../../art/trees/catalog.json)

## Modèle et revue Blender

Blender 5.2.1 LTS, Cycles sur OptiX, RTX 5070 Ti Laptop. Le fichier éditable contient le profil de génération, les guides du fût et des charpentes, le bois fusionné, la sculpture du relief, les niveaux de jeu, les données de vent et les études botaniques. Les 95 226 limbes proviennent de 10 721 pousses. Quatre morphologies associent dents, nervures et courbures. Les instances Geometry Nodes et les meshes de jeu utilisent les mêmes placements. Les matériaux de revue sont empaquetés.

- Le premier blockout montrait une flèche isolée. La seconde passe a relevé deux charpentes latérales, varié le départ des branches basses et allongé les branches secondaires. [Premier blockout](chestnut/blockout/04-before.png) · [Après correction](chestnut/blockout/04-three-quarter.png) · [Face](chestnut/blockout/01-front.png) · [Profil](chestnut/blockout/02-profile.png) · [Dos](chestnut/blockout/03-rear.png) · [Dessus](chestnut/blockout/06-top.png) · [Hauteur des yeux à 1,70 m](chestnut/blockout/05-eye-level.png)
- La première génération feuillue restait clairsemée et l’écorce se lisait trop uniformément. La deuxième pousse densifie les zones aux extrémités des axes, et les fissures ont été retravaillées avec une composante de micrograin filtrée. [Jour de trois quarts](chestnut/blender/04-three-quarter.png) · [Trois quarts neutre](chestnut/blender/neutral/04-three-quarter.png) · [Cime vue de dessus](chestnut/blender/neutral/06-top.png) · [Contre-plongée](chestnut/blender/05-eye-level.png) · [Fourches](chestnut/blender/neutral/08-branches.png)
- Le logement de la bogue ouverte présentait des traversées d’épines dans l’essai initial. La retouche a rétabli l’épaisseur des quatre valves, relevé la charnière commune et refait l’export du seul module. [Bogue ouverte et organes](chestnut/blender/neutral/12-fruit-and-catkin.png) · [Recto](chestnut/blender/neutral/10-leaf-face.png) · [Revers](chestnut/blender/neutral/11-leaf-reverse.png) · [Rameau](chestnut/blender/neutral/13-shoot-backlight.png)
- Les racines ont été revues dans les trois scènes de pose, avec adaptation des guides au support et pivot conservé. Le profil de pente testé applique une tendance proche de 19,5 % à distance du pied, avec une ondulation locale. [Sol plat](chestnut/blender/07-collet.png) · [Versant](chestnut/blender/Roots_Slope.png) · [Substrat bosselé](chestnut/blender/Roots_Stony.png) · [Écorce à 20 cm](chestnut/blender/09-bark-20cm.png)

Le châtaignier se distingue du chêne vétéran de référence par un fût plus élancé, des charpentes obliques, des limbes simples dentés et des bogues. Le chêne garde des masses plus continues aux extrémités, des lobes foliaires plus larges et une écorce plus variée en gros plan. Sur le châtaignier, la variation entre plaques reste insuffisante à 20 cm et des fibres se resserrent aux fourches du collet. Le revers de quelques limbes révèle des plis triangulés en lumière rasante. [Revue du chêne vétéran](TREE_OAK_HERO_01.md)

## Géométrie, UV et bakes

Les axes épais sont fusionnés par voxels de 29 mm et reprojetés sur les UV axiaux. Les petits axes gardent leur continuité et leur effilement de balayage. Les raccords reposent sur des sections organiques qui entrent dans leur support ligneux. Les volumes de collision comportent 462 triangles pour le fût et 868 pour les racines. Les bryophytes et les lichens totalisent 16 333 triangles avec leur propre visibilité.

| Niveau | Triangles avant import | Sommets Blender | Construction |
|---|---:|---:|---|
| LOD0 | 3 072 142 | 2 581 335 | Collet, fût, rameaux, limbes détaillés et pétioles visibles en bas de couronne |
| LOD1 | 1 028 032 | 921 428 | Bois et pousses simplifiés, sélection de limbes et surfaces courbes allégées |
| LOD2 | 436 384 | 407 328 | Groupes de limbes découpés, retrait de rameaux et écorce simplifiée |

Les FBX sont triangulés, en mètres, avec le haut Y et l’avant −Z. `SurfaceUV` est le canal PBR. `Environment` transporte la rétention locale en U et l’exposition supérieure en V. Les couleurs `Wind` encodent ancrage, souplesse de l’axe, phase et mouvement local des limbes. Les poids d’armature utilisent un groupe fixe, un axe de fût supérieur, les charpentes, les pousses et le mouvement secondaire des feuilles. Les audits Blender n’ont relevé aucun triangle dégénéré au seuil de 10⁻¹³ m². [Audit de géométrie](chestnut/MeshAudit.json) · [Audit de la bogue révisée](chestnut/PartAudit.json)

La dalle d’écorce adulte en 2K représente environ 0,90 × 1,86 m, soit 2 276 texels/m autour d’un axe et 1 101 texels/m en longueur nominale. Le taux varie avec le diamètre et la reprojection des jonctions. La texture des rameaux est en 512. L’atlas foliaire 2K réserve quatre cases, avec une densité longitudinale nominale d’environ 3 280 à 5 360 texels/m avant mipmaps. Au bord, la découpe reste alignée avec la géométrie. L’épaisseur est en R, une variation de réseau foliaire en G et une donnée de marge en B.

Le bake local Cycles passe de 178 976 faces sculptées à 28 159 triangles sur 20,77 m² de collet, à 1 024². La cage extrude de 48 mm, avec portée de 119 mm et marge de 12 px. Les îlots couvrent 11,60 % de l’image et la densité moyenne est de 76,5 texels/m. Les cartes contiennent normale tangentielle, occlusion, hauteur et courbure. Le déplacement mesuré va de −20,66 à +15,27 mm. Le matériau de jeu emploie la normale d’écorce répétable et le relief du mesh. Le bake et son receveur restent éditables dans `ChestnutCollar_Bake.blend`. [Audit du bake](chestnut/BakeAudit.json)

## Reproduction

Les commandes écrivent dans un dossier neuf. Les textures d’écorce réutilisent la carte CC0 `T_Oak_Bark_Height.png` comme source filtrée. L’atlas de couleur est en sRGB. Normales, Mask Map et Thickness sont en linéaire. La Mask Map combine métallicité dans R, occlusion dans G, masque de détail dans B et smoothness dans A. [Réglages HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$work = '.evoria-work/trees/chestnut/reproduction'
$source = 'ArtSource/Trees/Fagaceae/Castanea/sativa/TREE_CHESTNUT_HERO_01.blend'
& $blender -b --factory-startup --python-exit-code 1 --python Tools/Blender/Trees/produce_chestnut.py -- `
    --assets "$work/assets" --output "$work/TREE_CHESTNUT_HERO_01.blend" `
    --renders "$work/renders" --views 04-three-quarter 07-collet 10-leaf-face 12-fruit-and-catkin
& $blender -b $source --python-exit-code 1 --python Tools/Blender/Trees/produce_chestnut.py -- `
    --export-only --assets "$work/reexport"
& $blender -b $source --python-exit-code 1 --python Tools/Blender/Trees/bake_collar.py -- `
    --tree chestnut --size 1024 --output "$work/collar" --study "$work/ChestnutCollar_Bake.blend"
```

`--guide-blend` relit les guides de la station plane au moment d’une régénération dans un nouveau fichier. `--station Slope` et `--station Stony` repositionnent les guides racinaires pour les sols de test. `--refresh-part BurrOpen` relie la géométrie recalculée aux occurrences Blender du module et produit son FBX séparé. Pour des retouches directes de meshes, ouvrir la source éditée puis relancer `--export-only`.
