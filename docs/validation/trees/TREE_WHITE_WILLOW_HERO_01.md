# TREE_WHITE_WILLOW_HERO_01 · Rapport

Revue du 29 novembre 2026 sur Blender 5.2.1 LTS et Unity 6000.6.2f1 avec HDRP 17.6.0. Poste Windows équipé d’une GeForce RTX 5070 Ti Laptop 12 Go, d’un Core Ultra 7 255HX et de 32 Go de mémoire. [Fiche botanique](../../art/trees/TREE_WHITE_WILLOW_HERO_01.md) · [Procédure](../../art/trees/WILLOW_PIPELINE.md)

## Silhouette et inspection Blender

Les axes ont été inspectés en face, profil, arrière, dessus et depuis un repère de 1,70 m. La branche côté terre s’écarte davantage après la première revue. Le fût légèrement incliné et les charpentières ascendantes gardent leur lecture. La branche basse côté eau porte les retombées les plus marquées.

| Constat | Correction appliquée |
|---|---|
| Houppier trop clairsemé sur le premier rendu d’ensemble | Redistribution de pousses latérales par axe et ajout de rameaux alternes dans les silhouettes d’atlas. |
| Taches en damier à 20 cm sur les limbes | Séparation des deux faces à 0,28 mm et transparence des faces internes dans Cycles. Le deuxième macro montre le recto et le revers continus. |
| Larges plaques répétées sur le tronc et fracture trop étendue | Furrows plus longitudinaux, amplitude de normale réduite et fracture ramenée à environ 51 cm. |
| Retombées de la branche basse jusque dans l’eau, pointe d’une racine limite haute | Courbure retouchée en bas de couronne. Le dernier axe de cette racine plonge de 9 cm supplémentaires. |

L’écorce reçoit un relief géométrique sur la sculpture et des cartes tangentes sur les maillages de jeu. Les feuilles proches ont une nervure, deux faces, une courbure et une marge dentée. Les cinq limbes et les trois états de chaton sont accessibles comme modules Blender. Les vues de revue utilisent Cycles et OptiX.

## Export et contrôles géométriques

Le contrôle des FBX examine les triangles d’aire inférieure ou égale à `10^-11 m²`, les coordonnées finies et les UV. Le pivot est au collet. Le plan de coupe, la pente et le sol plat utilisent le même repère. Les racines portent des repères de contact lisibles dans Unity. Les organismes et les organes saisonniers sont rendus par des groupes de visibilité proches.

## Intégration HDRP

Le laboratoire possède trois coupes de terrain et un témoin visuel d’eau. Son HDRP Asset indique `supportWater = 0`. La montée et la descente du témoin permettent de revoir la partie émergée des racines. Courant, réfraction et caustiques seront à qualifier avec une surface du système d’eau du projet. L’humidification modifie la couleur et la microbrillance.

## Comparaison et points de revue

Le chêne de référence a un fût de 2,25 m et une couronne d’environ 27,5 × 26,1 m. Le saule utilise des axes plus minces, une ramification plus souple et des limbes allongés au revers clair. La racine partiellement immergée donne un point de contact propre à la berge. [Revue du chêne](TREE_OAK_HERO_01.md)

Les prochaines revues doivent juger la densité du houppier dans un vrai parcours à travers le biome, la finesse des lèvres de la fracture en macro et la stabilité des découpes sous vent en contre-jour. Les dépôts de neige et un ruissellement visible disposent de données de surface à raccorder aux systèmes environnementaux.
