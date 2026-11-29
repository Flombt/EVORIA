# Locomotion humaine et vitesse perçue

## Isoler les signaux du corps utiles au regard

Un cycle de pas donne un transfert de poids, une oscillation verticale, un mouvement latéral alterné et des rotations du bassin. Le regard humain et la tête amortissent une partie de ces mouvements, avec des réponses qui dépendent de la vitesse et de la cible observée. Utilise la trajectoire et l’horizon comme repères du joueur. Autorise des signaux discrets qui apparaissent avec l’appui réel et restent indépendants du lacet et du tangage demandés. [Étude de la stabilisation du regard pendant la locomotion](https://pubmed.ncbi.nlm.nih.gov/2754477/)

Pour caler l’échelle, parcours une ligne balisée de 10 m dans la scène. Mesure vitesse réelle et nombre de contacts. La marche de Fondation à 3,2 m/s est une référence de gameplay. Pour un essai biomécanique distinct, spécifie la vitesse et la longueur de pas observées ou estimées au lieu de dériver une cadence humaine universelle de cette valeur. Lis aussi le défilement des éléments proches, le son des appuis et les repères de hauteur.

| Variante | Contrôle dans le moteur | Mise en scène du mouvement |
|---|---|---|
| Marche lente ou normale | Vitesse cible analogique ou choisie, réduction douce à l’approche de zéro | Appuis lisibles, poids de bob faible, oscillation latérale alternée |
| Marche rapide | Accélération limitée avec temps de montée documenté | Cadence plus élevée selon la distance entre contacts, ampli et phase cohérentes |
| Course | Changement de régime selon commande, vitesse et appui disponible | Fréquence et impact légèrement accentués, transition des amplitudes depuis la marche |
| Sprint | Vitesse dédiée et freinage contrôlé | Inclinaison secondaire vers l’avant si demandée, variation modérée et optionnelle de FOV, signal sonore lié à l’effort |
| Accroupi ou surface instable | Vitesse et hauteur adaptées, contrôle de collision conservé | Amplitude réduite, transfert de poids plus discret, son lié au support |

### Accélération et virages

1. Lis la commande dans le repère du lacet. Impose une accélération en m/s² et une vitesse plafond en m/s. Pars, par exemple, de `temps de montée ≈ vitesse cible / accélération` pour un départ linéaire. Pour `3,2 m/s` à `8 m/s²`, la montée théorique dure `0,4 s`, avant collisions. Cette valeur sert d’essai, et le réglage du projet reste défini par ses tests et le ressenti.
2. Utilise un freinage configuré pour le lâcher et un temps d’arrêt cohérent avec les limites des chemins. Teste l’arrêt face à un risque visuel proche, le changement de direction à 90° et l’inversion à 180°. L’inertie de marche reste dans le moteur. Le sway secondaire utilise la variation de vitesse ou un signal d’entrée séparé et de faible poids.
3. Conserve la phase de pas à travers un passage continu de marche à course, avec longueurs de pas et amplitudes interpolées. Prévois un contact distinct pour l’atterrissage après une vraie phase aérienne. Une variation aléatoire de pas, issue d’une graine stable par contact, peut éviter les cycles trop réguliers. Lie son et bob au même repère. [Head bob](head-bobbing.md) · [Pas et matière](footstep-system.md)
4. Montre le changement de vitesse par la distance parcourue et le son spatial. Les variations de FOV, la respiration et la posture visuelle disposent d’une enveloppe plus faible et peuvent être mises à zéro. Une référence de caméra stable permet d’évaluer la réponse des commandes à part.

Mesure à deux accélérations et sur deux revêtements avec les mêmes commandes. Note temps à la vitesse cible, distance de freinage, vitesse loin d’un mur, appuis et hauteur des yeux. Observe le maintien de l’horizon et la lisibilité du relief en mouvement. [FOV](dynamic-field-of-view.md) · [Terrain](terrain-adaptation.md) · [Confort](motion-sickness-prevention.md)
