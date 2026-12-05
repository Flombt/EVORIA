# Production du hêtre commun

Cette recette documente la production historique du hêtre. Pour une reprise courante, appliquer le [standard Model First](../ASSET_PRODUCTION_STANDARD.md#model-first) à la source. Les étapes d’export et Unity sont prévues pour les demandes correspondantes.

## Retoucher et réexporter

Ouvrir le [fichier Blender](../../../ASSETS_3D_READY/Trees/TREE_BEECH_HERO_01.blend) dans Blender 5.2.1. Les quatre collections `Beech LOD` forment les niveaux de jeu. `High definition wood` contient la coque fusionnée et la sculpture subdivisée avec déplacement. Activer `Editable axis guides` pour retoucher les courbes du tronc, des charpentières et des racines. Maintenir les points de départ dans le bois parent. Réexporter directement depuis le fichier édité pour conserver les retouches de maillage et de matériaux.

Les scènes `Fagus Botanical Studies`, `Fagus Shoot Studies` et `Fagus Reproductive Structures` donnent accès aux huit limbes de 6 à 8,7 cm, aux huit pousses alternes et aux six structures florales ou fruitières. Elles contiennent des objets réutilisables marqués comme assets. Le second FBX expose ces pièces dans Unity. Les cinq modules de collet sont dans `Root stations`. Le module préparatoire de cavité possède un booléen modifiable et un matériau de bois interne dans `Future cavity trunk module`. Les ancres sont conservées à l’import.

Depuis la racine du dépôt, choisir un nouvel emplacement de sortie. Le résidu chromatique de la photographie CC0 est requis pour reproduire la carte livrée. Le reste des cartes est calculé avec des paramètres déterministes.

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$work = '.evoria-work/trees/beech/reproduction'
$referenceDir = "$work/reference"
New-Item -ItemType Directory -Force $referenceDir | Out-Null
Invoke-WebRequest 'https://upload.wikimedia.org/wikipedia/commons/2/2a/20140212Fagus_sylvatica6.jpg' `
  -UserAgent 'Evoria botanical asset reproduction' -OutFile "$referenceDir/FagusBark.jpg"
Get-FileHash "$referenceDir/FagusBark.jpg" -Algorithm SHA256
rtk proxy $blender -b -t 12 --factory-startup --python-exit-code 1 `
  --python Tools/Blender/Trees/produce_beech.py -- `
  --reference "$referenceDir/FagusBark.jpg" --output "$work/TREE_BEECH_HERO_01.blend" `
  --assets "$work/export" --renders "$work/natural" --width 1700 --height 1660 --samples 48
```

Le JPEG doit donner le SHA-256 `4f9737ccacea72e304d447894864684c7b7f471c85850d54b257b290502dd845`. `--station` accepte `main`, `shallow`, `slope`, `erosion` ou `rock`. `--blockout` produit le tronc et les charpentières sans surface finale. `--render-only --neutral` utilise les poses existantes avec une lumière neutre. Ajouter `--bark-color-size 2048` pour inspecter cette limite sur la couleur sans enregistrer le fichier source. `--export-only` relit le fichier Blender courant et écrit les deux FBX et l’audit dans un dossier neuf. `--audit-source <chemin>` réévalue la sculpture et sonde la paroi interne du module de cavité.

Pour réutiliser des axes retouchés, ouvrir la copie de travail enregistrée et produire un nouveau profil. Passer ensuite `--profile "$work/edited-profile.json"` à `produce_beech.py` avec une destination neuve. Les racines du profil se retouchent sur la station `main`. Les autres stations réappliquent leurs réglages au réseau de base.

```powershell
rtk proxy $blender -b "$work/TREE_BEECH_HERO_01.blend" --python-exit-code 1 `
  --python Tools/Blender/Trees/record_beech_guides.py -- --output "$work/edited-profile.json"
```

La vérification sous Blender a comparé les 26 courbes primaires au profil empaqueté. Un déplacement de 35 cm et un rayon augmenté de 12 mm sur une extrémité de charpentière, ainsi qu’un abaissement de 20 cm sur une racine, sont passés du guide au nouveau blockout.

## Surfaces, vent et saisons

| Canal | Utilisation |
|---|---|
| `SurfaceUV` | Écorce à période nominale de 1,28 m projetée selon les axes. Seize cases pour les limbes et les pousses. |
| `Environment` | U porte la rétention d’eau locale. V porte le potentiel de dépôt sur les faces orientées vers le ciel. |
| `Wind` | RGBA encode l’ancrage, l’ordre de branche, la phase et la réponse distale. Le rig Unity exploite les poids dérivés de ces champs. Le collet et les collisions restent fixes. |
| HDRP `Mask` | Métal à zéro en R, occlusion en G, modulation du détail en B et smoothness en A. La carte de détail linéaire fournit le relief fin. |
| Épaisseur et alpha | Épaisseur mono pour la transmission HDRP des limbes et des pousses. Squelettes de nervures plus épais. Découpe des pousses à 0,44 avec conservation de la couverture. |
| Écorce et climat | Couleur 4K, normale 2K, détail 1K, masque de film d’eau 2K. Les cartes sources contiennent le déplacement 4K et les champs de colonisation, poussière et ruissellement. |

Le prefab consomme `SetWind(Vector3)` en m/s dans le repère monde et `SetSurfaceWetness(float)` de 0 à 1. Les scènes ou un futur système météo peuvent piloter ces entrées. Le composant conserve la phase de chaque arbre à partir de sa position et de son déphasage d’instance. Le mouillage assombrit progressivement l’écorce et les feuilles. Le masque de film règle l’étendue locale du reflet sur le bois. `SetSeason` sélectionne le feuillage et les accessoires. `SetMarcescence` active les pousses sèches d’une branche en dormance. Le paramètre neige reprend l’état hivernal. Les UV restent disponibles pour les futurs dépôts de neige et de givre. [Canaux HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)

## Bake du collet

Cycles a transféré les normales tangentes, l’occlusion, la hauteur et la courbure depuis 129 852 faces du haut maillage vers 10 051 triangles extraits du LOD0. L’atlas de 1 024 × 1 024 couvre 27,46 m² à environ 100 texels par mètre en moyenne. Le déplacement sculpté va de −2,59 à +1,99 mm. Les UV `BakeUV` de l’étude utilisent une cage de 38 mm, une portée de 100 mm et une marge de 12 pixels. La carte de hauteur code une plage totale de 10 mm autour de 0,5. Le matériau HDRP du prefab échantillonne ses cartes répétables sur `SurfaceUV`. [Étude Blender](../../../ArtSource/Trees/Fagaceae/Fagus/sylvatica/BeechCollar_Bake.blend) · [Cartes du bake](../../../ArtSource/Textures/Trees/Fagaceae/Fagus/sylvatica/CollarBake) · [Audit](../../validation/trees/beech/CollarBakeAudit.json)

```powershell
rtk proxy $blender -b 'ASSETS_3D_READY/Trees/TREE_BEECH_HERO_01.blend' -t 6 --python-exit-code 1 `
  --python Tools/Blender/Trees/bake_collar.py -- --tree beech `
  --output "$work/collar" --study "$work/BeechCollar_Bake.blend"
```

## Placer dans Unity

Glisser le prefab `TREE_BEECH_HERO_01` du dossier `Assets/_Project/Environment/Trees/Fagaceae/Fagus/sylvatica/` vers la scène. Placer le pivot au niveau du sol, puis vérifier les extrémités des racines sur la pente réelle. Les accessoires saisonniers et les microhabitats peuvent être réglés sur un prefab dérivé. Le projet Evoria charge `DP_BeechLeaf` dans le Volume HDRP par défaut pour la transmission. Dans un autre projet HDRP, enregistrer ce profil dans la liste des profils de diffusion du Volume par défaut ou dans un Volume pertinent. [Diffusion Profile List HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Override-Diffusion-Profile.html)

Pour le placement de référence, garder 23 à 26 m entre deux sujets adultes libres, puis vérifier les houppiers et les racines selon leur rotation. Réserver un rayon d’environ 11 à 12 m pour la canopée et 4 m pour les principales racines. Utiliser de faibles variations d’échelle, entre 0,90 et 1,07 pour une même morphologie. Préférer un sol drainant de lisière ou de vallon abrité. Pour un talus, ajuster la station ou la hauteur locale du terrain et vérifier la collision à pied depuis le côté descendant.

### Ancrage sur quatre surfaces

Le contrôle Blender relit les axes de la source livrée. Pour chaque extrémité, il soustrait la cote du centre et le rayon local à la hauteur du sol échantillonnée au même point. Les huit extrémités passent sous le niveau du sol dans les quatre configurations, avec un pivot à zéro.

| Sol de contrôle | Station et surface | Profondeur sous le sol aux extrémités |
|---|---|---:|
| Plan | `main`, hauteur nulle | 0,36 à 0,70 m |
| Talus irrégulier | `slope`, pentes de +9 % en X et −3,5 % en Y, ondulation de 3,5 cm | 0,38 à 0,70 m |
| Substrat rocheux | `rock`, relief arrondi à la position et au rayon du profil | 0,41 à 0,76 m |
| Humus profond | `main`, remontée progressive de 18 cm hors collet | 0,54 à 0,88 m |

L’essai de sol profond réduit les échantillons dont le bord supérieur dépasse de terre au-delà de 0,85 m du pivot, de 153 à 107. Ces mesures portent sur les axes et les profils de sol. Dans une scène de jeu, inspecter les contacts sur la surface finale et vérifier la collision. Le Player a confirmé un impact sur le tronc, la racine et le sol du laboratoire.

Le menu `Evoria > Tree Laboratory > Import European Beech` met à jour le prefab généré et ajoute l’instance au laboratoire. F1 à F7 parcourent jour, aube, contre-jour, couvert, mouillé, nuit et crépuscule. Rebâtir avec la [commande de laboratoire](PIPELINE.md#build-de-vérification-et-mesures) et remplacer le sélecteur de lancement du Player par `-evoria-beech-lab <dossier>`. `-evoria-beech-captures-only` et `-evoria-beech-measure-only` sélectionnent des passes séparées. `-evoria-beech-present` lance les mesures avec la caméra de jeu sur l’écran du Player. L’audit d’import accepte `-beech-audit <chemin>`.
