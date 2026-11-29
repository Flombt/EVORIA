# Poussière, sable, cendres et pollen

## Définir origine, trajectoire et profondeur

Les particules ont une source dans le paysage et une réponse au vent, à la gravité ou aux remous. Utilise classes de taille, durée et vitesse pour séparer poussière fine, sable transporté, cendre, pollen, graines, débris organiques et feuilles. Les petites particules suivent plus le champ d’air et la diffusion locale. Les grains ou débris plus lourds peuvent se déplacer près du sol, rebondir ou suivre une trajectoire balistique. Calibre à partir des indices visibles, par exemple retrait d’une rafale, dépôt local ou disparition derrière un obstacle.

| Effet | Organisation |
|---|---|
| Pollen et graines | Émission localisée près de végétation, faibles densité, contrastes et vitesses. Voir les trajectoires en contre-jour et laisser le paysage lisible en mouvement. |
| Poussière ou cendres | Source d’impact ou panache, traînée et dépôt selon vent. Distinguer le panache qui monte d’un nuage qui avance près du sol. |
| Sable et tempête | Transport près du sol et voiles plus distants, portée lumineuse réduite progressivement, relief ou abri structurant la masse de particules. |
| Débris plus grands | Quelques silhouettes avec rotation, collisions ciblées et atténuation à l’approche de la caméra, avec continuité dans le monde. |

## Éviter l’obstruction de premier plan

Choisis un rayon proche et un fondu en profondeur, sans laisser un billboard traverser l’œil et recouvrir l’image. Conserve les particules en monde lors du déplacement du joueur et redistribue les émissions à l’extérieur de la zone visible. Les bornes de VFX Graph couvrent les rafales plausibles pour éviter un culling brutal. Une collision par profondeur a les limites de la vue. Pour un abri déterminant, préfère une occlusion spatiale ou une collision simplifiée stable. [VFX Graph Evoria](../../evoria-vfx-graph/SKILL.md)

Associe la réduction de visibilité d’une tempête à un brouillard ou un volume gradué, à l’éclairage et aux indices distants. Un niveau de confort peut baisser les instances proches tout en conservant des indices de navigation. Fige exposition et vent, puis compare face et dos au soleil, immobile et en déplacement vers l’abri. Mesure nombre visible/capacité, surdessin, durée du volet d’occlusion et la visibilité après le passage. [Gaz et volumes Evoria](../../evoria-advanced-fluid-engineering/references/gaseous-fluids.md) · [Brouillard](fog-atmosphere.md)
