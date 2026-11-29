# Pluie immersive et traversée d’un couvert

## Partir du signal du paysage

Lis intensité et type de précipitation, vent local en m/s, visibilité, dépôt humide et exposition à la pluie. Si l’intensité physique en mm/h alimente des stocks, garde la densité de rendu comme une dérivation perceptuelle. La vitesse relative apparente dépend du rapport entre vitesse de chute, vent et déplacement des yeux. En espace monde, le rendu caméra produit déjà ce mouvement relatif. Avec une simulation centrée sur la vue, intègre la différence des vitesses une seule fois et ancre les gouttes déjà nées pour éviter un voile qui suit la caméra. [Physique de la pluie Evoria](../../evoria-advanced-fluid-engineering/references/rain-precipitation.md)

| Condition | Indices près du joueur |
|---|---|
| Bruine et pluie fine | Petites gouttes lentes, faible contraste, premiers impacts espacés |
| Pluie régulière | Trajectoires et contacts visibles sur rochers, feuilles, eau et sol |
| Pluie battante, forte averse | Plusieurs bandes de profondeur, traînées obliques, son et visibilité dégradée progressivement |
| Orage et pluie avec vent violent | Rafales spatiales, retards de réponse en écho à la végétation et aux surfaces, cône de visibilité et flashs réglables |

Décompose le proche en trajectoires et impacts lisibles et la moyenne distance en couches GPU plus dispersées. Au loin, combine rideaux de pluie, contraste atmosphérique et éclairage. La longueur de traînée dépend de la vitesse projetée et du temps d’exposition d’effet choisi. Dimensionne capacité et bornes par zone et limite le recouvrement transparent devant l’œil. Les profils de confort réduisent le premier plan sans diminuer le dépôt calculé ou les indices au sol. [VFX Graph 17.6](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.6/manual/index.html)

## Abri, impacts et retour au découvert

1. Tire l’exposition à la pluie d’une carte de couvert ou d’une interrogation de la trajectoire amont. Une sonde verticale approximative suffit pour un plafond simple sans vent fort. Pour branches espacées ou abri latéral, utilise des zones graduelles, une grille d’occlusion ou des colliders de couverture cohérents avec le vent. Vérifie que pluie directe et particules déjà tombées respectent le décor visible.
2. Lisse l’émission locale sur le passage de la lisière. Laisse les gouttes existantes finir leur trajectoire. Les gouttes de branches déjà stockées peuvent alimenter un filet d’égouttage séparé. Déclenche les impacts depuis les contacts de matériaux et le même signal que l’audio.
3. Dans la vallée, une goutte sur la roche donne rebond bref ou film, une feuille retient puis décroche, la terre absorbe, l’eau répond par des rides. Utilise VFX et shaders en groupes à moyenne distance. Limite les tests physiques aux impacts proches qui en tirent une lecture visible.
4. Réduis la pluie de premier plan lorsque le joueur est abrité ou choisit une réduction. Maintiens les indices distants, l’humidité existante et le mixage d’abri. Réserve les marques de lentille à leur propre état et à leur réglage. [Lentille](lens-droplets.md) · [Audio](spatial-audio.md)

Teste découvert–arbre–auvent–découvert avec vue vers le ciel et vers le sol. Enregistre le vent, le profil de pluie, le couvert, le délai de transition, les collisions et le surcoût GPU du proche. Vérifie aussi arrêt sur place, marche vers le vent et rotation en bord d’abri. [Météo Evoria](../../evoria-weather-environment/SKILL.md) · [Camera Laboratory](validation-benchmarks.md)
