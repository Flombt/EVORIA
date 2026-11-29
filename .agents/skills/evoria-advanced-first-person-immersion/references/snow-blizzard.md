# Neige, blizzard et précipitations solides

## Choisir les trajectoires et les contacts

Lis type de précipitation, humidité, température, vent et visibilité depuis la météo. Calibre la profondeur apparente avec flocons proches peu nombreux, tailles et silhouettes variables et représentation plus agrégée au loin. Utilise un tirage par particule reproductible et différentes vitesses de chute, rotations et réponses à la turbulence. En espace monde, les trajectoires restent liées au paysage. Le flou éventuel dépend du profil optique et de la vitesse apparente.

| Condition | Image, dépôt et son |
|---|---|
| Flocons légers | Flottement variable, douceur et faibles vitesses, silhouettes ou flipbooks à différentes distances |
| Neige dense ou humide | Agrégats et dimensions variées, couverture en surface issue d’un état de dépôt, absorption sonore ou écoute étouffée seulement si elle sert le lieu |
| Neige portée par le vent et blizzard | Transport oblique à horizontal, rafales, diffusion accrue, visibilité en baisse et son du vent. Garder les repères du regard et les zones abritées. |
| Grêle | Particules solides plus lisibles à l’impact, rebonds, courtes traces audio selon matériau |
| Grésil ou grains de glace | Impacts plus fins et rebonds courts, taille et vitesse propres au profil retenu |
| Pluie verglaçante | Gouttes liquides pendant la chute, gel au contact de surfaces assez froides, pellicule et rugosité progressives |

Le grésil, la neige roulée et la grêle peuvent nécessiter des profils distincts selon les conditions du biome. Nomme le type de précipitation dans le profil et documente ses interactions. Un shader de dépôt et un événement audio expriment la différence en complément des particules. [Types de précipitations hivernales, NWS](https://www.weather.gov/iwx/sleetvsfreezingrain) · [Transitions de phase Evoria](../../evoria-advanced-fluid-engineering/references/phase-transitions.md)

## Traverser zones exposées et abritées

Utilise l’abri spatial et garde quelques flocons existants en monde lors d’une réduction d’émission. Associe à l’échelle du sol les traces, le dépôt, la fonte et les matières. Adapte au rôle de la caméra les indices proches et les variations de vision. Lors d’un blizzard, la sensation provient du déplacement de l’environnement, de la portée réduite et du mixage. Une brève impulsion facultative peut accompagner une forte rafale dans Immersive. Elle respecte les limites de confort, et le joueur conserve son regard.

Sur un passage type crête–bois–crête, déclenche deux rafales avec des orientations différentes. Rejoue les mêmes commandes en Comfort. Mesure visibilité, densité proche, direction et retard des particules, nombre d’impacts, couverture du paysage et temps GPU. Pour la grêle et la pluie verglaçante, compare deux matériaux avec même éclairage. Vérifie la stabilité au changement de LOD et la déformation du feuillage. [Vent](wind-storms.md) · [Brouillard](fog-atmosphere.md) · [Adaptation du terrain](terrain-adaptation.md)
