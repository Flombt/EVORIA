# Construire des sols, coupes et sentiers

Définir l’emprise en mètres, la texture mesurée ou choisie, profils visibles, couverture organique et conditions d’accès. Caler les plus grandes différences de hauteur au terrain avant de produire un matériau. Le [guide pédologique](../geology/soils-and-deposits.md) fournit le vocabulaire.

| Livrable | Construction | Preuve |
|---|---|---|
| Matière de couverture | Générer ou scanner un coupon, séparer matériau minéral, organique et épaisseurs. Mettre vraie géométrie sur feuilles, racines et clastes du premier plan qui en ont besoin. | Zénithal et rasante à échelle commune. Transition des grands détails vers normal et height visible en marche. |
| Patch proche | Construire une masse continue et contours découpés. Régler bord géométrique, matrice et quelques débris mis en place. Stabiliser les marges indépendantes pour la tuile. | Deux pièces jointes, vue en contre-plongée et mesure du rendu au sol. |
| Coupe de berge ou talus | Extruder une coupe de pédon à épaisseurs variables. Continuer les frontières sur plusieurs faces et inclure poches et pierres héritées du C. Garder racines en assets distincts. | Relier la coupe au paysage, à la rive et à la source de sédiments. Inspecter limites et structure avec repère vertical. |
| Sentier naturel | Reproduire relief, tassement, densité par zone et drainage avant les matériaux. Décorréler centre de passage, marge et canaux de ruissellement. Préserver racines et socle en place. | Bord à 10–30 cm, marche et vue longue, niveau humide et surface sèche. |

Pour des tuiles continues, partager origine en mètres, échelle de déplacement et valeurs de bords. Stocker le champ de hauteur géométrique à la résolution dont les coutures ont besoin puis cuire les détails fins. Aux marges, réutiliser les coordonnées communes ou faire suivre la même transition de hauteur au terrain. Faire le test sur au moins deux tuiles après bake et compression. Éviter les bandes d’AO aux bords en inspectant passes de normales et d’ombre.

Pour un sentier, évaluer sur pente et en travers. Du centre vers la forêt, diminuer compaction et exposition de terre en présence d’indices de passage, augmenter couvert irrégulier, ajouter petites poches si crédibles. Faire s’écouler les rigoles vers un point bas. Une empreinte ancienne constitue un décor conditionnel figé, avec degrés d’effacement variables. Choisir la collision à partir des macros du parcours. Les grains et feuilles sont des détails de rendu.

Pour une berge humide, séparer couche de dépôt et indication d’horizon. L’eau sous-cave seulement si la forme et l’échelle le permettent dans la scène d’essai. Affecter à la berge les masques d’humidité du fournisseur et tester états avant/après illumination. [Mélanges de terrain](../materials/terrain-blends.md) · [Transitions RG-19 à RG-23](../validation/scenarios.md#rg-19)
