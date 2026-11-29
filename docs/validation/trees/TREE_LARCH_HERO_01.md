# TREE_LARCH_HERO_01 · Revue du mélèze d’Europe

Vérifications du 29 novembre 2026 sur Windows. Profil `larch_hero.json` v1, seed `412029`. [Fiche botanique et références](../../art/trees/TREE_LARCH_HERO_01.md)

## Source et géométrie Blender

Blender `5.2.1 LTS`, Cycles et NumPy embarqué. La source empaquette ses textures et conserve les courbes des racines, du fût et des charpentières, le bois haute définition, les trois LOD, quatre modules de rameaux avec aiguilles, les accessoires, les attaches et les caméras de revue.

L’envergure mesurée dans Blender est de 11,222 × 10,325 m. Le point culminant est à 29,000 m et le rayon de racines visibles atteint 2,58 m sur l’éprouvette en pente. Le sujet comporte 91 charpentières et 13 443 pousses générées. Le contour du collet fusionné rejoint l’axe supérieur à 2,42 m. Le LOD0 conserve les 44 129 aiguilles de 170 pousses en géométrie. Les textures alpha des pousses plus hautes utilisent des projections de ces mêmes structures. Le bois des pousses reste visible en hiver.

| Niveau | Triangles | Représentation |
|---|---:|---|
| LOD0 | 2 141 030 | Collet détaillé, rameaux, cônes, aiguilles de proximité à section carénée et pousses projetées |
| LOD1 | 467 588 | Collet maillé allégé, branches, pousses ligneuses choisies et cartes de feuillage |
| LOD2 | 136 166 | Charpente simplifiée et projections de feuillage espacées |

La géométrie facultative des microhabitats ajoute 1 880 triangles et possède son propre seuil de visibilité. L’audit a trouvé zéro triangle sous le seuil de `10⁻¹² m²`. Le réexport depuis la source rouverte a donné le même audit. [Audit géométrique](larch/MeshAudit.json)

## Surfaces et baking

L’écorce repose sur une dalle de 0,72 × 1,12 m et mesure 2 048 × 2 048 px, soit une densité nominale de 2 844 × 1 829 texels/m avant déformation UV. Le recadrage de la photo de MONGO élimine l’arrière-plan. Le raccord périodique et la soustraction du gradient de luminance réduisent l’éclairage capturé. La couleur conserve la variation de réflectance et les teintes de fissures. Le relief de la photo reste une reconstruction de surface à partir d’une prise de vue.

`SurfaceUV` suit les axes ligneux. Sa densité varie avec l’affinement des branches et les jonctions. L’atlas d’aiguilles 2 048 × 1 024 comporte une zone opaque pour la géométrie et huit projections découpées. Le canal U représente la longueur des aiguilles individuelles et V les faces et bandes claires. L’épaisseur est portée par une carte linéaire. La Mask Map HDRP encode métallicité nulle, AO, masque de détail et smoothness dans RGBA. [Convention des cartes HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)

Le bake du collet compare la source à 9 mm et le receveur LOD0 à 16 mm. Le transfert sélection-vers-actif Cycles utilise `BakeUV`, une cage de 24 mm, une portée de 68 mm et un padding de 12 px à 1 024 × 1 024. L’atlas couvre 22,0 % de l’image, soit 148 texels/m en moyenne sur 10,58 m². L’écart signé du haut maillage à la surface de jeu va de −12,0 à +9,7 mm. La normale tangente, l’AO, l’écart de hauteur et la courbure sont fournis avec l’étude éditable. Le matériau de jeu s’appuie sur le relief géométrique du LOD0 et les cartes répétables. [Audit du bake](larch/BakeAudit.json)

## Revue visuelle Blender

Le premier blockout montrait des crochets trop réguliers sur les charpentières. La variation de l’angle de départ et de la retombée a modifié le profil. La première passe PBR montrait des plaques répétitives et une couronne estivale trop dégarnie. Les rendus suivants comparent le relief dérivé de la photographie et la couverture renforcée des pousses. [Planche avant/après](larch/larch-before-after.jpg)

- [Blockout de face](larch/blockout/01-front.png), [profil](larch/blockout/02-profile.png), [dos](larch/blockout/03-rear.png), [dessus](larch/blockout/12-top.png) et [vue à 1,70 m](larch/blockout/05-canopy.png).
- [Portrait en lumière directionnelle](larch/blender/04-hero.png), [collet](larch/blender/06-collar.png), [écorce en macro](larch/blender/07-bark.png), [aiguilles et rameaux longs](larch/blender/08-needles.png) et [cônes](larch/blender/10-cones.png).
- [Face en lumière neutre](larch/neutral/01-front.png), [dessous du rameau](larch/neutral/09-underside.png), [tronc à 10 m](larch/neutral/13-ten-metres.png), [ensemble à 30 m](larch/neutral/14-thirty-metres.png) et [couronne d’hiver](larch/neutral/11-winter.png).

## Données d’environnement

Le squelette FBX anime une articulation de couronne et deux articulations par charpentière. L’influence du fût augmente au-dessus de 2,8 m. Les branches héritent de la couronne et les rameaux héritent de leur propre charpentière. Les couleurs linéaires `Wind` transportent le poids du fût en R, la souplesse en G, la phase en B et le poids local en A. Le projet utilise les poids du squelette importé pour l’animation courante.

Le prefab expose `SetWind(Vector3)` en m/s dans le repère du monde, `SetSurfaceWetness(float)` entre 0 et 1 et `SetSeason(LarchSeason)`. Le laboratoire permet de rejouer les états manuellement. Le mouillage fait évoluer la teinte et la brillance. Les états été, printemps et automne modifient la teinte et l’hiver masque le feuillage à chaque LOD. Le cône printanier a son propre objet. Le test de nuit utilise l’éclairage du laboratoire.

## Reproduction

Depuis la racine d’Evoria, avec des chemins de travail neufs. Le fichier photo du registre est lu automatiquement depuis `ArtSource/Textures/Trees/Larch`. Les exports se font depuis la source Blender, hors du dossier d’import Unity.

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$source = 'ArtSource/Trees/Pinaceae/Larix/decidua/TREE_LARCH_HERO_01.blend'
$work = '.evoria-work/trees/larch/reproduction'
& $blender -b --factory-startup --python-exit-code 1 --python Tools/Blender/Trees/produce_larch.py -- --blockout --output "$work/blockout"
& $blender -b --factory-startup --python-exit-code 1 --python Tools/Blender/Trees/produce_larch.py -- --output "$work/production" --views 04-hero 06-collar 07-bark 08-needles 10-cones
& $blender -b $source --python-exit-code 1 --python Tools/Blender/Trees/produce_larch.py -- --export-only --output "$work/reexport"
& $blender -b $source --python-exit-code 1 --python Tools/Blender/Trees/bake_collar.py -- --tree larch --output "$work/bake" --study "$work/LarchCollar_Bake.blend"
```

Pour ouvrir les captures de la station, charger `TreeLaboratory.unity` et lancer Play. `L` place le rig au départ du mélèze. `J` change de saison, `K` alterne vent nul, faible et fort et `H` change de terrain. `F1` à `F7` conservent les éclairages du laboratoire. Le menu **Evoria → Tree Laboratory → Import European Larch** associe les cartes, reconstruit le prefab et actualise la station. Le Player de vérification utilise la scène du laboratoire et l’argument `-evoria-larch-lab <dossier>`. [Build du laboratoire](../../art/trees/PIPELINE.md#build-de-vérification-et-mesures)
