# Contrôle qualité · EVORIA_Pinus_Uncinata_HD

Contrôles du maître MODEL_ONLY sous Blender 5.2.1 LTS. Les 100 références ont été consignées avant la construction. Le modèle a été enregistré puis rouvert depuis la bibliothèque centrale. La collection d’asset a aussi été ajoutée à un fichier vierge. Cette copie a été enregistrée et rouverte avec les mêmes occurrences et les trois réglages fonctionnels. [Maître Blender](<../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Pinus_Uncinata_HD.blend>) · [Références](../../art/trees/uncinata-hd/ANALYSE_REFERENCES.md) · [Rapport technique](../../art/trees/uncinata-hd/RAPPORT_TECHNIQUE.md)

## Couronne et comparaison avec le cembro

La couronne a été examinée dans le viewport en matériau sur deux faces opposées, depuis le sol et en plongée. Les masses se recouvrent en profondeur, le vert récent se distingue par endroits et des ouvertures limitées laissent lire les bras. La flèche est resserrée et l’ovale décentré correspond à l’individu dressé du pin à crochets.

| Indice | Pin à crochets | Pin cembro approuvé |
|---|---:|---:|
| Pixels verts dans la largeur occupée par le couvert, vue 1 | 91,4 % | 89,6 % |
| Même mesure, vue opposée | 91,8 % | 90,5 % |
| Aiguilles 3D instanciées | 12 388 372 | 17 669 165 |
| Faisceaux | 6 194 186 de deux | 3 533 833 de cinq |
| Hauteur au-dessus du sol | 10,73 m | 15,72 m |

La mesure de couverture rapporte les pixels verts à la largeur comprise entre le premier et le dernier de ces pixels sur chaque ligne de l’image, dans la zone de couronne. Le masque demande G − R ≥ 6, G − B ≥ 5, G ≥ 37, et au moins cinq pixels par ligne. Le cadrage est ajusté à la hauteur de chaque arbre, avec le même éclairage de revue. Les valeurs sont un indice de remplissage projeté sensible à la couleur. La décision de densité s’appuie aussi sur les quatre vues et les gros plans. [Contrôle du pin cembro](EVORIA_Pinus_Cembra_HD.md)

## Géométrie, ancrage et matériaux

| Contrôle | Constat |
|---|---|
| Écorce | Vue à **37,4 cm** sous deux rasantes opposées. Les lèvres, zones creuses et la cicatrice se lisent par leurs ombres. Vue complémentaire en Solide à **7,0 cm**. La tessellation reste perceptible à cette distance en mode Solide. |
| Déplacements | Du sol à 2 m, médiane de 3,19 mm, 95e centile de 16,46 mm et 99e centile de 27,50 mm. Extrema signés −53,36 à +19,20 mm sur le fût. Le relief diminue avec la hauteur. |
| Fût | Une composante fermée de 2 136 987 sommets avec zéro arête non-manifold. 38 départs principaux, 35 secondaires et 16 axes racinaires soudés. 61 lèvres d’écaille rattachées. |
| Raccord | Le bras inspecté à environ 52 cm rejoint le fût dans le maillage soudé. Les vues rapprochées montrent l’amincissement et le changement de grain sur les axes de plusieurs ordres. |
| Collet | Appui observé sur le plan Z = 0. Le dessus de chacune des huit racines principales affleure aux points sondés de 2 à 43 mm. Leur face inférieure est sous Z = 0 et leurs extrémités descendent de 0,49 à 0,80 m. |
| Aiguilles et gaines | Longueur des lames sur les prototypes de 24,42 à 61,99 mm. Gaines de 12,4 à 16,5 mm. Écart maximal de 0,754 mm entre bases d’une paire. La vérification géométrique place chaque paire dans sa gaine, chaque gaine dans son rameau et les 13 105 pousses sur le bois qui les porte. |
| Organes et couleur | 97 cônes portant 5 626 écailles ancrées au rachis. Vue macro sur la face aux écussons saillants. La couronne garde deux familles de verts et un éclat peu marqué. |
| Emprise | Hauteur de 10,728 m au-dessus de l’origine. Enveloppe XY 7,318 × 7,567 m, diamètre moyen du fût à 1,30 m de 0,399 m. |
| Autonomie | Zéro image et zéro bibliothèque liée. Scènes de revue et d’auteur dans le maître. L’ajout de la seule collection d’asset dans un document vierge conserve les meshes, les matériaux et les commandes. |

## Réglages vérifiés après réouverture

| Réglage essayé | Occurrences d’aiguilles par module | Occurrences de modules de rameaux |
|---|---:|---:|
| Réglage d’auteur à 1 | 13 105 | 13 105 |
| Aiguilles à 0,50 | 6 300 | 13 105 |
| Rameaux fins à 0,40 et Aiguilles à 1 | 8 054 | 8 054 |
| Retour aux valeurs d’auteur | 13 105 | 13 105 |

Les prototypes cumulent 118 307 axes de rameaux instanciés à la valeur d’auteur. Le contrôle `Microrelief` a été amené à 0 puis remis à 1. Le groupe de matériau évalué suit ces deux valeurs.

## Passage dans le viewport

Le fichier livré est comprimé à 186 184 607 octets. Les onze vues ont été parcourues dans le viewport au niveau de détail d’auteur. Une réouverture du maître et le passage des deux vues d’ensemble ont donné un pic de mémoire résidente de 2 668 Mio pour Blender. Sur la RTX 5070 Ti Laptop, la mémoire vidéo totale utilisée est passée de 2 752 à un maximum échantillonné de 4 765 Mio. Cette mesure du périphérique inclut les autres applications. Le catalogue conserve l’état `Visual Review` pour la revue artistique du nouveau taxon.
