# Potamot nageant | Contrôles de la planche et de la source

*Potamogeton natans* L. · Potamogetonaceae · `flora-potamogeton-natans` · Entrée EVORIA 08.114  
Étude du 30 novembre 2026 · [Planche botanique](Planche_Potamot_nageant.pdf) · [Source Blender](FLORA_POTAMOGETON_NATANS_BLOCKOUT_01.blend)

## Traits vérifiés, stades et échelles

- Le nom accepté au rang d’espèce et la famille correspondent à la fiche EVORIA. La requête stricte `species/match` sur *Potamogeton natans* dans Plantae renvoie `EXACT` et la clé **5301147**. [GBIF Backbone Taxonomy](https://api.gbif.org/v1/species/5301147) · [Kew, Plants of the World Online](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:208872-2)
- Le portrait suisse documente une tige atteignant **2 m de longueur**, des limbes flottants jusqu’à **10 cm**, environ **2 à 2,5 fois** plus longs que larges, une articulation jaunâtre et un limbe coriace. Le pédoncule atteint **10 cm**, l’épi **8 cm** et les carpelles **4 à 5 mm**. La floraison de référence est **juillet à août**. [Info Flora / Flora Helvetica 2018](https://www.infoflora.ch/fr/flore/potamogeton-natans.html)
- La flore nord-américaine décrit le rhizome, des phyllodes linéaires à marge entière de **9 à 20 cm × 0,7 à 2,5 mm**, **17 à 37** nervures sur les limbes flottants, et des épis de **25 à 50 mm**. Le Burke Herbarium décrit **10 à 12** verticilles. [Flora of North America et Burke Herbarium](https://burkeherbarium.org/imagecollection/taxon.php?Taxon=Potamogeton+natans)
- Les deux formes foliaires sont documentées pour l’espèce. Flora Helvetica situe la disparition des phyllodes à la floraison. L’état de coexistence avec épi en bouton est une pose de transition du blockout. Les dates, la durée de coexistence et la proportion de phyllodes persistants sont à relever sur un témoin local. [Flora Helvetica](https://www.infoflora.ch/fr/flore/potamogeton-natans.html) · [Flora of North America](https://burkeherbarium.org/imagecollection/taxon.php?Taxon=Potamogeton+natans)

| Témoin | Stade, date et provenance | Échelle et crédits |
| --- | --- | --- |
| MW0215140 | Adulte feuillé avec base et racines visibles. Spécimen collecté par V. Vekhov le 8 août 1947 près de Timochkino, région de Moscou. | Règle originale graduée au cm. Moscow Digital Herbarium, éd. A. P. Seregin. [Notice et numérisation](https://plant.depo.msu.ru/open/public/en/item/MW0215140) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `Potamogeton natans sl22.jpg` | Revers d’une feuille flottante développée et articulation claire. Stefan.lefnaer, 19 août 2018, étang à l’ouest de Streitdorf, Basse-Autriche, vers 200 m. | Mire originale de **10 mm**. [Notice Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Potamogeton_natans_sl22.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `Potamogeton natans sl20.jpg` | Phyllode isolé. Stefan.lefnaer, 19 août 2018, même étang. Stade du pied entier à préciser. | Photographie citée par lien. Échelle physique à relever sur un témoin. [Notice Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Potamogeton_natans_sl20.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |

Notices et droits consultés le 30 novembre 2026. La planche reproduit les deux premiers témoins avec leur cadrage et leur échelle d’origine.

## Choix de modélisation

Trois états du même pied, seed **11429**, sont accessibles aux repères **1**, **25** et **50** de la chronologie. Les maillages s’éditent par organe, avec l’origine locale à leur insertion. La tige principale se prolonge par deux rameaux et un pédoncule. Le rhizome et la tige basse sont communs aux trois états. La répartition radiale des sept limbes, les teintes olive, l’extension racinaire et la préservation de deux phyllodes à la transition sont des choix d’étude.

| Repère Blender | État | Organes principaux | Z maximal depuis le pivot | Maillages visibles | Triangles évalués |
| --- | --- | --- | ---: | ---: | ---: |
| 1 | Jeune immergé | 6 phyllodes | 0,336 m | 49 | 78 514 |
| 25 | Coexistence | 7 limbes, 2 phyllodes et 1 épi en bouton | 0,553 m | 67 | 177 908 |
| 50 | Floraison | 7 limbes et 1 épi fleuri | 0,562 m | 63 | 180 964 |

- En floraison, les rapports longueur/largeur mesurés des sept limbes s’étendent de **2,09 à 2,33**. Le limbe témoin L02 mesure **93,7 × 43,5 mm** avec un pétiole de **141,4 mm** et une bande d’articulation de construction de **8,6 mm**. Les limbes ont une légère cambrure. Le matériau garde une transmission nulle et un reflet de surface modéré.
- Le phyllode de la vue 07 a pour cotes de construction **165 × 2,44 mm**. L’épi de **45,3 mm** comporte **11** verticilles et **43** fleurs ou boutons figurés. Son pédoncule suit un axe de **96,0 mm**. 
- L’axe du rhizome mesure **18,8 cm** sur sa courbe. L’étendue, les nœuds et les racines figurés gardent un statut d’hypothèse morphologique à vérifier sur coupe locale.

## Réouverture de la source Blender

Fichier livré rouvert avec **Blender 5.2.1 LTS** (`9e2066aef7ef`). La scène **Potamot nageant · studio blanc** s’ouvre sur **01 · Studio trois quarts** au repère 50, unités métriques à l’échelle 1 et Z vertical. Le plan blanc mat est sous les racines à **Z = -0,064 m**. La principale diffuse de **16,2 W**, le remplissage de **5,9 W** et le contre-jour de **7,0 W** appartiennent au studio. Le compositeur produit le blanc opaque et conserve l’ombre de contact du plan.

- **Ancrage.** `ANCRAGE · fond` à **(0, 0, 0) m**. Intersections de surface vérifiées à la jonction rhizome-tige et aux sept jonctions pétiole-limbe. Une translation de **(+83, -59, +24) mm** a entraîné le rhizome, la tige, le pétiole témoin et son limbe. Erreur maximale **0,02 µm**. 
- **Maillages.** Sur les trois états, zéro triangle dégénéré et zéro arête ouverte ou partagée par plus de deux faces dans les maillages évalués. Les matériaux et les données de nervation restent dans la source. 
- **Export.** Aller-retour glTF de contrôle à la pose de floraison, à partir de `POTAMOGETON NATANS · EXPORT`. Les **63** maillages réimportés correspondent aux noms du sujet évalué et sont parents du pivot à l’origine. Le plan, les appareils et les lumières appartiennent à la collection Studio. Pour reproduire cet export, sélectionner le pivot et les organes affichés, puis activer dans glTF **Selected Objects**, **Apply Modifiers** et **Use Current Frame**. 
- **Commandes d’édition.** Le texte Blender `EVORIA · Lire le blockout` repère les états, caméras et calques de vue. Choisir la caméra, le repère et la résolution de la vue. Activer son calque de vue pour le rendu et le choisir sur `Render Layers` dans le compositeur. Les vues 02 et 03 reprennent la caméra 01. 

## Champ d’eau commun aux nénuphars

Contrôle numérique de type **FL-16**, avec un échantillonneur commun au potamot et à deux disques tangents qui représentent les limbes témoins de *Nymphaea alba* et de *Nuphar lutea*. Chaque scénario utilise le même champ `surface_z(x,y) = h + pente_x*x + pente_y*y` dans le repère du fond. Les centres des disques et quatre points à 0,10 m de leur centre suivent la tangente locale. Les hauteurs des sept limbes du potamot sont mesurées sur les sommets évalués dans le fichier rouvert. La flexion est un déplacement latéral de contrôle au sommet. Les valeurs sont des paramètres d’essai, à raccorder au fournisseur de surface du jeu.

| Pose | Temps d’échantillon | Niveau au pivot | Pentes X / Y | Flexion X / Y | Écart max. des limbes | Base de l’épi au-dessus de l’eau |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Calme | 0 s | 0,465 m | 0,000 / 0,000 | 0 / 0 mm | 1,92 mm | 51,8 mm |
| Baisse | 10 s | 0,411 m | 0,024 / -0,036 | 13 / -9 mm | 1,92 mm | 51,8 mm |
| Hausse | 20 s | 0,526 m | -0,042 / 0,022 | 30 / 15 mm | 1,92 mm | 51,8 mm |
| Retour | 30 s | 0,465 m | 0,000 / 0,000 | 0 / 0 mm | 1,92 mm | 51,8 mm |

L’écart maximal du potamot est de **1,92 mm**, qui correspond au relief des limbes autour de l’interface. Les disques tangents suivent le champ à une précision submicrométrique. Sur les quatre poses, le rhizome et les racines ont **0 mm de déplacement mesuré** et les huit raccords contrôlés restent en contact. Le retour reproduit la pose initiale. La flexion et les longueurs utiles sous courant restent à calibrer en station.

## Comparaison avec le potamot crépu

| Caractère | *P. natans* | *P. crispus* |
| --- | --- | --- |
| Feuillage à la surface | Limbe ovale coriace, entier, à long pétiole dont l’apex présente une articulation pâle. | Feuillage entièrement submergé. |
| Organe immergé | Phyllode linéaire entier, **0,7 à 2,5 mm** de largeur dans le traitement nord-américain. | Limbe sessile, semi-embrassant, à marges fortement ondulées et finement dentées. **5 à 15 mm** de largeur dans la flore de Nouvelle-Galles du Sud. |
| Épi | Cylindrique, dense. Épi de **45,3 mm** dans le blockout. | Épi lâche et pauciflore, d’environ **2 cm** dans le portrait suisse. |

Le profil de la vue 04 et les vues 05 à 07 permettent de contrôler le plan des limbes, la forme du pétiole et la marge entière du potamot nageant. [Info Flora, P. crispus](https://www.infoflora.ch/fr/flore/potamogeton-crispus.html) · [Royal Botanic Garden Sydney, P. crispus](https://plantnet.rbgsyd.nsw.gov.au/cgi-bin/NSWfl.pl?lvl=sp&name=Potamogeton~crispus&page=nswfl)

## Vues rendues

Neuf PNG RGB opaques rendus avec Cycles et OptiX depuis la source rouverte. Contrôle du blanc aux coins, de l’absence de décor dans les cadres, de la silhouette entière en présentation et de la lisibilité des détails. La largeur de champ est celle de la projection orthographique.

| PNG | Résolution | Champ horizontal | Contrôle visuel |
| --- | ---: | ---: | --- |
| [01 · Floraison en trois quarts](Vues/01-presentation.png) | 2560 × 3200 | 0,542 m | Silhouette complète et ombre de contact. |
| [02 · Jeune immergé](Vues/02-jeune-immerge.png) | 2560 × 3200 | 0,542 m | Apex et six phyllodes. Cadrage commun avec 01 et 03. |
| [03 · Coexistence](Vues/03-coexistence.png) | 2560 × 3200 | 0,542 m | Deux phyllodes bas, limbes de surface et boutons. |
| [04 · Profil de la surface](Vues/04-profil-niveau.png) | 1840 × 2300 | 0,588 m | Limbes presque dans le même plan, épi au-dessus. |
| [05 · Limbe flottant](Vues/05-limbe-flottant.png) | 2350 × 1400 | 151,0 mm | Marge entière, base subcordée et nervures longitudinales. |
| [06 · Articulation](Vues/06-articulation.png) | 2190 × 1460 | 36,5 mm | Revers de la jonction et transition jaune olive. |
| [07 · Phyllode](Vues/07-phyllode-immerge.png) | 2350 × 900 | 201,0 mm | Profil linéaire étroit et extrémité arrondie. |
| [08 · Épi fleuri](Vues/08-epi-floraison.png) | 1730 × 2250 | 60,0 mm | Axe cylindrique, fleurs et boutons apicaux. |
| [09 · Ancrage](Vues/09-ancrage.png) | 2400 × 1510 | 241,0 mm | Rhizome, radicelles et départ de la tige. |

## Placement et mesures à confirmer

Le taxon s’implante au fond en bassin et en eaux lentes ou tranquilles. Le portrait suisse couvre les étages collinéen à subalpin, avec les indices Landolt **H 5vw, L 4, R 3, T 3+**. L’échantillon studio à **0,465 m** sert à régler l’étude. La profondeur de production reste une mesure de station. [Info Flora, écologie](https://www.infoflora.ch/fr/flore/potamogeton-natans.html#ecologie)

À relever sur un témoin identifié et avec une échelle dans le plan de coupe, la continuité et la profondeur du rhizome, la position des émetteurs de racines, la chronologie de coexistence, le débattement des limbes et la longueur des pétioles. Mesurer aussi la profondeur, le courant, le substrat, le pH et la température pour établir le profil de placement.

Empreinte SHA-256 de la source contrôlée  
`7cf53c3270c5c429a90d0fbe0063ec733febd62fe1d17986965d19928c49bcda`
