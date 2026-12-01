# Nénuphar jaune

*Nuphar lutea* · Nymphaeaceae · **flora-nuphar-lutea** · Révision 01 · 30 novembre 2026

[Planche botanique A3](Planche_Nenuphar_jaune.pdf) · [Source Blender](FLORA_NUPHAR_LUTEA_BLOCKOUT_01.blend) · [Fiche du Pack Flore](../../../EVORIA%20-%20Pack%20Flore/.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-nuphar-lutea.md)

## Traits vérifiés

- **Identité.** L’API du GBIF confirme la correspondance exacte au rang espèce, dans les Nymphaeaceae, sous le nom accepté *Nuphar lutea* (L.) Sibth. & Sm. Le portrait suisse emploie *Nuphar lutea* (L.) Sm. [GBIF 7551339](https://api.gbif.org/v1/species/7551339) · [Info Flora](https://www.infoflora.ch/fr/flore/nuphar-lutea.html)
- **Stade et ancrage.** Le portrait suisse indique une floraison de juin à août et un enracinement dans la vase. La figure 10B de Lansdown et Ruhsam documente des limbes flottants et émergents à Ashtead Park en août 2020. La flore de Nouvelle-Zélande documente le rhizome charnu et les cicatrices pétiolaires de l’espèce. [Info Flora / Flora Helvetica 2018](https://www.infoflora.ch/fr/flore/nuphar-lutea.html) · [Lansdown et Ruhsam 2022, fig. 10](https://doi.org/10.24823/ejb.2022.1925) · [Flora of New Zealand](https://www.nzflora.info/factsheet/Taxon/Nuphar-lutea.html)
- **Limbes et pétioles.** Le limbe adulte est ovale à base profondément cordée, long de **10 à 30 cm**, vert au revers et à nervation pennée. La coupe du pétiole est trigone dans la diagnose britannique et sur le témoin viennois gradué. [Info Flora](https://www.infoflora.ch/fr/flore/nuphar-lutea.html) · [Lansdown et Ruhsam, fig. 6C](https://doi.org/10.24823/ejb.2022.1925) · [Coupe du témoin de Vienne](https://commons.wikimedia.org/wiki/File:Nuphar_lutea_sl30.jpg)
- **Fleurs.** La diagnose suisse donne un diamètre de **30 à 50 mm**, généralement cinq pièces externes larges et imbriquées, et un disque stigmatique concave à marge entière. Ses **15 à 20 rayons bruns** s’arrêtent avant le bord. La clé britannique donne un disque de **10 à 15 mm** pour ses témoins. Ses figures 7C et 8C documentent la variation du vert externe et les étamines jaunes autour de l’ovaire. [Info Flora](https://www.infoflora.ch/fr/flore/nuphar-lutea.html) · [Lansdown et Ruhsam, clé et fig. 7–8](https://doi.org/10.24823/ejb.2022.1925)

## Choix de modélisation

Le blockout représente **un pied adulte en floraison** issu d’un seul rhizome horizontal. Il porte six limbes flottants, deux limbes émergents et deux fleurs à ouverture différente. Son emprise X × Y est de **0,738 × 0,651 m**. La cime atteint **Z = +0,415 m** et les racines descendent jusqu’à **Z = −0,097 m**. Les limbes mesurent **14,5 à 25,4 cm** dans leur repère local. Les deux limbes émergents sont inclinés d’environ **29° et 33°**. La pose représente une hauteur de surface de **+0,245 m** au-dessus de l’interface de vase.

Les cinq sépales de chaque fleur, l’ovaire, le disque et ses **17 rayons**, les pétales nectarifères et les étamines sont éditables. Les fleurs F01 et F02 mesurent **46,0** et **40,0 mm** de diamètre. Leurs disques mesurent respectivement **14,0** et **12,5 mm** en projection dans leur repère. Le centre se situe **2,25** et **2,20 mm** sous la hauteur moyenne de la marge. Le nombre d’organes, les cotes du pied et la géométrie des racines sont des choix de reconstruction. Le profil de disque porté sur la planche provient du maillage F01. Les barres d’échelle des rendus reposent sur le champ orthographique des caméras.

## Réouverture et contrôles Blender

### Studio et cadrages

La source livrée a été rouverte sous **Blender 5.2.1 LTS** dans un processus distinct. La scène **01 · Présentation studio**, la caméra de trois quarts et la vue caméra sont actives à l’ouverture. Les huit scènes sont en métrique à l’échelle 1 avec **Z vertical**. Le plan blanc mat est sous l’extrémité racinaire la plus basse, avec un écart de **0,05 mm**. Son matériau produit une ombre de proximité douce. Une grande source diffuse éclaire de trois quarts. Le remplissage et le contre-jour sont plus faibles.

Les huit PNG ont été rendus à l’image 1 dans **Cycles**, avec débruitage et calcul sur RTX 5070 Ti Laptop sous OptiX. Ils sont blancs et opaques, enregistrés en RGB. Les rendus montrent un pied ou un organe isolé du même pied. La projection de toute la géométrie donne au moins **7,2 %** de marge par côté sur la présentation et **4,9 %** sur le profil. Les scènes 03 et 04 isolent F01. Les scènes 05 et 06 isolent le même limbe L01 et son pétiole. L’orientation de toutes les faces des huit limbes a été contrôlée dans leur plan local, jusqu’aux bords du sinus. La carte de nervation est incorporée au fichier. La graine de l’étude est `604218`.

### Ancrage et raccords

Le pivot **PIVOT · interface vase** est à **(0, 0, 0) m**, au niveau repéré pour le dessus du sédiment. Les départs des **8 pétioles**, des **2 pédoncules** et des **19 racines adventives** se trouvent dans le volume du rhizome lors du contrôle par rayons verticaux. Les extrémités des axes suivent les points d’insertion des limbes et des fleurs. Pour les deux axes témoins de L01 et F01, un déplacement de **17,68 mm** du point d’insertion a entraîné le centre de l’extrémité de l’axe avec un écart inférieur à **0,001 mm**. La pose de travail a été rétablie après l’essai. Pour reprendre un organe, sélectionner son point d’insertion dans le groupe L ou F de la collection `FLORA_EXPORT`. Les profils et courbures restent accessibles en mode Édition.

### Contrôle visuel avec *Nymphaea alba*

Les vues 03 à 06 vérifient le volume globuleux formé par les sépales jaunes, le disque creusé et le départ successif des nervures latérales sur la nervure médiane. Le nénuphar blanc de Flora Helvetica présente une fleur blanche à pétales nombreux, un disque stigmatique plan et une nervation palmée. Le contrôle a utilisé les deux descriptions et les vues du blockout. [Info Flora, *Nuphar lutea*](https://www.infoflora.ch/fr/flore/nuphar-lutea.html) · [Info Flora, *Nymphaea alba*](https://www.infoflora.ch/fr/flore/nymphaea-alba.html)

### Périmètre de la géométrie

Un export glTF temporaire de la collection évaluée a donné **135 maillages et un pivot**. Le plan blanc, les caméras, les éclairages et le profil de construction des pétioles appartiennent à leurs collections dédiées. Le contrôle glTF porte sur le périmètre des organes et les surfaces évaluées. La source conserve les courbes et les graphes de matériaux. Le modèle de rendu représente **612 244 triangles évalués**.

## Données de placement

Le rhizome se place dans la vase en eau tranquille ou faiblement courante. **Jusqu’à 2 m** est la profondeur de station indiquée dans le portrait suisse, de l’étage collinéen au montagnard. Les indices régionaux Landolt sont **H 5v, L 4, R 4, T 3+**. Ces repères accompagnent la pose métrique de l’asset. [Info Flora, description et écologie](https://www.infoflora.ch/fr/flore/nuphar-lutea.html#ecologie)

### Courant et données à confirmer

Le **seuil de courant reste à établir**. La vitesse locale en m/s, la profondeur et le débit de la station en m³/s sont des données de terrain distinctes. La validation hydraulique reste à faire sur une station retenue. L’étendue réelle du rhizome et des racines, la provenance du témoin de calibration, la chronologie locale et les plages de pH, de température et de tolérance hydrique restent à confirmer.

## Vues rendues

| Vue | Champ horizontal | Contrôle |
| --- | ---: | --- |
| [01 · Présentation studio](Vues/01-presentation-studio.png) | 0,850 m | 3 200 × 2 560 px. Port entier en floraison, contact au sol et silhouette de trois quarts. |
| [02 · Port vu du dessus](Vues/02-port-dessus.png) | 0,859 m | Distribution des huit limbes cordés et des deux fleurs sur un seul pied. |
| [03 · Fleur de trois quarts](Vues/03-fleur-trois-quarts.png) | 69 mm | F01, **46,0 mm** de diamètre. Sépales imbriqués et prolongement du pédoncule. |
| [04 · Disque stigmatique](Vues/04-disque-stigmatique.png) | 60 mm | Disque concave au-dessus de l’ovaire, marge entière et 17 rayons. |
| [05 · Limbe recto](Vues/05-limbe-recto.png) | 267 mm | L01, **25,2 cm** de long. Nervure médiane, latérales pennées et sinus profond. |
| [06 · Limbe revers](Vues/06-limbe-revers.png) | 267 mm | Revers vert et insertion du pétiole à la base de L01. |
| [07 · Ancrage à la vase](Vues/07-ancrage.png) | 286 mm | Rhizome horizontal, cicatrices foliaires, départ des axes et racines. |
| [08 · Port de profil](Vues/08-port-profil.png) | 0,929 m | Plan des limbes flottants, émergences, pédoncules et ancrage. |

## Références et crédits

Notices vérifiées le **30 novembre 2026**. L’illustration d’époque est reproduite proportionnellement. Les photographies d’observation sont accessibles dans leurs notices.

| Référence | Stade, provenance et échelle | Source et droits |
| --- | --- | --- |
| C. A. M. Lindman, *Bilder ur Nordens Flora*, planche 182, édition 1917 à 1926 | Illustration de fleur épanouie, limbe, coupes et fruit. Provenance du spécimen et échelle graphique non indiquées. | [Notice du fac-similé](https://commons.wikimedia.org/wiki/File:182_Nuphar_luteum.jpg) · [Domaine public](https://creativecommons.org/publicdomain/mark/1.0/) |
| R. V. Lansdown et M. Ruhsam, 2022. Photographies de R. V. Lansdown | Fig. 8C, fleurs à Elterwater et Ashtead. Mire **approximative de 1 cm**. Fig. 10B, mélange de limbes flottants et émergents à Ashtead Park en août 2020, sans mire. | [Edinburgh Journal of Botany](https://doi.org/10.24823/ejb.2022.1925) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Hans Hillewaert, 18 mai 2009 | Fleur épanouie portée par un pédoncule, Leiemeersen à Oostkamp, Belgique. Photo sans mire. | [Notice de la photo](https://commons.wikimedia.org/wiki/File:Nuphar_lutea_(flower).jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| Roger Griffith, 16 juin 2009 | Limbe développé à Eglinton Loch, North Ayrshire, Écosse. Photo sans mire, consultée pour le contour du limbe. | [Notice et mise dans le domaine public](https://commons.wikimedia.org/wiki/File:Nuphar_lutea_leaf.JPG) |
| Stefan.lefnaer, 12 août 2022 | Coupe de la partie supérieure d’un pétiole au Teuflteich, Donauinsel, Vienne, Autriche. Mire originale de **10 mm**. | [Notice de la photo](https://commons.wikimedia.org/wiki/File:Nuphar_lutea_sl30.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
