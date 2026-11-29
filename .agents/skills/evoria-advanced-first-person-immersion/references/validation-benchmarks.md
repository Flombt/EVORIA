# Camera Laboratory et scénarios de validation

## Installer un trajet reproductible

Prévois une scène future `Camera Laboratory`, avec un sol plan balisé, une rampe, deux marches, des troncs et parois, un passage bas, des matières, un tunnel sombre, une zone ouverte, un bassin et des volumes météo contrôlables. Pose chaque station dans un repère local, `+Y` vers le haut et `+Z` dans le sens du trajet. Enregistre les transformations exactes de la station et des points de vue lorsque la scène existe.

| Station | Dispositif de référence à construire |
|---|---|
| A · Plan | Ligne de 20 m balisée tous les mètres, départ en `(0, 0, 0)`, mire à `(0, 1.65, 10)`. Une bifurcation mène à un mur à 8 m du départ. |
| B · Relief | Rampes de 18° et 35°, pente témoin à 50°, marches de 0,12 et 0,35 m, bande de racines et surfaces successives |
| C · Couvert bas | Passage de 3 m avec plafond à 1,45 m au-dessus du sol, sortie sans obstacle |
| D · Forêt et prairie | Deux aires de luminance contrastée et une limite spatiale. La capture fixe relève lumière et exposition étalons. |
| E · Météo | Aire de 16 m, arbre avec couvert entre `z = 6 m` et `10 m`, abri opaque témoin, zone de brouillard et vent horodaté |
| F · Eau | Bassin de profondeur 1,5 m, ligne au niveau `y = 0`, rive peu profonde et trajet d’œil scripté en inspection. Une houle contrôlée peut traverser la ligne. |
| G · Capture | Trois poses devant des repères visibles, à 1,65 m au départ, une trajectoire de comparaison et une rotation de cadre |

Les valeurs suivantes sont des conditions proposées pour les prototypes. Pour comparer deux variantes, copie le [rapport d’essai](../assets/templates/camera-validation-report.md). Versionne actifs, profil, taille de capsule, météo, lumière, état des qualités, build et API. Garde les entrées horodatées, pose initiale, axes de FOV et repères. Les positions à l’œil peuvent être définies depuis la racine et la hauteur de référence, ou par pose indépendante à la station F. Le panneau de développement expose le profil et la contribution de chaque couche. [Diagnostic](debugging-tools.md)

## Locomotion et pose

