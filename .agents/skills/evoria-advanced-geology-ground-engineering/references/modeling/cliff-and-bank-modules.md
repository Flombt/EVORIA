# Affleurements, dalles, ravins et berges

Commencer avec le relief et ses sections. Identifier surfaces accessibles, limites du terrain hauteur unique, plans structuraux, eau et zones de transition. Conserver un repère métrique et un repère de fabrique pour chaque ensemble. Dessiner les sections visibles en premier et vérifier le raccord avec hauteur d’œil, trajet et sous-face.

1. Définir un kit minimal — pièce principale, angles nécessaires, terminaison, pied et transition vers terrain. Pour une dalle, conserver continuité entre bloc et massif. Pour une corniche, la sous-face et le volume de support sont de la vraie géométrie.
2. Attribuer à chaque pièce une zone de couplement, un plan de recouvrement et des valeurs de joint aux bords. Ancres cohérentes d’une pièce à l’autre. Autoriser recouvrement caché quand cela ne double ni surface visible ni collision. Tester deux pièces avec paramètres opposés avant de livrer des variantes.
3. Partager échelle, coordonnées de matériau et orientation des couches. Modifier pierre, terre et masque de couture avec la même frontière de hauteur. Vérifier mipmaps et normals après bake, puis par pièce au LOD concerné.
4. Publier aux fluides les sections du chenal, datum vertical, position de la lèvre, point de résurgence, obstacles et sortie aval. Tester leur connexion sans laisser la matière du rocher calculer sa propre eau. Pour un ressaut, conserver le vrai profil de séparation de la lame. Pour une résurgence, conserver une ouverture inspectable et confirmer le gradient aval au terrain.
5. Décomposer collision selon accessibilité. Le surplomb peut exiger plusieurs proxies pour préserver le vide sous la corniche. En berge, garder collision de sol et racines principales si nécessaire. Définir les zones où le joueur circule avec le propriétaire de la carte.
6. Rejouer parcours et ombres en mouvement. Dimensionner le culling par secteur des modules et garder les jointures du gros volume au LOD. Grouper selon visibilité et coût observé.

Pour une berge, inclure horizons uniquement s’ils appartiennent au profil. Monter test de sous-cavage, sédiment de pied, racines séparées et niveau d’eau. Pour un ravin, reprendre les mêmes joints et matériaux du sommet et du pied, puis aligner l’éboulis selon la géométrie. [Contrats](../environment/contracts.md) · [RG-31 et 32](../validation/scenarios.md#rg-31)
