# Cascades · approche, lame, impact et reprise

Le premier témoin est le fluide avec son support minimal. Fixer la hauteur libre, la largeur mouillée, le débit et les cotes, puis partir d’une coupe utile et d’une mesure de mouvement. Séparer chaque région physique avec des conditions aux limites communes. Les ports externes décrivent l’entrée et la reprise d’écoulement. La lèvre et l’impact sont des interfaces internes.

| Région | Données et contrôle |
| --- | --- |
| 1. Écoulement amont | Relier cote, section, pression hydrostatique de référence si adaptée et débit entrant. Suivre un traceur avant approche. |
| 2. Accélération | Mesurer vitesse moyenne et hauteur de charge à plusieurs coupes en amont du seuil. Tenir compte de la section et de l’aval. |
| 3. Franchissement du seuil | Examiner le changement de normales, la courbure et la contraction sur le vrai profil de lèvre. Gérer les deux côtés du support et les éventuels filets. |
| 4. Détachement | Régler direction locale, épaisseur et espaces d’air. Le contour suit la lèvre et le débit. Observer le dessus, le dessous et le bord au point de décollement. |
| 5. Chute libre | Employer gravité mesurée et vitesse initiale. Vérifier trajectoire, portée, durée et effet d’un obstacle. Un cas balistique idéal sert de borne de comparaison. |
| 6. Épaisseur et largeur | Comparer les sections normales au courant. Avec une lame cohérente, l’aire de section se déduit de (Q/v) dans le domaine où cette hypothèse convient. La largeur varie avec les bords, le seuil et les filets. |
| 7. Fragmentation | Faire évoluer ourlets, stries de forme, déchirures, trous et gouttes selon les régimes. Tester un domaine local volumique si le changement de topologie ou une collision gouverne le phénomène. |
| 8. Impact | Raccorder le jet au niveau et à l’emprise du bassin. Prévoir une transition où le jet devient recirculation. Contrôler l’absence de bord coupé et de double interface. |
| 9. Turbulences | Mettre en évidence zones de recirculation, remous et propagation locale avec traceurs ou déplacement de surface. |
| 10. Écume, bulles, projections | L’impact déclenche ces effets au bon instant. L’écume advecte et se résorbe, les bulles restent dans leur phase et les grosses gouttes suivent la gravité et les collisions utiles. |
| 11. Dissipation | Contrôler la décroissance des ondes, de l’énergie et des densités en s’éloignant du pied. Utiliser un domaine de brume borné si utile. |
| 12. Reprise aval | Confronter débit et niveau de sortie au stock du bassin, aux conditions aval et aux pertes explicites. Prouver la réintégration de la surface au chenal. |

## Quelle méthode pour quel gabarit

Une chute basse à lame cohérente peut partir d’une approximation paramétrique. Faire évoluer les deux bords, le profil et l’épaisseur, ainsi que l’impact. Une coque à topologie fixe peut représenter un régime cohérent lorsqu’elle répond aux mesures et à plusieurs angles. Lire l’arc sans relief de shader, puis avec matériau. Un effet visuel qui donne l’apparence de filets ne suffit pas lorsqu’une séparation, une fusion ou un jet secondaire réel constitue l’observable.

Pour une chute complexe, une perturbation de lèvre, un obstacle, un jet qui entraîne de l’air ou un impact qui change la topologie, isoler un domaine 3D au lieu de résoudre toute la vallée. Mettre un apport et une sortie cohérents, colliders résolus à l’échelle de grille et suffisamment de recul aux bords du domaine. Caler (Q) à partir de la section et des vitesses effectivement observées dans le domaine. Tester FLIP/APIC et les paramètres utiles sur le même cas. Comparer un grand espace de chute estimé par modèle balistique et les coupes d’un domaine volumique détaillé au seuil ou au pied. Mesurer erreur d’impact, perte de volume et sensibilité à une autre résolution avant de garder le résultat.

Pour une cascade sur roche inclinée, tester zones d’adhérence et de séparation. En éventail, suivre l’étalement et la somme des filets. En voile ou surplomb, vérifier la face arrière et un vide réaliste. Le rideau large varie par secteur. Un seuil en marches relie stocks et pertes intermédiaires. Pour un débit variable, revoir largeur active, épaisseur, niveau et énergie à même géométrie solide. Recalculer une simulation qui sort du gabarit.

## Conditions d’acceptation

Comparer plusieurs instants réels en vue 3D, avant et après le pied, dessus et profil. Vérifier que les contours et épaisseurs évoluent et que les raccords n’exposent ni rectangle visible ni saut de phase, de transparence ou de direction. Conserver une géométrie d’eau lisible, avec effet de volume selon le phénomène et une seule interface de rendu visible pour le même emplacement. L’éclairage commun doit encore expliquer la brillance sur les zones claires et la diffusion locale sur l’eau aérée. Les écarts de largeur, délai et niveau sont mesurés selon le gabarit.

[Hydraulique et solveurs](../physics/open-channel-and-solvers.md) · [Vue 3D](../validation/viewport.md) · [Audit des cascades existantes](../../../../../docs/validation/WATERWAYS_PHYSICS_FIRST.md)
