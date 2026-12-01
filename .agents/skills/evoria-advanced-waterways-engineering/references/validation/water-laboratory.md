# Banc de raccordement et d’inspection WAT

Dans Blender, valider d’abord l’objet isolé. Si la question porte sur une liaison, assembler les voisins et les seules collisions nécessaires dans la même source ou un banc existant. Avant de tester un réseau, commencer par deux ports, puis une chaîne source–chenal–chute–bassin–sortie selon le besoin. Quand une dépendance manque, utiliser un témoin simplifié identifié `Laboratory` pour mesurer le comportement local, puis garder la pose de la ressource réelle ouverte.

Prévoir des repères simples de coupe, de position et de vecteurs. Lire la géométrie dans les vues dessus, profil, oblique et rasante, puis l’optique sous prévisualisation neutre. Consigner sections, cotes, flux signés, intervalle de timeline, angle de vue, emprise utile, traceurs et changements. Isoler les données météo, de lumière ou de niveau utilisées pour l’essai. Tester la rive ou le contact d’une plante lorsque le scénario en dépend.

| Défaut observé | Essai à faire |
| --- | --- |
| Cascade en plaque | Examiner épaisseur, évolution des deux bords, profil avant/après détachement et cadence de l’impact en Solid. |
| Eau ressemblant à une vitre ou à du plastique | Isoler matériau, trajet optique, alpha, émission, Fresnel et transparence. Comparer un fond témoin sous plusieurs profondeurs. |
| Couture | Inspecter la coupe et les normales, la hauteur, le champ, la phase, les matériaux et les interfaces superposées. |
| Fond invisible ou l’eau traverse la berge | Examiner pente, largeur, collisions et bathymétrie. Tester le fond seul puis la réfraction au même angle. |
| Bassin agité partout | Isoler arrivée et ondes locales, comparer hors de la zone d’impact, mesurer décroissance et courant moyen. |
| Lecture lente ou instable | Relever temps de lecture et mémoire. Isoler le domaine, la résolution, l’optique et les effets avant ajustement. |

Un futur Water Laboratory Unity se construit ou se rejoue lors d’une demande d’intégration ou d’assemblage. Il vérifie les composants et les effets propres au moteur cible. [Scénarios](scenarios.md) · [Validation de la source](viewport.md) · [Benchmarks Unity](../unity/performance.md)
