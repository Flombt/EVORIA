# Canche cespiteuse

*Deschampsia cespitosa* (L.) P. Beauv. · Poaceae · **flora-deschampsia-cespitosa** · Révision 01 · 1er décembre 2026

[Planche A3](Planche_Canche_cespiteuse.pdf) · [Source Blender](FLORA_DESCHAMPSIA_CESPITOSA_BLOCKOUT_01.blend) · [Dossier photo et crédits](Références%20photo/Sources.md) · [Fiche du catalogue EVORIA](../../../EVORIA%20-%20Pack%20Flore/.agents/skills/evoria-advanced-forest-flora-engineering/references/species/03-grasses-sedges/flora-deschampsia-cespitosa.md)

## Traits vérifiés

### Identité, stade et échelle

GBIF donne *Deschampsia cespitosa* (L.) P. Beauv. comme espèce acceptée des Poaceae. Flora Helvetica décrit des touffes denses de **30 à 100 cm** de haut, parfois **150 cm**, et une floraison de **juin à août** en Suisse. La fiche du CBN de Brest donne **juin à juillet** pour son contexte régional. La photo de Fischer montre une touffe fleurie en Basse-Saxe le 11 août 2006. Les photographies d’épillets en fleurs prises au Tyrol le 28 juin 2025 montrent des anthères sorties. [GBIF 8059811](https://api.gbif.org/v1/species/8059811) · [Info Flora / Flora Helvetica 2018](https://www.infoflora.ch/fr/flore/deschampsia-cespitosa.html) · [CBN de Brest](https://www.cbnbrest.fr/files/Fiche_ZH_BZH_Deschampsia_cespitosa_20230112.pdf) · [Dossier photo](Références%20photo/Sources.md)

### Limbe, gaine et ligule

Flora Helvetica relève des limbes de **2 à 4 mm** de large, vert foncé. Le portrait distingue **4 à 5 côtes** rugueuses sur la face adaxiale, séparées par des tissus translucides en lumière transmise. La coupe de Hunt et al. montre des crêtes triangulaires et des vallées fines sur le témoin des monts des Géants. Les photos d’Eichenbrunn montrent ces deux lectures avec une mire de **5 mm** pour le limbe et de **10 mm** pour la gaine et la ligule. La ligule aiguë mesure **6 à 8 mm** dans le portrait suisse. [Flora Helvetica](https://www.infoflora.ch/fr/flore/deschampsia-cespitosa.html) · [Hunt et al., fig. 2b](https://doi.org/10.3390/plants12051001) · [Limbe à contre-jour](https://commons.wikimedia.org/wiki/File:Deschampsia_cespitosa_subsp._cespitosa_sl23.jpg) · [Ligule](https://commons.wikimedia.org/wiki/File:Deschampsia_cespitosa_subsp._cespitosa_sl24.jpg)

### Panicule et épillet

La panicule, mesurée à **10 à 40 cm** dans le portrait suisse, porte des rameaux étalés et recourbés. Les épillets de **4 à 5 mm** réunissent **2 à 3 fleurs**. Les glumes sont membraneuses et l’arête droite de la glumelle est insérée près de sa base. La fleur ouverte d’Eichenbrunn porte une mire de **3 mm**. [Flora Helvetica](https://www.infoflora.ch/fr/flore/deschampsia-cespitosa.html) · [Panicule sur pied](https://commons.wikimedia.org/wiki/File:Deschampsia_cespitosa_subsp._cespitosa_sl19.jpg) · [Fleur ouverte](https://commons.wikimedia.org/wiki/File:Deschampsia_cespitosa_subsp._cespitosa_sl33.jpg)

## Choix de modélisation

La variante représente une **touffe adulte à l’anthèse**, avec **25 chaumes fertiles** et **49 talles feuillées**. Elle mesure **0,97 m hors sol** et **1,01 × 0,94 m** en X × Y. Le réseau de racines fasciculées occupe **42 × 39 cm** et atteint **4,9 cm** sous le plan d’implantation. Ces dimensions, les densités et le centre plus ancien appartiennent à cette variante.

La touffe porte **337 limbes verts** et **148 limbes secs**. Les gaines et chaumes secs se concentrent vers le centre. Les limbes verts de **2,3 à 3,9 mm** de largeur nominale se courbent vers l’extérieur. Les axes fertiles mesurent **60,1 à 78,4 cm** le long de leur courbe jusqu’au départ de la panicule. Les axes de panicule ont une longueur nominale de **19,6 à 29,7 cm**. Les **5 655 épillets** sont modélisés à deux fleurs, entre **4,02 à 4,95 mm**, avec des anthères visibles sur une partie d’entre eux.

## Réouverture et contrôles Blender

La source a été rouverte dans un processus distinct sous **Blender 5.2.1 LTS**. Les neuf vues ont été calculées à partir de cette source en Cycles sur la RTX 5070 Ti Laptop avec **OPTIX** et débruitage. Le rendu de présentation utilise un plafond de 108 échantillons, les vues du limbe 76 et les autres contrôles 68. Graine du modèle **410831**.

### Studio et ouverture

La scène 01 et la caméra orthographique de trois quarts sont actives à l’ouverture. Le plan blanc mat est sous les racines et reçoit l’ombre douce du sujet. Le studio de présentation utilise une grande principale diffuse, un remplissage plus faible et un contre-jour doux. Les PNG sont RGB opaques. La présentation de **2 650 × 3 000 px** cadre la silhouette entière. Hors gros plan de la base, la marge minimale contrôlée par projection est de **6,1 %**.

### Ancrage, unités et édition

Le pivot **PIVOT · interface du sol Z=0** est en **(0, 0, 0) m**, Z vertical, avec échelle Blender 1. Les courbes des racines démarrent sous les bases des talles et des chaumes, à **3 mm** de leurs pivots. Le réseau comprend **196 axes fasciculés principaux** et leurs radicelles. Les départs anciens sont plus proches du pivot. Une translation de **25,8 mm** sur le chaume F03 a entraîné les organes contrôlés, dont la panicule et les épillets, avec un écart inférieur à **0,001 mm**. La pose initiale a été restaurée avant le rendu.

### Lignes translucides à contre-jour

Les scènes 05 et 06 utilisent le même fragment de **3,37 mm** de largeur nominale, à **5 côtes**, et partagent cadrage et échelle. Les médianes de l’attribut de mélange du shader valent **0,075** sur les côtes et **0,718** dans les vallées. En 06, sur les points projetés au centre des côtes et des vallées, la médiane de luminance RGB linéarisée des vallées est **4,72 fois** celle des côtes. L’épreuve frontale montre les crêtes en relief. Ces mesures décrivent le shader et les images du blockout. Les valeurs optiques de terrain restent à relever.

### Espace sous les panicules

Le point le plus haut du feuillage culmine à **41,7 cm**. Le départ de panicule le plus bas est à **52,0 cm**, soit **10,3 cm** d’écart vertical. Dans la vue de profil, **2 278 rayons sur 2 496** (**91,3 %**) traversent la bande sans toucher la touffe. La grille couvre les **54 % centraux** de la largeur projetée entre **42,8 et 50,6 cm** au centre de la vue.

### Secteurs sans épillets

Le contrôle en plan classe les sommets des épillets par secteurs de **5°**, au-delà de **20 cm** du pivot. Il relève deux ouvertures de **25° (azimuts 108° à 132°, arrondis)** et **20° (azimuts 238° à 258°, arrondis)**. Les azimuts croissent de +X vers +Y. Ces secteurs gardent du feuillage.

### Périmètre d’export

**FLORA_EXPORT** contient la touffe, l’ancrage et les pivots associés. Les studios et les fragments témoins sont regroupés à part dans la source.

L’aller-retour GLB de géométrie a contrôlé **1 351 maillages**. Le pivot du sol est le seul nœud racine. Après réimportation, la hauteur hors sol est de **0,9735 m**. La source conserve ses matériaux et ses courbes Blender.

## Vues rendues

| Vue | Dimensions PNG | Champ horizontal | Contrôle |
| --- | ---: | ---: | --- |
| [Studio de trois quarts](Vues/01-presentation.png) | 2 650 × 3 000 | 1,22 m | Silhouette entière en trois quarts et ombre de contact au pied de la touffe. |
| [Profil et espace sous les panicules](Vues/02-profil.png) | 1 840 × 1 980 | 1,12 m | Profil de la touffe et espace de lecture entre le feuillage et les panicules. |
| [Centre ancien et base compacte](Vues/03-base-de-la-touffe.png) | 2 020 × 1 510 | 56,0 cm | Gaines et chaumes secs au centre, limbes périphériques, racines fasciculées. |
| [Dessus et zones sans épillets](Vues/04-dessus.png) | 1 900 × 1 900 | 1,16 m | Répartition des panicules et secteurs sans épillets. |
| [Limbe sous éclairage frontal](Vues/05-limbe-frontal.png) | 1 830 × 990 | 17,5 mm | Rendu du fragment côtelé avec source avant. |
| [Limbe à contre-jour](Vues/06-limbe-contre-jour.png) | 1 830 × 990 | 17,5 mm | Même fragment, échelle et caméra, avec source principale arrière. |
| [Panicule déployée](Vues/07-panicule.png) | 1 720 × 2 100 | 32,2 cm | Panicule déployée avec rameaux et ramifications terminales. |
| [Épillet à deux fleurs](Vues/08-epillet.png) | 1 740 × 1 950 | 8,5 mm | Épillet à deux fleurs, glumes, glumelles, arêtes basales et anthères. |
| [Gaine et ligule aiguë](Vues/09-ligule.png) | 1 810 × 1 970 | 44,0 mm | Gaine, insertion du limbe et ligule membraneuse aiguë. |

## Données de placement

Positionner la canche sur **sol humide en clairière** ou sur **rive au-dessus du courant**. Caler le pivot au contact du support, avec les racines sous la surface d’implantation. Le portrait suisse mentionne les sols humides des chemins, des rives et des forêts, du collinéen à l’alpin. Les indices régionaux **H 4w+, L 3 et T 3** renseignent l’humidité, la lumière et la température sur des échelles ordinales. [Info Flora, écologie](https://www.infoflora.ch/fr/flore/deschampsia-cespitosa.html#ecologie) · [CBN de Brest](https://www.cbnbrest.fr/files/Fiche_ZH_BZH_Deschampsia_cespitosa_20230112.pdf)

## Données à confirmer

Relever le témoin local, le contour de la touffe, la profondeur des racines, la densité et les hauteurs des chaumes. Noter les dates d’anthèse et de maturation sur la station, la texture et le pH du substrat, les variations du niveau d’eau, la durée de saturation et la température.
