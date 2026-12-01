# Framboisier sauvage

*Rubus idaeus* L. · Rosaceae · **flora-rubus-idaeus** · Révision 01 · 1er décembre 2026

[Planche A3](Planche_Framboisier_sauvage.pdf) · [Source Blender](FLORA_RUBUS_IDAEUS_BLOCKOUT_01.blend) · [Dossier photo et crédits](Références%20photo/Sources.md) · [Fiche du catalogue EVORIA](../../../EVORIA%20-%20Pack%20Flore/.agents/skills/evoria-advanced-forest-flora-engineering/references/species/04-shrubs/flora-rubus-idaeus.md)

## Traits vérifiés

### Identité, stade et échelle documentés

GBIF donne *Rubus idaeus* L. comme nom accepté au rang espèce dans les Rosaceae. Le portrait suisse donne **50 à 150 cm** de hauteur, des aiguillons du turion d’environ **2 mm**, des pétales d’environ **5 mm** et un fruit mûr d’environ **10 mm** de diamètre. **Mai à juillet** est la période de floraison du portrait suisse. La planche relève le stade, la date et la présence de mire de chaque témoin. [GBIF 2993094](https://api.gbif.org/v1/species/2993094) · [Info Flora / Flora Helvetica 2018](https://www.infoflora.ch/fr/flore/rubus-idaeus.html)

### Âge des cannes

Le système racinaire est pérenne. Dans le cycle sauvage décrit, les turions de la première année portent les feuilles et de petits aiguillons superficiels rougeâtres. Les ramilles latérales des cannes de deuxième année fleurissent puis fructifient. Les photos de Frankenfels et de Hesse montrent les stades reproducteurs. La photo légendée de Strik montre les deux générations sur un témoin cultivé. [Info Flora](https://www.infoflora.ch/fr/flore/rubus-idaeus.html) · [RBG Kew](https://growwild.kew.org/plants/raspberry) · [EC 1306, fig. 2](https://osu-wams-blogs-uploads.s3.amazonaws.com/blogs.dir/3307/files/2023/03/EC1306.pdf#page=3)

### Revers et denture

Les feuilles portent 3 à 7 folioles selon la pousse, avec une terminale pétiolulée et un revers blanc tomenteux. La denture double est décrite par Flora Helvetica. La photo sur pied montre le contraste des faces et le scan abaxial documente une feuille à trois folioles avec une graduation millimétrique. [Info Flora](https://www.infoflora.ch/fr/flore/rubus-idaeus.html) · [Photo de Nefronus](https://commons.wikimedia.org/wiki/File:Rubus_idaeus_leaf_underside.jpg) · [Scan de Dmitry Makeev](https://commons.wikimedia.org/wiki/File:2020_year._Herbarium._Rubus_idaeus._img-035.jpg)

### Fruit et réceptacle

Les drupéoles rouges cohésives se détachent à maturité du réceptacle conique, qui reste sur le pédicelle avec le calice. Le fruit détaché présente ainsi une cavité. La photo de cueillette et la planche de Lindman documentent ce détachement. [RBG Kew](https://growwild.kew.org/plants/raspberry) · [Bernadine Strik, fig. 1A](https://osu-wams-blogs-uploads.s3.amazonaws.com/blogs.dir/3307/files/2023/03/EC1306.pdf#page=2) · [Lindman, pl. 306](https://runeberg.org/nordflor/306.html)

### Étendue de l’ancrage sur référence

Le repère sur la gravure de Fuchs cerne la souche et ses racines figurées. Le relevé de Schiechtl (1973) montre environ **1,7 m d’extension horizontale visible** pour un témoin en graviers. Il s’agit d’une lecture en projection à partir de la mire de 50 cm. Le site et l’étendue complète du témoin EVORIA restent à documenter. [Fuchs, pl. LXXXIII, et lecture de Hummer et Janick](https://www.ars.usda.gov/ARSUserFiles/2674/w.2007.hummer.janick.rubus.icon.759_6.pdf#page=13) · [Schiechtl, p. 12](https://www.celso-foelkel.com.br/artigos/2008_Minicurso%206_Biologia_Engenharia.pdf#page=12)

## Choix de modélisation

La variante principale représente une touffe isolée en **fructification estivale**, avec **trois turions**, **deux cannes reproductrices** et **neuf ramilles fertiles**. La hauteur hors sol est de **1,31 m**, pour une emprise X × Y de **1,11 × 0,88 m**. Le modèle d’ancrage occupe **58 × 49 cm** et descend à **11,2 cm** sous le plan d’implantation. La présentation montre le système racinaire exposé. Ces valeurs, la distribution des cannes et leurs teintes sont des choix du blockout.

Les courbes d’axe, pétioles, pétiolules, limbes, drupéoles, enveloppes creuses, calices et réceptacles sont éditables. Les jeunes axes portent des aiguillons rougeâtres. Le revers utilise son propre matériau et une géométrie de tomentum dans le gros plan. Les scènes 04 et 05 reprennent une feuille témoin de même construction. Les trois stades de maturation et les proportions du réceptacle sont des choix visuels fondés sur les références.

## Réouverture et contrôles Blender

La source a été rouverte dans un processus distinct sous **Blender 5.2.1 LTS**. Les images définitives ont été rendues depuis cette source, sous Cycles avec débruitage et plafonds de **88 échantillons** pour la présentation et **64** pour les contrôles. Calcul sur **RTX 5070 Ti Laptop GPU**, via **OptiX**. Graine du modèle **594081**.

### Studio et ouverture

La scène 01 et sa caméra orthographique de trois quarts sont actives à l’ouverture. La vue 3D démarre sur cette caméra, éclairée par la scène. Les neuf scènes utilisent un plan blanc mat, une grande lumière principale diffuse, un remplissage plus faible et un contre-jour doux. Le composite final donne un PNG RGB opaque sur blanc avec ombre de contact. Les marges projetées des organes mesurés sont d’au moins **4,7 %** dans les cadrages. Le rendu de présentation mesure **2 550 × 3 000 px**.

### Unités, ancrage et édition

L’échelle métrique est à 1, avec Z vertical. Le pivot **PIVOT · émergence Z=0** se situe en **(0, 0, 0) m**, sur la surface d’implantation. Les cinq axes rejoignent les cinq raccords de souche. Le plan du studio est sous les racines. La translation d’essai de **32,5 mm** sur le pivot de F01 a entraîné la ramille, la foliole et le fruit contrôlés avec un écart inférieur à **0,001 mm**. La pose initiale a été restaurée avant les rendus.

### Âge des cannes et feuilles

Les trois turions sont végétatifs dans la variante. Les neuf ramilles reproductrices rejoignent les nœuds de deux cannes de deuxième année. Le comptage donne **65 feuilles composées** et **247 folioles**. Chaque feuille présente 3, 5 ou 7 folioles et sa terminale est la plus longue. Les vues 04 et 05 montrent la denture, la nervation et le contraste des deux faces sous le même cadrage métrique.

### Drupéoles, cavité et réceptacle

La touffe porte **22 fruits**, dont **10 mûrs**. Le plus grand diamètre transversal des fruits mûrs va de **10,0 à 11,4 mm**. Dans la variante détachée, **46 drupéoles** sont sélectionnables comme îlots de maillage. L’ouverture nominale fait **5,3 mm**. Un rayon axial entre par l’ouverture et rencontre le fond borgne à **7,28 mm** en repère local. Le cône est visible séparément dans la scène 08, au-dessus du calice et du pédicelle.

### Périmètre d’export

**FLORA_EXPORT** contient la touffe, ses organes reproducteurs, son ancrage et les pivots associés. Les studios et variantes de contrôle sont dans des collections distinctes.

Un aller-retour GLB de géométrie a contrôlé 865 maillages issus des courbes et des meshes de la collection. Le GLB de test a un seul nœud racine, le pivot d’émergence. Le point culminant réimporté est à **1,3143 m**. La source livrée conserve ses courbes et ses matériaux Blender.

## Vues rendues

| Vue | Dimensions PNG | Champ horizontal | Contrôle |
| --- | ---: | ---: | --- |
| [Studio de trois quarts](Vues/01-presentation.png) | 2550 × 3000 | 1,51 m | Silhouette entière et contact des racines avec le plan blanc. Caméra d’ouverture. |
| [Profil de la touffe](Vues/02-profil.png) | 1840 × 2120 | 1,42 m | Profil de la même touffe et port des deux générations. |
| [Ancrage de la touffe](Vues/03-ancrage.png) | 2040 × 1530 | 66,0 cm | Souche, racines et points d’émergence des cinq cannes sectionnées. |
| [Feuille composée : recto](Vues/04-feuille-recto.png) | 1900 × 1900 | 21,3 cm | Feuille de turion à cinq folioles, dont la terminale pétiolulée. |
| [Feuille composée : revers](Vues/05-feuille-revers.png) | 1900 × 1900 | 21,3 cm | Même morphologie et même échelle, présentée par le revers. |
| [Ramille fructifère](Vues/06-ramille-fructifere.png) | 2120 × 1550 | 27,9 cm | Insertion de la ramille sur la canne de deux ans et fruits à trois stades. |
| [Fruit détaché](Vues/07-fruit-detache.png) | 1900 × 1580 | 15,7 mm | Fruit mûr détaché, ouverture et paroi de la cavité. |
| [Réceptacle exposé](Vues/08-receptacle.png) | 1900 × 1580 | 31,0 mm | Réceptacle conique, pédicelle, calice et empreintes d’insertion. |
| [Nœud du turion](Vues/09-noeud-du-turion.png) | 1600 × 1930 | 12,2 cm | Turion, pruine, aiguillons superficiels et insertion du pétiole. |

## Données de placement

Implanter la touffe dans une **trouée lumineuse sur sol frais**, ou en lisière claire, avec le pivot à l’interface du sol. Le portrait suisse mentionne les esserts et lisières, du collinéen au subalpin, parfois à l’alpin. Les indices Landolt **H 3w, L 3, R 3, T 3** sont des repères ordinaux de ce portrait. [Info Flora, écologie](https://www.infoflora.ch/fr/flore/rubus-idaeus.html#ecologie)

## Données à confirmer

Relever le site et le témoin local, dater les cannes marquées et photographier le revers, la cueillette et l’ancrage du même pied avec une mire. Confirmer l’emprise, la profondeur des racines, l’écartement des drageons et les dates locales de floraison et de maturation. Les seuils de pH, de température et d’humidité utilisables en placement dépendent de mesures de station.