| Nº | Procédure | Résultat et mesure attendus |
|---|---|---|
| 1 · Immobilité | A, rester 180 s après stabilisation, regarder la mire, Comfort puis Natural | Comfort garde pose et horizon. Mesurer dérive nette et pics secondaires. Natural peut osciller de façon bornée et centrée. |
| 2 · Marche plane | A, partir au sol, avancer sur 10 m avec commande constante, puis lâcher | Trajectoire et hauteur cohérentes, pas liés à la distance. Relever vitesse stabilisée, hauteur des yeux et compteur d’appuis. |
| 3 · Marche, course et sprint | A, changer d’état à 3 et 6 m, finir à la limite de la ligne | Cadence et poids de bob/FOV évoluent continûment. Mesurer temps, vitesse réelle et variation de champ. |
| 4 · Arrêt après course | A, stabiliser la course, relâcher la commande au repère de 10 m | Freinage lisible, regard conservé, offsets reviennent à leur référence. Relever distance d’arrêt et délai de retour. |
| 5 · Directions rapides | A, deux changements de direction à 90° puis inversion à 180°, chacun après 1 s de mouvement | Vecteur physique borné et sway transitoire. Comparer orientation commandée, délai et pics de pose. |
| 6 · Pentes | B, monter puis descendre les rampes 18° et 35°, tenter la pente 50° avec limite 48° du profil témoin | Appuis et vitesse cohérents selon limite. Mesurer glissement, hauteur, contact et tangage secondaire. |
| 7 · Terrain irrégulier | B, traverser 5 m de racines et graviers à vitesse de marche avec regard vers le sol puis l’horizon | Relief visible et microvariations amorties. Relever hauteur de base, hauteur présentée et changements d’appui. |
| 8 · Petite marche | B, franchir et redescendre la marche de 0,12 m, comparer avec 0,35 m et le Step Offset témoin | Franchissement inférieur au seuil observé, blocage selon géométrie au-delà, transition lisible. Mesurer variation verticale et collision. |
| 9 · Mur | A, marcher contre le mur pendant 3 s après contact, puis longer et pivoter | Les appuis et le bob cessent à l’arrêt réel. Le near plane reste au-dessus du sol et à l’extérieur du solide. Relever distance, phase et marge de la vue. |
| 10 · Accroupissement | C, transiter de 1,80 à 1,20 m de capsule comme valeurs d’essai et traverser le passage en maintenant la posture | Pieds ancrés, hauteur et vitesse adaptées, plafond hors zone de caméra. Relever centre, base, hauteur et distance au plafond. |
| 11 · Relèvement bloqué | C, demander le retour debout au milieu et maintenir la commande jusqu’à l’espace libre | La capsule garde une taille valide et la vue reste sous le plafond, retour progressif après dégagement. Vérifier chevauchement et état. |
| 12 · Saut et appui | A, futur profil de saut de hauteur cible 0,30 m, départ arrêté et arrivée plane | Phase de marche suspendue en l’air, impact unique borné. Relever apex, vitesse précontact et temps de récupération. |
| 13 · Chute contrôlée | B, marcher au bord d’un décroché de 0,50 m avec réception plane | Reconnaître le retour au sol, avec réponse distincte d’une marche de 0,12 m. Consigner vitesse précontact, pic et retour. |
| 14 · Secousses simultanées | A, injecter trois événements à t = 2 s, à 1, 3 et 6 m, puis basculer Comfort à t = 2,5 s | Somme bornée, causes identifiables et retour à la base. Relever amplitudes, temps d’arrêt et effet de la désactivation. |

## Perception environnementale

| Nº | Procédure | Résultat et mesure attendus |
|---|---|---|
| 15 · Sombre vers clair | D, traverser de l’ombre à la prairie en 4 s, retour, puis pivot sol–ciel après arrêt | Adaptation progressive, détails lisibles, pas de pompe répétitive. Journaliser EV et délais dans Game ou Player. |
| 16 · Apparition de pluie | E, faire monter de 0 à 12 mm/h en 5 s, marche rectiligne puis panorama | Couches et impacts distincts entre proche et lointain. Mesurer montée VFX, couverture, densité et coût. |
| 17 · Passage sous un arbre | E, entrer dans le couvert à `z = 6 m` pendant le palier de pluie | Réduction graduelle de la pluie directe et égouttage résiduel. Relever niveau d’abri, densité et collision près du joueur. |
| 18 · Sortie d’abri | E, passer `z = 10 m` à la même vitesse et revenir deux fois | Émission qui se rétablit sans saut de couche ni réinitialisation visible. Journaliser temps et intensité. |
| 19 · Neige | E, passer du sec aux flocons légers en 5 s puis à un débit visuel dense | Taille, profondeur et trajectoires variables, lecture de l’horizon conservée. Mesurer nombre visible et coût. |
| 20 · Blizzard et vent | E, rafale en +X puis rotation vers +Z sur 3 s, rejouer traversée avec Comfort | Direction des flocons et de l’ambiance cohérente, absence de secousse persistante. Relever vent, délai et portée de visibilité. |
| 21 · Brouillard | E, franchir un volume local sur 8 m, puis revenir et pivoter vers un éclairage rasant | Densité spatiale continue, pas de voile uniforme. Mesurer contraste à trois distances, coût et rémanence. |
| 22 · Entrée dans l’eau | F, avancer de sec à 0,20 m d’eau aux pieds avec l’œil au-dessus | Appuis et son changent, état d’œil aérien jusqu’au seuil. Noter profondeur et temps de transitions. |
| 23 · Immersion complète | F, déplacer l’œil de `y = +0,30 m` à `-0,50 m` en 2 s, vue vers mire immergée | Ligne et atténuation cohérentes, mixage stable sous l’eau. Relever distance signée et transitions. |
| 24 · Sortie de l’eau | F, trajet inverse, profil Human Vision puis photo | Retour complet au mixage aérien et aux réglages de vue. Chronométrer fondu et persistance des gouttes optionnelles. |
| 25 · Traversées répétées | F, cinq aller-retours de `+0,15` à `-0,15 m`, puis 5 s près du niveau dans de petites vagues | Interface suit la surface. Les états globaux évitent les bascules rapides. Relever comptes d’entrées, sorties et état final. |

