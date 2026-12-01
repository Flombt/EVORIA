# Émergences, ruisseaux et petits chenaux

## Sources et résurgences

1. Rechercher une origine hydrogéologique cohérente au point de sortie. Lier fissure, contact, bloc, substrat perméable ou racine en réutilisant les supports utiles. Distinguer sortie réelle, collecte, suintements et masque humide.
2. Dimensionner le filet avec débit, largeur et vitesse dans la zone utile de la coupe. Modéliser l’aire de collecte et la règle de répartition s’il y a plusieurs filets. Une cuvette utilise le bilan de stockage et la loi de seuil.
3. En Blender, animer film ou gouttes qui descendent, avec géométrie de support minimale. Montrer à même point de vue la provenance au substrat et la récupération en aval. Réserver un domaine volumique à une émergence ou un impact qui gagne à être résolu. Valider à régime stabilisé ou identifier la transition.
4. Mettre dans la source (Q, A, v, η), ancrages d’émergence, contact humide, port aval lorsqu’il y a un chenal et état sec si pris en charge. Qualifier les sorties à deuxième cote ou débit.

## Ruisseaux et rigoles

1. Construire plusieurs coupes le long d’une spline métrique (lit, eau, berges et emprise). Exposer largeur, pente, profondeur, débit, vitesse de section, rugosité de fond, sens et agitation locale. Maintenir une direction continue aux interfaces. Dans les courbes, mesurer la largeur perpendiculairement à l’axe et conserver la distance en mètres pour l’advection et la taille des motifs. Un changement de largeur ou de courbure recalcule les champs, les sections et les coordonnées utiles.
2. Pour une pente douce, interpoler surface et fond et inspecter en coupe. Aux blocs, racines et seuils, séparer physique de l’obstacle et champ de l’eau. Résoudre, approximer et tester avec traceurs les zones de contournement, d’arrêt relatif et de reprise. Localiser variation de surface et turbulence d’après l’espace humide. Pour les petits filets et le film sur roche, choisir une méthode locale.
3. Composer l’optique avec le fond réel (sable, gravier, galets, roche, racines) ou un témoin simple. La profondeur et le trajet optique doivent expliquer la visibilité du fond. Les matériaux procéduraux conservent leur échelle lors de la déformation. Les détails de surface suivent les conditions de vent ou le champ sans se substituer au mouvement du fluide.
4. Comparer une vue 3D du module isolé avec sa pose entre un précédent et un suivant si disponibles. Relever niveaux, sections, vitesses et phase, inspecter dessus et profil. Le modèle d’étiage, de pluie et de temporarité vient du [bilan hydrologique](../hydrology/network-and-states.md).

[Ports](../modular/ports-and-profiles.md) · [Animation](../animation/blender-and-runtime.md) · [BRGM, sources](../sources.md#brgm)
