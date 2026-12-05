# Production du saule blanc

Cette recette documente le saule existant. Toute création ou reprise ordinaire suit le [standard Model First](../ASSET_PRODUCTION_STANDARD.md#model-first). Utiliser les étapes d’export et Unity lorsqu’elles sont demandées.

## Blender

Retrouver le modèle dans la [bibliothèque centrale](../../../ASSETS_3D_READY/Trees/TREE_WHITE_WILLOW_HERO_01.blend). Ouvrir le HERO dans Blender 5.2.1 LTS. Dans l’Outliner, `SOURCE_GUIDES` contient les axes éditables, `HIGH_POLY` le volume fusionné et la sculpture sur UV, `FOLIAGE_MODULES` les cinq limbes et un rameau réutilisable en Geometry Nodes, et `GAME_LOD` les trois sorties. L’éditeur de texte contient le profil et le graphe d’axes complets. Les caméras et éclairages de revue appartiennent à `REVIEW`.

Le fichier [willow_hero.json](../../../Tools/Blender/Trees/willow_hero.json) fixe la seed `510821`, les coordonnées en mètres, les rayons, les parents et le profil des feuilles. Le remeshing fusionne le fût, le collet, les sept racines et les charpentières avant la découpe de la fracture. Les textures s’alignent sur le fil des axes. Les rameaux fins gardent leurs attaches à leur arbre porteur. Les patches de mousse, lichens et biofilm se règlent sous `ROOT_MODULES`.

Relancer depuis la racine d’Evoria avec un dossier de sortie neuf. `--guides-from-blend` lit les modifications du fût, des charpentières et des racines dans une autre source. `--export-only` exporte les maillages et le rig du fichier ouvert, y compris les retouches faites directement sur les meshes.

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$work = '.evoria-work/white-willow/reproduction'
& $blender -b --factory-startup --python-exit-code 2 --python Tools/Blender/Trees/produce_willow.py -- --output "$work/TREE_WHITE_WILLOW_HERO_01.blend" --assets "$work/assets" --renders "$work/renders" --views 05-hero 07-roots 08-fracture 13-leaf-20cm 16-male-catkins
& $blender -b "$work/TREE_WHITE_WILLOW_HERO_01.blend" --python-exit-code 2 --python Tools/Blender/Trees/produce_willow.py -- --render-only --light neutral --renders "$work/neutral" --views 05-hero 09-bark 14-abaxial-20cm
& $blender -b "$work/TREE_WHITE_WILLOW_HERO_01.blend" --python-exit-code 2 --python Tools/Blender/Trees/bake_willow.py -- --output "$work/collar" --study "$work/WillowCollar_Bake.blend"
```

`--blockout` génère les axes sans matériaux de production. `--terrain flat` et `--terrain slope` affichent les coupes de contact. `--water-height` fixe le niveau du plan d’eau en mètres par rapport au collet. Les poses de détail à 20 et 50 cm utilisent un rameau du modèle et les chatons éditables.

## FBX et matériaux

Le FBX Y haut, avant −Z, échelle 1, transporte le maillage triangulé, 34 joints de vent, les ancres et les extrémités de capsules. `SurfaceUV` est le premier jeu d’UV. Le pas d’écorce de 0,82 m donne une densité nominale d’environ 2 500 texels/m pour la texture 2K. L’atlas foliaire 2K rassemble cinq paires adaxial/abaxial et six pousses. Chaque case de 512 px garde une bordure d’environ 14 px. Le matériau de rayonnement des feuilles combine transmission et albédo distincts sur les faces. Les pousses à distance utilisent un alpha clip de 0,42 et la conservation de couverture dans les mips.

| Donnée | Convention |
|---|---|
| Base Color | sRGB. Cartes originales du saule, sans ombre directionnelle peinte. |
| Normal | Espace tangent, signe OpenGL, tangentes MikkTSpace à l’import. |
| Mask | R métal à zéro, G AO, B masque de détail, A smoothness. |
| Thickness | R épaisseur pour HDRP/Lit, G humidification potentielle, B sénescence. |
| Wind | R ancrage lié à la hauteur, G flexion par ordre, B phase, A flexion locale des limbes. |
| Environment UV | U propension au mouillage, V exposition au dépôt sur surfaces ascendantes. |

[Texture et Mask Map HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html) · [Profil de diffusion HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/diffusion-profile-reference.html)

## Unity et conditions d’essai

Dans Unity `6000.6.2f1` avec HDRP `17.6.0`, le menu **Evoria › Tree Laboratory › Import White Willow** reconstruit les matériaux et le prefab à partir des trois FBX de la bibliothèque. Il ajoute `DP_WillowLeaf` aux profils de diffusion par défaut et du laboratoire. Le prefab conserve son origine au collet et s’instancie par glisser-déposer. Les prefabs de branche flottée, litière et chatons constituent des modules autonomes.

Ouvrir [TreeLaboratory.unity](../../../Assets/_Project/Scenes/TreeLaboratory.unity), sélectionner **White Willow Station** dans la hiérarchie et cadrer la station. Les touches F1 à F7 pilotent les éclairages déjà présents. F8 parcourt les saisons, F9 parcourt calme, brise et vent fort, F10 permute berge, pente et sol plat, F11 change le niveau du témoin d’eau. La berge se situe à l’arrière du chêne, décalée selon le repère métrique du laboratoire.

`WillowEnvironment.SetWind` reçoit une vitesse dans l’espace monde en m/s. `SetWetness` reçoit un facteur de 0 à 1 et fait évoluer couleur et brillance. `SetSeason` bascule les modules de feuillage, de chatons mâles et de bourgeons en fonction de l’état demandé. Le rig natif transmet une partie de la rotation des axes parents, avec une phase liée à la position de l’instance. Les capsules du collet et des racines restent fixes. Les UV d’environnement sont disponibles pour les prochains consommateurs météo. Le témoin d’eau se déplace indépendamment du matériau et de la saison. Le profil HDRP actif nous sert à vérifier le contact avec une surface d’eau visuelle.

[Valeurs et vérifications du HERO](../../validation/trees/TREE_WHITE_WILLOW_HERO_01.md)