## Accessibilité, cycle de vie et capture

| Nº | Procédure | Résultat et mesure attendus |
|---|---|---|
| 26 · Profil de confort | A puis E, passer Natural → Comfort → Immersive au même instant d’une marche sous pluie | Contrôle intact, changements continus, préférences persistantes. Mesurer gain de couche et regard avant/après. |
| 27 · Effets coupés | A, B et E, désactiver tous les mouvements secondaires, lentille et météo de premier plan | Trajet et interactions essentiels disponibles. Relever offsets neutres après transition et signaux persistants. |
| 28 · Ratio et résolution | G, comparer 16:9, 16:10 et 21:9, puis changer résolution interne avec ratio constant | Projection recalculée dans l’axe prévu, pas de variation parasite du champ. Relever h/v, aspect et marge proche. |
| 29 · Perte de focus | Player actif, marcher et tourner, changer de fenêtre 3 s, revenir et cliquer pour reprendre | Curseur libéré, entrée suspendue, reprise sans delta ancien. Tester aussi Échap, pause et manette déconnectée si prise en charge. |
| 30 · Téléportation et changement de scène | A vers E pendant un effet, puis charger une nouvelle scène | Pose valide et historique transitoire vidé selon le contrat. Contrôler vitesse, première image, écouteur et volume actif. |
| 31 · Fréquences d’affichage | Rejouer une entrée souris avec somme constante, un stick tenu 1 s et un trajet commun à 30, 60, 120 et 240 Hz disponibles | Sensibilités et trajectoires compatibles aux mêmes instants, pas de dérive cumulative. Relever cadence réelle, pas, pose et compteur de pas. |
| 32 · Séquence cinématique | G, enregistrer deux fois un travelling de 5 s suivi d’un panoramique de 90° sur 3 s, à 30 images/s de capture | Cadrage et durée reproductibles, ordre des images et son cohérents. Comparer poses aux repères et 240 images sur l’intervalle si l’outil exclut l’instant final. |

## Qualifier et conserver les preuves

Utilise les tests EditMode pour fonctions, profils et valeurs par défaut, PlayMode pour commandes, cycle de vie et collisions, et le Player au premier plan pour focus, interface, image en mouvement et coût. Pour un rendu, collecte captures Unity et une courte séquence. Note les limites observables choisies et les captures correspondantes. Évalue le confort avec le joueur aux commandes, en gardant la capacité de revenir à Comfort ou d’interrompre. Enregistre build, qualité, résolution, API et statistiques de trame pour toute mesure de performance. [Standards de confort](motion-sickness-prevention.md) · [Performances](camera-performance.md)

Le [comparateur de traces](../scripts/compare_camera_traces.py) utilise deux exports aux mêmes repères horodatés et vérifie distance entre les positions, écart angulaire des quaternions, FOV vertical et nombre de pas cumulés. Il compare des instantanés au même temps de scénario. Pour des trames de fréquences différentes, le système de capture doit échantillonner des repères communs ou interpoler explicitement sa présentation, avec la méthode consignée. Exemples de commande et données synthétiques dans le [rapport d’essai](../assets/templates/camera-validation-report.md). Les résultats effectivement constatés et les cas indisponibles rejoignent [VALIDATION.md](../../../../docs/VALIDATION.md).
