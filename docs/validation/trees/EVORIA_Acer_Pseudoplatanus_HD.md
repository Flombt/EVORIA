# Contrôle qualité · EVORIA_Acer_Pseudoplatanus_HD

Maître MODEL_ONLY inspecté dans Blender 5.2.1 LTS, fermé puis rouvert depuis la bibliothèque centrale. L’ajout de la seule collection d’asset dans un document vierge, son enregistrement et sa réouverture ont reproduit la population, les 16 formes et les quatre commandes. Les cinq fichiers consultés en lecture seule ont conservé leur empreinte SHA-256. [Maître Blender](<../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Acer_Pseudoplatanus_HD.blend>) · [Rapport technique](../../art/trees/sycamore-hd/RAPPORT_TECHNIQUE.md)

## Canopée

Quatre azimuts ont été examinés en matériau, ainsi qu’une vue en plongée, une vue à hauteur des yeux sous la canopée et sa contre-épreuve en lumière arrière. Les masses se recouvrent, avec des ouvertures principalement aux étages bas où elles permettent de lire les charpentières. Le point de vue change la répartition des lobes du houppier. Le dessous présente une continuité de couverture au-dessus des fourches.

| Vue horizontale | Couverture projetée du vert |
|---|---:|
| 1 · Front | 93,0 % |
| 11 · Côté | 92,2 % |
| 21 · Opposée | 95,8 % |
| 31 · Autre côté | 95,3 % |

La mesure divise le nombre de pixels verts par la largeur comprise entre le premier et le dernier de ces pixels sur chaque ligne de la couronne. Le masque sélectionne G − R ≥ 6, G − B ≥ 5 et G ≥ 37, avec au moins cinq pixels par ligne. Sur les cadrages comparés, le cembro donne 89,6 et 90,5 % et le pin à crochets 91,4 et 91,8 %. Le cadrage varie selon la hauteur et la silhouette du sujet. Le rapport est un indice d’ouverture projetée sensible à la couleur. La vue en plongée donne 97,8 % et la vue sous le couvert 91,0 % avec le même masque. [Contrôle du cembro](EVORIA_Pinus_Cembra_HD.md) · [Contrôle du pin à crochets](EVORIA_Pinus_Uncinata_HD.md)

## Attaches, feuilles et lumière

| Mesure | Résultat dans le graphe évalué |
|---|---:|
| Feuilles en volume | 346 636 |
| Nœuds à deux feuilles instanciés | 173 318 |
| Variantes géométriques constatées dans la couronne | 16 |
| Pousses instanciées, depuis douze prototypes | 22 389 |
| Axes annuels instanciés | 56 069 |
| Longueur des limbes des prototypes, avant variation d’instance | 115,75 à 185,58 mm |
| Écart vertical maximal sur le profil d’un limbe, par prototype | 14,97 à 46,47 mm |

Les seize limbes sources sont des maillages fermés distincts. La vérification des 93 paires des prototypes a mesuré un contact entre chaque pétiole et le rameau. Le plus grand écart mesuré entre un centre de capuchon de pétiole et le sommet d’insertion à la surface du limbe est de 0,358 mm. Il correspond au relief local autour de l’attache. Les 22 389 insertions des pousses ont été sondées sur le bois évalué.

Les vues montrent le rameau et ses pétioles opposés, le recto complet, les nervures à environ 8 cm et le verso éclairé à travers le limbe. Une mesure dans la zone centrale du verso, à source et exposition fixes, donne une moyenne du canal vert de 85,0 sur 255 avec le réglage d’auteur, 82,2 avec la transmission coupée et 84,9 au retour. L’écart mesuré est modeste dans ce cadrage. Le profil de dentelure reste perceptiblement polygonal par endroits au plus fort grossissement.

## Fût, charpentières et collet

- **Écorce et fissures.** Inspection à 38,3 cm sous deux rasantes opposées et à 7,1 cm en Solide. Les retraits plus chauds, les bourrelets et les lèvres se lisent par la géométrie et les ombres. Le fût porte 97 lèvres d’écaille. Sous 2 m, le déplacement géométrique absolu médian est de 4,21 mm et le 95e centile de 14,94 mm. Les extrema signés sont −35,19 et +19,66 mm. À 7,1 cm en Solide, la tessellation des pentes d’écaille reste visible.
- **Continuuité.** Le maillage soudé est une composante fermée avec 3 390 974 sommets et zéro arête non-manifold. Huit départs charpentiers, 43 branches secondaires et sept axes racinaires sont soudés. L’emplanture a été examinée à environ 1,87 m avec le bois supérieur et les feuilles en contexte.
- **Implantation.** Axe Z vertical et collet à l’origine en mètres. Aux points sondés de six racines affleurantes, le sommet est à 0,025–0,245 m et la face inférieure sous Z = 0. Le septième axe est enterré au point sondé. Toutes les pointes réintègrent le sol. La masse enterrée est visible dans l’aperçu isolé pour contrôler le volume d’implantation.
- **Dimensions.** Hauteur au-dessus de l’origine de 23,441 m, emprise de 20,188 × 17,077 m, diamètre moyen du fût à 1,30 m de 0,939 m.

## Contrôles de réutilisation et charge

| Essai | Pousses évaluées | Feuilles évaluées |
|---|---:|---:|
| Réglage d’auteur | 22 389 | 346 636 |
| Couverture à 0,50 | 22 389 | 148 034 |
| Rameaux fins à 0,40 et Couverture à 1 | 14 498 | 224 550 |
| Retour aux valeurs d’auteur | 22 389 | 346 636 |

À 0,77 sur **Jeunes feuilles**, 306 112 occurrences utilisent une variante jeune, contre 121 224 au réglage d’auteur. À 0 sur **Microrelief**, l’entrée du groupe de matière évalué est à 0. La réouverture du maître et de la collection autonome a confirmé ces comportements. Le modèle a zéro image et zéro bibliothèque liée.

La couronne représente environ 416 millions de triangles si toutes ses occurrences sont comptées individuellement. Les prototypes et les placements restent partagés. Le parcours des angles et des lumières au niveau d’auteur a donné un pic de mémoire résidente de 8 066 Mio pour Blender. La RTX 5070 Ti Laptop est passée de 3 904 à 9 932 Mio de mémoire vidéo utilisée au niveau du périphérique, autres applications incluses. Le fichier comprimé livré pèse 281 752 470 octets. Le catalogue conserve l’état `Visual Review` pour la revue artistique du nouveau taxon.
