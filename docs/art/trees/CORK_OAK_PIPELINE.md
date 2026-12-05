# Pipeline du chêne-liège

Cette recette documente le chêne-liège existant. Toute création ou reprise ordinaire suit le [standard Model First](../ASSET_PRODUCTION_STANDARD.md#model-first). Utiliser les étapes d’export et Unity lorsqu’elles sont demandées.

Le [profil](../../../Tools/Blender/Trees/cork_oak_hero.json) contient la seed 410927, les points de contrôle du fût, des charpentières et des racines en mètres et les seuils LOD. Dans le fichier Blender, `SOURCE_GUIDES` rassemble les guides Bézier, avec rayon, parent, ordre, âge apparent, tangente et flexion. Reporter dans le profil les retouches d’axes à retrouver à la génération. Les modifications directes des meshes se conservent à l’export.

`HIGH_POLY` contient la coque axiale et le solide fusionné à 13 mm. Une copie décimée garde le raccord du collet dans chaque LOD. `FOLIAGE_MODULES` contient cinq limbes recto verso. Le groupe Geometry Nodes du rameau fructifère utilise `LeafIndex`, `BladeEuler` et `BladeLength`. Les meshes exportés sont dans `LOD0` à `LOD2`. Les organes isolés résident dans `ACCESSORIES`. Les caméras, le sol et la litière résident dans `REVIEW`.

## Génération, rendu et bake

Ouvrir les sources avec Blender 5.2.1. Les textures sont empaquetées. Depuis le dépôt, utiliser des chemins de sortie neufs.

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$script = 'Tools/Blender/Trees/produce_cork_oak.py'
$work = '.evoria-work/trees/cork-oak/reproduction'
rtk proxy $blender -b --factory-startup --python-exit-code 1 --python $script -- `
  --output "$work/TREE_CORK_OAK_HERO_01.blend" --assets "$work/Assets" `
  --renders "$work/Blender" --views 05-portrait 07-collet 08-cork-50cm 12-foliage-recto
```

Ajouter `--render-only` après ouverture du fichier. Les options `--neutral`, `--wet`, `--station plane|slope|rocky` et `--lod 0|1|2` rejouent les poses. Les états sec et humide se comparent sous la même lumière. `--export-only --assets <dossier neuf>` reprend les meshes évalués du fichier et écrit un audit par mesh.

Le liège utilise une dalle de 1,40 m en longueur, échantillonnée par la géométrie et la normale. Les faces gardent des coordonnées axiales après fusion. Le bake du collet transfère la normale tangente et l’occlusion du haut maillage vers une copie à UV uniques. Le matériau runtime utilise la dalle axiale et le relief réel. L’étude à UV uniques reste disponible pour les retouches.

```powershell
rtk proxy $blender -b "$work/TREE_CORK_OAK_HERO_01.blend" --python-exit-code 1 `
  --python Tools/Blender/Trees/bake_cork_oak_collar.py -- `
  --output "$work/CollarBake" --study "$work/CorkOakCollar_Bake.blend" --size 1024
```

## HDRP et laboratoire

FBX triangulé, échelle 1, avant `-Z` et haut `Y`. `UnitReference_1m` sert à vérifier les axes. Le menu **Evoria → Tree Laboratory → Import Cork Oak** reconstruit les matériaux, les prefabs et la station. **Validate Cork Oak** vérifie les canaux et le placement en scène vide.

- Base Color en sRGB et données en linéaire. La Mask Map porte métallicité nulle en R, occlusion en G, masque de surface en B et smoothness en A. L’atlas foliaire conserve la couverture alpha des pousses à 0,42. `DP_CorkOakLeaf` est enregistré dans le Volume par défaut du projet et celui du laboratoire. [Conventions HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)
- `Wind` exporte ancrage R, flexion G, phase B et flexion locale A. `SurfaceState` dans UV1 indique l’exposition au dépôt en X et la rétention en Y. Le rig garde le collet et les colliders fixes. Les pousses héritent des mouvements des charpentières. Les attaches en couronne suivent leur branche.
- `CorkOakEnvironment.SetWind` reçoit un vecteur monde en m/s. `SetClimate` reçoit humidité de surface et stress hydrique normalisés. L’atlas foliaire conserve épaisseur R, affinité au mouillage G et renouvellement B. Les deux derniers canaux et le dépôt de neige sont disponibles pour une future intégration. Le module de chatons peut être posé séparément au printemps.
- Deux colliders couvrent le tronc et les racines. Les extrémités de racines plongent sous le pivot. Sur un talus marqué, vérifier les contacts avant le placement en série.

Dans [TreeLaboratory](../../../Assets/_Project/Scenes/TreeLaboratory.unity), **F12** place le rig près du sujet et **F5** montre le mouillage. Pour les mesures isolées, appeler la méthode `Evoria.Trees.Editor.CorkOakLibraryBuilder.BuildPlayer` de l’éditeur exact avec `-cork-oak-build-path <Player.exe>`. Elle construit une copie temporaire du laboratoire avec le sol, l’éclairage, la caméra et le chêne-liège. La procédure de lancement suit le [protocole de référence](PIPELINE.md#build-de-vérification-et-mesures), avec les arguments suivants.

```text
-evoria-cork-oak-lab <dossier de sortie> -evoria-cork-oak-check-wind
```

`-evoria-tree-motion-only` rejoue l’aller-retour avec LOD automatiques. `-evoria-tree-captures-only` réserve la session aux captures et au vent si demandé. Le [rapport](../../validation/trees/TREE_CORK_OAK_HERO_01.md) consigne les résultats.
