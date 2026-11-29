# Neige, givre, glace et charge des branches

## Distinguer les matières et le support

| Phénomène | Distribution et rendu |
|---|---|
| Neige déposée | Masque selon orientation vers le haut, exposition et rétention. Volumes saillants en géométrie ou relief sur grosses branches, contreforts et racines. |
| Flocons retenus par rameaux ou aiguilles | Petites accumulations et variantes de cluster. Garder les intervalles et le port de la couronne. |
| Givre | Motifs fins ou cristaux en zones exposées et selon conditions du scénario. Produire un signal rude et anisotrope si la référence le montre. |
| Glace ou verglas | Film ou enveloppe translucide, spéculaire et épaisseur cohérentes avec la forme. Les stalactites s’attachent aux sources de goutte. |
| Fonte | Diminution du volume solide, mouillage puis gouttes au point bas, révélation progressive de matière et retour élastique si prévu. |

Pilote un masque d’accumulation en espace monde à partir de normales non bruitées, vent et protection. La dérive poudreuse peut remplir certaines poches et en dégager d’autres. Les orientations changent pendant la flexion. Évite de recalculer un masque d’accumulation instantanément à chaque oscillation. Fais évoluer le stock dans le temps et échantillonne la pose du support au moment du dépôt.

## Approximer la flexion de charge

La charge de neige, fruits, glace ou eau peut produire une flèche lente. Un modèle de poutre encastrée, pour une charge ponctuelle `F` en extrémité et un petit déplacement, donne `δ ≈ F L³/(3 E I)` avec longueur libre, module et moment quadratique de section. Pour une branche réelle, varie géométrie et distribution, puis calibre une courbe bornée de changement de pose. La formule oriente les proportions plutôt que de prédire les ruptures. Pour un scénario important, crée des variantes de branche chargée, allégée et éventuellement cassée. [Vent et charges](tree-wind-simulation.md) · [Transitions de phase Evoria](../../evoria-advanced-fluid-engineering/references/phase-transitions.md)

Observe rameau, couronne et sol au début, au pic et à la fonte. Vérifie continuité des zones déposées, restitution d’eau si simulée, mouvement plus lent des axes porteurs et coût de rendu. [Écorce](bark-materials.md) · [Atelier et essais](tree-laboratory.md)
