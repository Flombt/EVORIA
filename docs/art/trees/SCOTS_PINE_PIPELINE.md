# Production du pin sylvestre

Cette recette documente le pin sylvestre existant. Toute création ou reprise ordinaire suit le [standard Model First](../ASSET_PRODUCTION_STANDARD.md#model-first). Utiliser les étapes d’export et Unity lorsqu’elles sont demandées.

## Fichiers et retouches

- Ouvrir la [source éditable empaquetée](../../../ASSETS_3D_READY/Trees/TREE_SCOTS_PINE_HERO_01.blend). `SOURCE_GUIDES` contient les courbes éditables, leur parent anatomique, leur tangente, leur ordre et leur flexion. La coordonnée `radius` des points représente un rayon en mètres.
- `HIGH_POLY` réunit le bois sculpté et les cinq distributions de pousses en Geometry Nodes. `FOLIAGE_MODULES` expose les géométries et gaines à l’unité. `ROOT_MODULES` contient l’étude adaptée à la pente. `REVIEW` contient les stations, le repère de prises de vue et les éclairages.
- `GAME_LOD0` à `GAME_LOD2` et le rig sont sous `TREE_SCOTS_PINE_HERO_01`. L’export sélectionne cette collection et les accessoires individuels. Les caméras et le décor sont dans la collection de revue. [Modèle et prefab Unity](../../../Assets/_Project/Environment/Trees/Pinaceae/Pinus/sylvestris/)

Exécuter depuis la racine du dépôt avec Blender `5.2.1 LTS`. La génération du profil utilise NumPy fourni par Blender. Employer un dossier de sortie neuf pour chaque génération et conserver les retouches dans la source éditable.

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$scratch = Join-Path $env:LOCALAPPDATA 'Temp/evoria-scots-pine'
$candidate = Join-Path $scratch 'working-copy'
$generator = 'Tools/Blender/Trees/produce_scots_pine.py'
rtk proxy python Tools/Blender/Trees/fetch_scots_pine_scan.py (Join-Path $scratch 'scans')
rtk proxy $blender --background --factory-startup --python-exit-code 2 --python $generator -- production --scratch $scratch --output $candidate
rtk proxy $blender --background (Join-Path $candidate 'TREE_SCOTS_PINE_HERO_01.blend') --python-exit-code 2 --python $generator -- render --scratch $candidate --views 04-three-quarter 06-roots 13-needle-pairs
```

Ajouter `--guides <source.blend>` à la commande `production` pour reprendre les courbes `Guide_*` et leurs rayons. Pour réexporter les meshes retravaillés dans le fichier ouvert, lancer le mode `export` avec `--output <nouveau-dossier>`. Le profil de génération porte la seed `260429`, l’unité et les paramètres propres à cet individu. Les quatre JPEG de Poly Haven sont vérifiés par SHA-256 à la récupération. [Profil JSON](../../../Tools/Blender/Trees/scots_pine_hero.json) · [Scan CC0](https://polyhaven.com/a/pine_bark)

## Canaux et échelles

| Canal | Usage |
|---|---|
| `SurfaceUV` | Écorce suivant les axes. Bande du tronc de 1 536 × 4 096, environ 163 texels/m dans le sens vertical. Écorce des racines à 2 048 pour une période de 2 m. Les pousses utilisent des secteurs par cohorte. |
| `Environment` | `TEXCOORD1` dans Unity. U encode une rétention indicative. V croît sur les faces orientées vers le ciel et indique un potentiel de dépôt. |
| `Wind` | RGBA porte ancrage relatif, ordre, phase et réponse distale. Les poids relient les sommets au rig. Les enfants héritent de la flexion des axes porteurs. |
| HDRP `Mask` | Métal 0, AO, modulation du détail, smoothness. La normale OpenGL est importée en Normal Map. La couleur est sRGB. |
| `Detail` | R albédo gris, G normale Y, B smoothness, A normale X. Carte répétée pour les fibres fines de l’écorce. |
| Aiguilles | Géométrie ouverte au niveau de la gaine dans la source, paires simplifiées aux deux premiers LOD. Atlas de projections des paires et axes au LOD2, alpha clip et conservation de couverture dans les mipmaps. Épaisseur séparée pour la transmission. |

Le bake du collet se reproduit avec `bake_scots_pine.py`, depuis la source Blender ouverte et vers un dossier neuf. L’étude contient une surface de réception triangulée et un UV unique. Les surfaces jouables emploient les cartes axiales et de détail afin de partager le matériau sur le collet et les axes. Les cartes d’étude conservent la projection normale, AO, hauteur et courbure pour la retouche. [Canaux HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)

## Placer et inspecter dans Unity

Déposer le prefab `TREE_SCOTS_PINE_HERO_01` depuis `Prefabs` dans une scène HDRP, à l’altitude du terrain au collet. Les capsules suivent le fût et les trois racines principales. Pour une pente franche, éditer les guides des racines en conservant le pivot du fût. Neuf attaches de pose et d’étude sont documentées par leur nom dans le modèle, dont le pied, la racine de collision, la fourche, le perchoir et les attaches saisonnières. Les accessoires du dossier `Models/Accessories` réemploient les matériaux HDRP du pin.

Le composant `ScotsPineEnvironment` accepte le vent horizontal en m/s et un mouillage de 0 à 1. Les profils manuels couvrent l’état établi, les pousses de printemps, le repos hivernal persistant et le stress sur la haute couronne. Le dépôt de neige relève d’un futur consommateur de `Environment`. Le laboratoire règle la lumière et le mouillage pour les prises de vue. Le profil de diffusion est enregistré au niveau du projet HDRP pour les placements dans une scène neuve.

`Evoria > Tree Laboratory > Import Scots Pine` régénère l’import, les assignations et la station. `Validate Scots Pine` contrôle le pivot, la conversion du repère métrique, les canaux des meshes, les colliders et l’instanciation. L’exécution CLI correspond à `Evoria.Trees.Editor.ScotsPineLibraryBuilder.Import`. Pour compiler le Player Windows du laboratoire, employer `Evoria.Trees.Editor.TreeLaboratoryBuilder.BuildPlayer`. Lancer le Player avec `-force-d3d12 -evoria-scots-pine-lab <dossier>` et, au besoin, `-evoria-pine-check-wind`, `-evoria-tree-captures-only` ou `-evoria-tree-motion-only`. [Protocole du laboratoire](PIPELINE.md#build-de-vérification-et-mesures) · [Rapport du pin](../../validation/trees/TREE_SCOTS_PINE_HERO_01.md)
