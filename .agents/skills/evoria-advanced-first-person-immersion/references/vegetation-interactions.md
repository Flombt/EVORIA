# Végétation proche du regard et contacts souples

## Attribuer le contact au bon système

Le moteur publie volume balayé, vitesse et pose du corps invisible. La végétation sélectionne les plantes réactives et produit la déformation avec son ancrage, son amortissement et sa résistance. La caméra reçoit le signal pour la lisibilité ou le son. Distingue le tronc solide, une branche rigide, le feuillage souple et des herbes traversables. Le masque de collision de la caméra doit correspondre aux solides réellement visibles. [Collisions](collision-management.md) · [Végétation Evoria](../../evoria-vegetation-engineering/SKILL.md)

Pour herbes, fougères et feuilles souples, applique un champ de réaction local en espace monde ou une petite liste de volumes d’interaction. Borne l’influence à la zone du contact, garde les tiges ancrées et relâche le déplacement dans le temps. Harmonise le champ avec le vent dans les shaders du feuillage. Une approche par instance ou par champ groupé est préférable si le parcours touche beaucoup de feuilles. Pour une branche importante, un volume physique simplifié et une réponse animée peuvent suffire. Réutilise les bornes de déformation pour le culling. [HLSL Evoria](../../evoria-hlsl-graphics/SKILL.md)

## Prévenir les occultations subites

1. Observe depuis la pose finale, en rotation et lors du passage sous une branche. Un leaf card peut remplir l’écran lorsque l’eye plane croise son maillage. Vérifie d’abord le rayon de la zone de contact, la hauteur et l’angle de regard et la quantité de déformation visible.
2. Pour une feuille souple, donne priorité à une déformation locale et une marge de caméra. Un fondu de proximité localisé peut compléter le contact avec faible rayon, transition définie et prise en compte des passes visibles. Vérifie ombres, profondeur, TAA, autres caméras et mode photo avec les mêmes matériaux.
3. Garde la densité de végétation à l’échelle du parcours. Réserve le fondu aux feuilles qui masquent effectivement le regard. Pour arbre ou rocher solide, traite la collision ou la géométrie au lieu d’éteindre le décor.
4. Publie quelques événements de frottement à l’audio selon vitesse relative, matière et densité locale. Grouper les contacts voisins donne un son plus lisible dans une traversée de fougères. Ce canal reste optionnel et ne simule ni corps visible ni équipement.

Teste herbes hautes, grand tronc, fougères et branche sous deux directions de vent et deux vitesses d’approche. Vérifie absence de feuille couvrant tout l’écran, silhouette du feuillage qui revient à sa pose, contact crédible et coût de dessin des cartes. [Événements](environmental-camera-events.md) · [Qualité temporelle](camera-performance.md)
