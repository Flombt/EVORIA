# Grande oseille | Contrôles de la planche et de la source

*Rumex acetosa* L. · Polygonaceae · `flora-rumex-acetosa` · Entrée EVORIA 06.087<br>
Étude du 1er décembre 2026 · [Planche botanique](Planche_Grande_oseille.pdf) · [Source Blender](FLORA_RUMEX_ACETOSA_BLOCKOUT_01.blend)

## Traits vérifiés, stades et échelles

- La requête stricte `species/match` dans Plantae renvoie **EXACT**, nom accepté au rang d’espèce et famille Polygonaceae, clé **2888951**. [GBIF Backbone Taxonomy](https://api.gbif.org/v1/species/2888951)
- Le portrait suisse donne **30 à 100 cm** de hauteur. Les feuilles basales, **2 à 5 fois plus longues que larges**, sont sagittées, à oreillettes aiguës presque parallèles. Les feuilles supérieures sont sessiles. La floraison de référence s’étend **de mai à août**. [Info Flora / Flora Helvetica 2018](https://www.infoflora.ch/fr/flore/rumex-acetosa.html)
- Le rhizome court peut être horizontal ou légèrement oblique. La description nord-américaine donne des limbes de **4 à 10 cm**, pouvant atteindre **15 cm**, et des akènes bruns à noirs de **1,8 à 2,5 mm**. Les pédicelles, articulés vers le milieu, mesurent **2 à 5 mm**, parfois **6 mm**. [Flora of North America via Burke Herbarium](https://burkeherbarium.org/imagecollection/taxon.php?Taxon=Rumex+acetosa)
- L’espèce est généralement dioïque. Sur le pied femelle, la fleur porte trois styles et les tépales externes se rabattent en fruit. Les trois tépales internes s’élargissent en valves entières de **3 à 5 mm** selon la flore suisse. Leur nervation est réticulée et un petit granule peut se former près de la base. [Ainsworth et al., étude des fleurs](https://nph.onlinelibrary.wiley.com/doi/10.1111/j.1469-8137.2005.01281.x) · [Flora Helvetica](https://www.infoflora.ch/fr/flore/rumex-acetosa.html) · [Flora of China](https://efloras.org/florataxon.aspx?flora_id=2&taxon_id=200006745)

| Témoin | Stade, date et provenance | Échelle et crédits |
| --- | --- | --- |
| `sl36.jpg` | Fleurs pistillées et début de fructification de la sous-espèce nominale. Stefan.lefnaer, 30 mai 2021, prairie près de la Zaya au sud d’Eichenbrunn, Basse-Autriche, env. 290 m. | Mire originale de **5 mm**. [Notice Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rumex_acetosa_(subsp._acetosa)_sl36.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `sl40.jpg` | Fruit femelle et valves sous plusieurs angles, même station et date. Degré de dessiccation à confirmer. | Mire originale de **5 mm**. Stefan.lefnaer. [Notice Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rumex_acetosa_(subsp._acetosa)_sl40.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| MW0319016 | Pieds montés avec hampes reproductrices. V. Alekhin, Golitsyno, région de Moscou. Date du 25 mai 1920 sur la notice, qui signale une seconde date selon le calendrier. Sexe des pieds à préciser. | Règle originale graduée au cm. Moscow Digital Herbarium, éd. A. P. Seregin. Témoin consultable par lien. [Notice](https://plant.depo.msu.ru/open/public/en/item/MW0319016) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

Notices et droits consultés le 1er décembre 2026. La planche reproduit les photographies sl36 et sl40 avec leur cadrage et leur mire. La petite oseille `R. acetosella` possède des tépales internes à peine plus grands que l’akène et des feuilles souvent plus étroites. Chez la grande oseille, contrôler les oreillettes dirigées vers le pétiole ainsi que la taille et la forme des valves. [Info Flora / Flora Helvetica, R. acetosella](https://www.infoflora.ch/fr/flore/rumex-acetosella.html)

## Choix de modélisation

Un seul pied femelle relie la rosette, la hampe et les états reproducteurs au même collet. Les maillages s’éditent par organe ou par rameau. Le bloc de nœuds commute la visibilité selon la chronologie. La hampe porte **11 rameaux primaires** et **2 secondaires**. Au repère 50, **84 des 333 emplacements reproducteurs** portent des fruits sur **A1, B et D**. La coexistence et les teintes olive, paille et vieux rose sont des choix d’étude. Le port suit le témoin femelle photographié. La date de maturation et la couleur locale des fruits secs restent à relever.

| Repère Blender | État | Organes principaux | Hauteur depuis le collet | Maillages visibles | Triangles évalués |
| --- | --- | --- | ---: | ---: | ---: |
| 1 | Rosette | 8 limbes basaux | 0,230 m | 40 | 125 260 |
| 25 | Floraison femelle | Panicule d’un pied pistillé | 0,762 m | 102 | 658 310 |
| 50 | Fructification partielle | 84 fruits sur A1, B et D | 0,762 m | 105 | 687 882 |

- **Feuille basale.** Le limbe témoin mesure **125,8 × 43,1 mm** en projection dans le repère du limbe. Les deux oreillettes s’étendent vers l’arrière à partir de l’insertion. Le bord est entier.
- **Gradient caulinaire.** Pétioles mesurés de bas en haut à **51,9, 38,1, 25,4, 12,7 mm**, puis **deux limbes sessiles**. La vue 05 présente les insertions et les ocréas.
- **Fleur et fruit.** Trois styles vérifiés sur la fleur témoin. Le fruit témoin comprend trois valves éditables, un akène trigone de **2,21 mm** et trois tépales externes rabattus. La valve témoin mesure nominalement **4,12 × 3,85 mm**. Le granule basal et la nervation s’examinent en macro sur la vue 09.
- **Ancrage.** Rhizome de **7,9 cm** suivant l’axe modélisé et **15 racines** principales figurées avec des radicelles. Forme, profondeur, orientation et volume restent à confirmer par observation du collet et coupe du support.

## Réouverture de la source Blender

Fichier livré rouvert avec **Blender 5.2.1 LTS** (`9e2066aef7ef`). Ouverture de la scène **Grande oseille · studio blanc**, caméra **01 · Studio trois quarts**, repère 50. Unité métrique à l’échelle 1 et axe Z vertical. `COLLET` se trouve à **(0, 0, 0) m**. Le plan blanc mat est sous les racines à **Z = -0,0942 m**. La principale diffuse, le remplissage et le contre-jour sont réglés à **27,0, 8,9, 10,2 W** dans cet ordre. Le compositeur garde le blanc opaque et l’ombre de contact.

- **Raccords.** **55** intersections de maillage vérifiées au rhizome, aux racines, aux pétioles, aux limbes et aux ramifications. Après translation de **(+75, -30, +22) mm**, le déplacement du rhizome, de la hampe, du pétiole et du limbe témoin ainsi que des valves suit le pivot à **0,03 µm** près.
- **Maillages.** Zéro triangle dégénéré et zéro arête ouverte ou partagée par plus de deux faces dans les trois états évalués. UV, matériaux, maillages et sélection par organe restent disponibles à l’édition.
- **Export.** Aller-retour glTF de contrôle à la pose de floraison avec valves. Les **105** maillages réimportés et le pivot correspondent au contenu évalué de `RUMEX ACETOSA · EXPORT`. Écart maximal des bornes **0,00 µm**. Pour reproduire cet export, sélectionner le sujet et son pivot, puis activer **Selected Objects**, **Apply Modifiers** et **Use Current Frame**.
- **Vues.** Le texte `EVORIA · Lire le blockout` repère les états, caméras et calques. Pour refaire un rendu, choisir le repère et la résolution de la caméra numérotée, puis son calque de vue dans le rendu et sur `Render Layers` dans le compositeur. La vue 03 utilise la caméra 01 au repère 25.

## Test de placement en prairie fraîche

Test numérique inspiré du cas **FL-34**, sur **651 cellules** d’une grille de pas **0,10 m**. Support, classe de végétation et masque d’eau sont des données d’essai. Un rayon vertical pose le collet sur les deux triangles du support. L’exclusion d’eau libre s’applique à tout chevauchement avec la prairie. Un masque manquant suspend la pose. Le filtrage a été rejoué en ordre inverse puis avec une dilatation du masque d’eau de **8 cm** vers la prairie.

La grille couvre **−1,50 à +1,50 m** en X et **−1,00 à +1,00 m** en Y. Le support suit `Z = 0,039 × X − 0,022 × Y + 0,012`. Sur cette carte synthétique, la lisière commence à **Y = 0,70 m** et l’eau libre à `X = 0,56 + 0,09 × sin(2 × Y)`.

| Classe | Cellules initiales | Après dilatation | Résultat |
| --- | ---: | ---: | --- |
| Prairie fraîche | 209 | 195 | Collet posé sur le support |
| Lisière fraîche | 56 | 52 | Collet posé sur le support |
| Eau libre | 209 | 227 | Exclusion prioritaire sur le couvert de prairie |
| Prairie sèche | 168 | 168 | Hors préférence dans cet essai |
| Masque incomplet | 9 | 9 | Candidat suspendu |

Le test admet **265** cellules de prairie ou de lisière hors eau libre, puis **247** après dilatation, et **zéro pose sur l’eau libre** dans les deux cas. Le rejeu inversé restitue les mêmes points. L’écart vertical maximal des points par rapport au plan est de **0,21 µm**. Deux poses du modèle rouvert, en prairie et en lisière fraîches, confirment le contact du collet avec le support et les racines sous celui-ci. Les résultats décrivent les masques d’essai, à raccorder aux cartes de production Unity.

## Vues rendues

Dix PNG RGB opaques, rendus dans la source rouverte avec Cycles et OptiX. L’inspection couvre le cadrage du pied entier, le blanc des fonds, l’éclairage et la lisibilité des organes. Les champs sont les largeurs de projection orthographique.

| PNG | Résolution | Champ horizontal | Contrôle |
| --- | ---: | ---: | --- |
| [01 · Pied femelle en fructification](Vues/01-presentation.png) | 2560 × 3200 | 0,739 m | Silhouette entière en trois quarts, feuilles et ancrage. |
| [02 · Rosette végétative](Vues/02-rosette.png) | 2300 × 2100 | 0,464 m | Huit feuilles, longueurs de pétiole et collet. |
| [03 · Floraison femelle](Vues/03-floraison-femelle.png) | 2560 × 3200 | 0,739 m | Même caméra et même échelle que la présentation. |
| [04 · Feuille basale](Vues/04-feuille-basale.png) | 2360 × 1280 | 177,0 mm | Limbe sagitté, deux oreillettes et insertion du pétiole. |
| [05 · Insertions caulinaires](Vues/05-insertions-caulinaire.png) | 1880 × 2260 | 258,0 mm | Pétioles décroissants, ocréas et feuilles sessiles supérieures. |
| [06 · Panicule](Vues/06-panicule.png) | 2000 × 2400 | 294,0 mm | Rameaux, pseudoverticilles, fruit et boutons sur un seul pied. |
| [07 · Fleur pistillée](Vues/07-fleur-femelle.png) | 1960 × 1580 | 7,1 mm | Trois stigmates plumeux et deux verticilles de tépales. |
| [08 · Fruit](Vues/08-fruit-valves.png) | 2030 × 1820 | 9,1 mm | Pédicelle, valves et enveloppe de l’akène. |
| [09 · Valve isolée](Vues/09-valve-macro.png) | 1740 × 1750 | 6,1 mm | Contour suborbiculaire, petites nervures et granule basal. |
| [10 · Ancrage](Vues/10-collet.png) | 2250 × 1560 | 209,5 mm | Rhizome court, racines et départ de la hampe. |

## Données de placement à confirmer

Prairie fraîche ou lisière ouverte, hors eau libre. Le portrait suisse décrit les prairies grasses, de l’étage collinéen au subalpin, avec les indices Landolt **H 3w, L 4, R 3, T 3+, N 4**. Mesurer sur station l’humidité selon la saison, les périodes d’engorgement, le pH, le substrat et la température. Relever l’étendue du rhizome et dater séparément la floraison femelle et la maturation des valves. [Info Flora, écologie](https://www.infoflora.ch/fr/flore/rumex-acetosa.html#ecologie)

Empreinte SHA-256 de la source contrôlée<br>
`4a80f749e959f3ade8664745b9753ea80e2288a3ace59b5940b381ed9ca3e6b7`
