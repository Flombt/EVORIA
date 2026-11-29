# TREE_OLIVE_HERO_01 · Revue de production

Production du 29 novembre 2026 sur Windows. Le sujet représente un olivier cultivé vétéran de station calcaire sèche. Blender 5.2.1 LTS, Python 3.13.13, NumPy et Cycles OptiX sur RTX 5070 Ti Laptop. Unity 6000.6.2f1 et HDRP 17.6.0 sont les versions de validation du projet. [Fiche botanique](../../art/trees/TREE_OLIVE_HERO_01.md) · [Catalogue](../../art/trees/catalog.json)

## Anatomie et contacts

| Mesure | Résultat |
|---|---|
| Hauteur au-dessus du pivot | 8,250 m |
| Envergure de la couronne | 11,106 × 9,749 m |
| Diamètre nominal | 1,40 m à 1,30 m |
| Emprise radiale approximative | 2,84 m |
| Creux sondé dans le maillage | À 1,02 m de hauteur, les premiers impacts depuis la face avant sont à Y = −0,599 m près du bord et Y = +0,173 m au milieu de la cavité, soit 0,771 m de retrait relatif. |
| Retour des racines sous la surface | Les sept extrémités passent sous les surfaces plane, inclinée et calcaire. Sur la pente d’essai, la marge terminale minimale est de 3 cm pour la bifurcation ouest. Les premières sections exposées demandent un contrôle si le terrain change. |

La graine 861029 détermine la ramification secondaire. Les guides manuels du fût, des veines, des huit charpentières et des sept racines restent éditables. Les jonctions principales sont fusionnées localement et la cavité soustraite dans le volume. Les UV axiales suivent les veines et restent périodiques. La dalle bois représente environ 0,86 m au pas nominal, soit environ 2 380 texels/m en 2K avant déformation des UV. Le détail 1K répété quatre fois couvre environ 0,215 m. Aux bifurcations, la densité et la direction peuvent varier avec le raccord de projection.

## Revue des images

Le blockout initial montrait des axes terminaux trop verticaux. L’écartement des secondaires, l’ajout de la charpentière arrière et l’abaissement de l’arc nord ont été vérifiés sur les mêmes poses. Le premier rendu texturé montrait une couronne trop clairsemée et un collet trop doux à 20 cm. Des pousses découpées soutiennent les parties hautes, les pousses de proximité conservent de vrais limbes et pétioles. L’écorce et le bois apparent partagent une couche de fins reliefs, avec des cartes de base distinctes.

Le deuxième passage a révélé deux problèmes en macro. Les faces adjacentes des limbes avaient des diagonales différentes et traversaient la faible épaisseur. Les diagonales concordent désormais et les cinq prototypes de l’étude ont une résolution de contour supérieure. L’écartement des pédicelles sépare les fruits d’un même nœud.

Comparé au chêne vétéran, le fût de l’olivier est beaucoup plus bas pour son diamètre, les veines sont torsadées et la feuille lancéolée donne un feuillage plus fin et plus ajouré. La comparaison visuelle utilise les vues naturelles Cycles du laboratoire de production. [Revue du chêne](TREE_OAK_HERO_01.md)

## Matériaux et environnement

- L’écorce et le cœur emploient des couleurs intrinsèques sRGB, des normales tangentes et une Mask Map linéaire. La métallisation est nulle. La carte Detail porte l’albédo désaturé en R, la normale Y en G, la smoothness en B et la normale X en A.
- Les limbes de proximité ont deux faces géométriques distinctes. Les limbes éloignés simplifiés sont double face. Les cartes de pousses utilisent un alpha clip à 0,40 et conservent sa couverture dans les mips. Le profil DP_OliveLeaf et la carte d’épaisseur règlent la transmission des limbes.
- Le vent déforme le fût supérieur, les charpentières, les pousses et les limbes avec une armature commune aux LOD. Les couleurs Wind portent l’ancrage en R, la flexibilité en G, la phase en B et le poids local en A. Le deuxième canal d’UV stocke la rétention d’eau et l’exposition au dépôt.
- La réponse locale accepte un vent en m/s et un mouillage de surface progressif. Les états de floraison et de fructification commandent leurs organes respectifs. Les données de dépôt peuvent être consommées par un futur profil neige. La lumière solaire, le contre-jour et le clair de lune sont fournis par HDRP et les réglages du laboratoire.

## Reproduction

Exécuter dans le dépôt. Choisir des sorties neuves pour préserver la source en cours de sculpture.

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$work = '.evoria-work/trees/olive/reproduction'
rtk proxy $blender -b --factory-startup --python-exit-code 1 --python Tools/Blender/Trees/produce_olive.py -- --stage "$work/stage" --output "$work/TREE_OLIVE_HERO_01.blend" --renders "$work/natural" --views 05-daylight 07-collet 08-hollow 11-bark-20cm 13-leaf-upper 14-leaf-lower 15-fruit 16-flower
rtk proxy $blender -b "$work/TREE_OLIVE_HERO_01.blend" --python-exit-code 1 --python Tools/Blender/Trees/audit_olive.py -- --output "$work/SourceAudit.json"
rtk proxy $blender -b "$work/TREE_OLIVE_HERO_01.blend" --python-exit-code 1 --python Tools/Blender/Trees/bake_collar.py -- --tree olive --size 1024 --output "$work/collar" --study "$work/OliveCollar_Bake.blend"
```

Les options --blockout et --neutral produisent les poses neutres. Les terrains Flat, Slope et Limestone se sélectionnent avec --station. Pour reprendre une sculpture éditée, ouvrir le fichier Blender et utiliser --export-only --stage vers un dossier neuf. Pour régénérer à partir des axes principaux modifiés, ouvrir ce même fichier et utiliser --guides-from-current avec une destination neuve. Les courbes sont lues dans le repère de la scène et la ramification fine est recalculée avec la graine du profil.

Dans Unity, l’outil **Evoria > Tree Laboratory > Import Veteran Olive** configure textures, matériaux, diffusion, prefab et station. Utiliser **Validate Veteran Olive** pour refaire les contrôles de l’import. Le prefab peut être déposé dans une scène HDRP du projet. Le menu d’import écrit les ressources sérialisées dans le répertoire d’espèce.
