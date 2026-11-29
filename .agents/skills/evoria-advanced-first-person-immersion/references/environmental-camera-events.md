# État environnemental et événements de caméra

## Exposer des instantanés et des événements

| Producteur | État ou événements | Consommation par le rig |
|---|---|---|
| Météo | Température en K, humidité relative 0–1, type et intensité de précipitation, vent monde en m/s, couverture et visibilité en m si disponible | Pluie proche, exposition au vent, activation et pondération des effets de perception |
| Hydrologie et fluides | Identité et appartenance au volume, hauteur de surface et profondeur en m, courant et propriétés optiques | Interface air–eau et immersion dérivée à l’œil final, locomotion aquatique éventuelle, pas et filtre audio |
| Éclairage et atmosphère | État spatial de lumière ou consigne d’exposition accompagnée de son unité, volume de brouillard | Intégration dans les réglages HDRP et transitions perceptives |
| Moteur et végétation | Contacts, vitesse préimpact, matière, réponse de déformation | Signaux de pas et frottements, marge et stabilisation |
| Monde | Éclair, vibration, glissement, rocher, embruns ou impact de vague | Canaux visuel, audio et de pose consommés selon distance et confort |

Pour un instantané, définis repère, unité, horloge, durée de validité, identifiant de zone et disponibilité. Un consommateur activé tard reçoit le dernier état valide. Une source ou zone absente prévoit un état neutre ou un échantillon de repli avec durée documentée. Utilise l’ancrage physique ou l’œil de base comme point de mesure pour les forces secondaires. Les effets dépendant de l’œil final comme la ligne d’eau peuvent être résolus après composition. Ce flux garde un ordre stable sans dépendance circulaire. [Architecture](camera-architecture.md) · [Météo Evoria](../../evoria-weather-environment/SKILL.md) · [Fluides Evoria](../../evoria-advanced-fluid-engineering/references/fluid-interactions.md)

Un événement transitoire fournit une source, position, instant, durée, intensité, catégorie, rayon ou zone d’influence si utile et un identifiant stable. Un flash, une vibration et un son peuvent lire le même événement et ont leurs propres réponses. Débute avec un petit canal de signal ou une file bornée plutôt que des références de la caméra vers chaque objet. Calibre déduplication, regroupement et expiration. Au changement de scène, réinitialise la file et les enveloppes qui appartiennent à l’ancienne scène. En pause, choisis une horloge explicite pour les synthèses et effets. [Shake](camera-shake.md) · [Audio spatial](spatial-audio.md)

## Scénario de la forêt à la clairière

1. En forêt, une marche lente produit appuis continus sur terre, racines et feuilles. En accélérant, le moteur alimente fréquence des pas et éventuel FOV dynamique. La météo fait monter le vent. Le même champ anime couronne, herbes et premières gouttes.
2. L’averse monte avec lumière plus diffuse. Le passage sous un grand arbre réduit la pluie directe et laisse l’égouttage des branches. La proximité du ruisseau change les appuis, le son et les rides. À la chute, la brume spatiale et la source sonore augmentent à mesure que le joueur approche.
3. Lors d’une version qui permet d’entrer dans le bassin, le moteur reçoit un état d’eau peu profonde et la vue reçoit une distance signée à la ligne. La plongée adapte couleurs, visibilité et mixage. La sortie ramène l’air et les effets de lentille autorisés disparaissent progressivement. Lorsque la pluie s’arrête en clairière, l’exposition s’adapte et l’humidité persiste selon le terrain.

Rejoue chaque transition avec les mêmes entrées et inspecte horodatages et propriétaires. Interromps le scénario à mi-chemin, réactive un consommateur et rejoue Comfort avec météo proche et mouvements coupés. L’état du monde et les signaux utiles à l’exploration restent cohérents. [Pluie](rain-immersion.md) · [Immersion](underwater-vision.md) · [Diagnostic](debugging-tools.md)
