# Head bob lié au déplacement réel

## Partager la phase des appuis

Pars du déplacement tangent au sol entre deux poses résolues. Soustrais, si disponible, le déplacement dû à un support mobile. Accumule la longueur parcourue dans le repère du support pendant un contact admissible. Avec une longueur moyenne de pas `L_pas`, un incrément `Δφ = π Δs/L_pas` fait un cycle de deux pas sur `2π` et un appui à chaque multiple de `π`. Pour une longueur de pas variable, intègre chaque incrément et garde la phase continue. Utilise le franchissement des seuils pour déclencher son, VFX et changement de pied. [Pas](footstep-system.md)

Un déplacement contre un mur ne fait presque plus avancer la phase. Avec un seuil de vitesse et une courte hystérésis, relâche l’amplitude vers zéro au repos. Suspend la phase des pas en l’air et attribue à l’atterrissage une impulsion séparée. Pour un changement de scène ou une téléportation, réinitialise le point de mesure et la vitesse filtrée avant de reprendre.

| Composante | Forme et repère | Calibration |
|---|---|---|
| Verticale | Deux oscillations par foulée complète, autour d’une moyenne nulle | Débute à quelques millimètres dans Natural, puis vérifie le sol et l’horizon à l’arrêt et en marche. |
| Latérale | Transfert alterné à la fréquence du cycle complet, selon la droite du lacet | Aligne le signe avec le pied de référence et garde un faible poids pendant les virages. |
| Longitudinale | Petit déplacement au freinage de l’appui puis relance, tangent à l’avance | Préserve la marge aux obstacles à l’avant. |
| Tangage | Réponse locale courte aux appuis ou compensation de la courbe verticale | Vérifie la direction vers une cible lointaine. |
| Roulis | Alternance subtile, canal séparé | Commence à zéro en Comfort et contrôle sa contribution au panoramique naturel. |

Une base numérique peut utiliser `sin(φ)` pour le latéral et `cos(2φ)` pour le vertical. Une courbe de phase avec montée et retour asymétriques donne une compression plus crédible. Garde continuité et pente à la jonction de boucle. Ajuste les courbes et longueurs de pas pour marche et course. Fais évoluer les paramètres entre états plutôt que redémarrer chaque courbe. Une petite variation liée à l’index d’appui peut moduler la cadence ou l’amplitude. Si elle modifie `L_pas`, applique-la à la prochaine étape du signal partagé.

## Intégrer et contrôler

Retourne une translation et une rotation locale au compositeur. Pour préserver le mouvement commandé, borne les couches après addition et protège le near plane. Les réglages permettent de désactiver bob translation et roulis indépendamment. L’arrêt du bob laisse l’horloge des pas disponible pour le son. Compare une marche de 10 m, une marche contre un mur, une approche de tronc et un passage à la course. Relève distance, phase, nombre de contacts, pics par axe, moyenne de chaque offset et temps de retour au neutre. Observe le plan en mouvement avec bob coupé puis actif. [Composition](camera-architecture.md) · [Ressorts](inertia-spring-damping.md) · [Confort](motion-sickness-prevention.md)
