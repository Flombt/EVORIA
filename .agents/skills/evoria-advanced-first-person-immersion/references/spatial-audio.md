# Perception acoustique et transitions

## Placer l’écoute dans le monde

Une caméra active ou un rig perceptif porte l’`AudioListener` de référence. Garde un seul écouteur actif lors d’un changement de caméra. La position et la direction du regard orientent la localisation, avec une décision explicite sur la part de rotation secondaire utile à l’audio. Utilise des sources 3D pour les causes localisées et des zones ou couches de mixage pour les fonds. Configure la courbe de distance et le `Spatial Blend` selon la taille réelle du lieu. [Audio Source Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/audio/reference/class-audio-source/source-reference)

| Milieu | Réponse à comparer en déplacement |
|---|---|
| Forêt et prairie | Densité et éloignement du fond, sources ponctuelles et ouverture vers la clairière |
| Grotte ou abri | Occlusion selon murs et ouverture, filtrage combiné si utile et réverbération mesurée sur plusieurs positions |
| Cascade et rive | Source focalisée et fond suivant l’eau. Variation relative au vent, à la distance et au débit. |
| Immersion | État stable proche de la surface, transition du spectre et de la réverbération du mixage. Eau, bulles et courant restent localisés. |
| Tempête | Son du vent exposé ou abrité, pluie selon matériau et délai du tonnerre |

## Piloter le mixage et la transition

- Passe un état horodaté ou un poids de zone à l’Audio Mixer, puis lisse selon l’effet. Les transitions d’immersion partagent l’hystérésis perceptive et suivent la position réelle de l’œil ou de l’écouteur retenu. Évite de filtrer instantanément tous les canaux à chaque crête de vague. Prends en compte état restauré après chargement et arrivée tardive.
- Les sons locaux près de la caméra proviennent de pas, feuilles, remous ou respiration. Fréquence, force du contact et surface apportent la variation. Expose les sons corporels et la respiration indépendamment. Sur une transition de profils, le son d’un événement déjà déclenché finit ou se fond selon sa durée.
- Calibre l’occlusion à partir d’aires, de portes ou de sondes ciblées. Pour déplacement rapide, règle un temps de relâchement et mesure le nombre de requêtes physiques. Utilise des filtres ou snapshots alignés sur l’environnement. Une zone inactive ne déclenche pas une source par particule. [Audio des fluides](../../evoria-advanced-fluid-engineering/references/fluid-audio.md) · [Audio environnemental Evoria](../../evoria-environmental-audio/SKILL.md)

Rejoue une marche forêt–cascade–rive et un aller-retour air–eau si disponible. Compare au casque et à la sortie de référence, note mixage, repères de source, délais et niveau relatif, puis inspecte voix actives et temps CPU audio. Lors d’une caméra photo ou cinématique, teste la restauration de l’écouteur et du mixage après sortie répétée. [Pas](footstep-system.md) · [Respiration](breathing-simulation.md) · [Vision sous-marine](underwater-vision.md)
