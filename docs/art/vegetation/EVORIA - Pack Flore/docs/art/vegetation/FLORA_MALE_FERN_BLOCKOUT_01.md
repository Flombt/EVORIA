# Fougère mâle d’EVORIA

**FLORA_MALE_FERN_BLOCKOUT_01 · *Dryopteris filix-mas* (L.) Schott · 29 novembre 2026**

- [Source Blender](../../../ArtSource/Vegetation/Ferns/Dryopteris/filix-mas/FLORA_MALE_FERN_BLOCKOUT_01.blend)
- [Planche botanique et vues de contrôle](FLORA_MALE_FERN_BLOCKOUT_01_Planche.pdf)
- [Générateur du blockout](../../../Tools/Blender/Vegetation/build_male_fern_blockout.py)

## Références et décisions de forme

La couronne a un rhizome dressé et bas, des départs de frondes rapprochés et des stipes écailleux à la base. Le limbe se resserre aux deux extrémités, dont la base près du stipe. Flora Helvetica donne 30 à 120 cm par fronde et 20 à 35 paires de pennes. Les pennes portent des subdivisions arrondies à denture fine. Les sores sont placés au revers le long des nervures des pinnules. Les indusies sont réniformes. Les portraits de Suisse et les flores comparatives décrivent des populations distinctes. [Info Flora / Flora Helvetica](https://www.infoflora.ch/fr/flore/dryopteris-filix-mas.html) · [Burke Herbarium / Flora of North America](https://burkeherbarium.org/imagecollection/taxon.php?Taxon=Dryopteris+filix-mas) · [Biota of New Zealand](https://biotanz.landcareresearch.co.nz/scientific-names/c1a98fe3-b258-4e94-b639-483be311858a)

La variante représente un adulte estival. Les longueurs choisies, le nombre de frondes fertiles, l’étagement de la couronne et les valeurs de matière sont des choix de production. Le rhizome visible situe l’attache au sol. Les pennes sont des surfaces continues avec incisions, rachis ramifié et nervation de lecture. La fronde de contrôle reste dans sa pose réelle. La couleur des sores et de leur indusie sert à les distinguer en macro. Elle devra être recalée sur un témoin au stade de maturité retenu.

### Images externes conservées dans la planche

| Observation | Auteur et date | Droits de reproduction |
|---|---|---|
| Couronne de sous-bois, Autriche | Christian Berg, 15 mai 2020 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Fichier et observation](https://commons.wikimedia.org/wiki/File:Dryopteris_filix-mas_ssp._filix-mas.jpg) |
| Revers fertile, Arolla en Suisse | MurielBendel, 3 juillet 2015 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [Fichier](https://commons.wikimedia.org/wiki/File:Dryopteris_filix-mas_Sori.JPG) |
| Fronde en contre-jour | Hans Bernhard (Schnobby), 2007 | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) · [Fichier](https://commons.wikimedia.org/wiki/File:Fern_(Dryopteris_filix-mas).jpg) |
| Rhizome, stipes, sores et indusie, *Nordens Flora* | Carl Axel Magnus Lindman, édition datée de 1917 à 1926 | [Domaine public selon la notice](https://creativecommons.org/publicdomain/mark/1.0/) · [Fichier](https://commons.wikimedia.org/wiki/File:Dryopteris_filix_mas_nf.jpg) |

Les notices ont été consultées le 29 novembre 2026. Les sources sont présentées par mise à l’échelle dans la planche. Les images restent sous leurs licences respectives. Les vues Blender proviennent du blockout Evoria.

## Contrôles exécutés dans Blender 5.2.1 LTS

| Essai | Résultat |
|---|---|
| FL-01, couronne adulte | 13 frondes. Hauteur maximale de 0,613 m au-dessus de Z=0 et emprise de 1,480 × 1,363 m. Les axes mesurent de 62 à 98 cm. 22 à 28 paires de pennes par fronde |
| FL-01, ancrages et silhouette | 13 pivots au départ des stipes, dans l’emprise du rhizome. Vue zénithale et vue de trois quarts examinées. Contrôle de la réduction des premières et dernières pennes par rapport aux plus longues |
| FL-02, recto et verso | Les deux caméras orthographiques couvrent la même largeur de 0,936 m. Les deux scènes partagent les mêmes objets et maillages pour `Frond_02` |
| FL-02, attache des organes fertiles | 4 frondes fertiles et 6 402 sores. Pour chaque sore, une sonde à 0,33 mm a été vérifiée côté revers sur le triangle porteur. Le plan macro a un champ de 43 mm |
| Réouverture de la source | Deux scènes, unité métrique 1 m, pivot général à l’origine, 938 120 triangles d’étude, UV actifs sur les meshes, aucune face de surface nulle et aucune bibliothèque Blender liée |

Le contrôle est au stade blockout. Les UV sont des coordonnées locales d’organes. L’optimisation, les bakes, les textures finales et la validation Unity restent au stade de production de l’asset.

## Vues rendues

- [Couronne en trois quarts](media/FLORA_MALE_FERN_BLOCKOUT_01/01-crown.png)
- [Couronne vue de dessus](media/FLORA_MALE_FERN_BLOCKOUT_01/02-crown-top.png)
- [Recto de la fronde de contrôle](media/FLORA_MALE_FERN_BLOCKOUT_01/03-frond-top.png)
- [Dessous de la même fronde](media/FLORA_MALE_FERN_BLOCKOUT_01/04-frond-underside.png)
- [Sores en macro](media/FLORA_MALE_FERN_BLOCKOUT_01/05-sori-macro.png)
- [Relevé des mesures](media/FLORA_MALE_FERN_BLOCKOUT_01/metrics.json)

## Inspection et reproduction

La scène `Adult Crown` propose les caméras `Crown_Three_Quarter` et `Crown_Zenith`. Dans `Frond 02 - Recto Verso`, utiliser `Frond_02_Adaxial`, `Frond_02_Abaxial` et `Frond_02_Sori_Macro`. Les organes sont groupés par fronde avec un pivot au pied du stipe. Le plan de studio est dans la collection des caméras et lumières, à côté de la collection de plante.

Pour régénérer l’étude et les cinq vues depuis la racine du dossier de partage, utiliser un dossier de sortie de travail. La seed du modèle est `721049`.

```powershell
blender --background --factory-startup --python-exit-code 1 --python Tools/Blender/Vegetation/build_male_fern_blockout.py -- --output Sorties/fougere-male-rejeu --render
```
