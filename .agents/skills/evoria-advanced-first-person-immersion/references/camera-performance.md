# Cadence, profilage et performances

## Choisir l’horloge de chaque signal

| Étape | Horloge à établir | Test |
|---|---|---|
| Entrées souris/manette | `Update` de collecte ou événements horodatés selon Input System, avec distinction delta et vitesse | Même séquence de deltas et même durée d’un stick |
| `CharacterController` de Fondation | Mouvement en `Update`, déplacement en m basé sur le pas effectif | Contact, rampe et vitesse à différentes cadences |
| Corps simulé à pas fixe | `FixedUpdate` ou tick propre avec commandes échantillonnées par le pilote | Plusieurs ticks ou zéro entre deux images, aucune perte de commande |
| Pose présentée | Après résolution, par exemple en `LateUpdate`, avec interpolation unique lorsque nécessaire | Mire, trajectoire et arrêt avec comparaison des instants communs |
| Photo, vidéo et pause | Temps de jeu ou temps non mis à l’échelle choisi et enregistré | Arrêt prévu, historique, transition de mode et restauration |

Traite une grande pause, une perte de focus ou une téléportation comme un saut d’état. Définis une limite de rattrapage mesurée. Subdivise un pas dans un moteur qui en a besoin et enregistre les pas perdus ou différés. Maintiens unités par seconde et temps d’événement plutôt qu’une dépendance au nombre de frames. Une cadence de simulation forcée ou `Time.captureDeltaTime` constitue une condition de test. Relève la cadence d’affichage réelle du Player séparément. Observe à 30, 60, 120 et 240 images/s lorsque les cibles les atteignent. [Ordre de calcul Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/scripting/managing-update-order/execution-order)

## Mesurer sur le parcours

Le poste de développement indiqué utilise une RTX 5070 Ti Laptop avec 12 Go de VRAM, un Core Ultra 7 255HX, 32 Go de RAM et un écran QHD+ 240 Hz. La cible jouable est 60 images/s ou davantage selon la mesure. Un temps total de 16,67 ms correspond à 60 images/s au goulot. Relève la résolution effective de l’écran et de rendu. Les cibles indicatives de la Fondation à 1080p et d’Ultra à 2560 × 1440 restent des configurations à identifier. [Profils Evoria](../../../../docs/GRAPHICS_PIPELINE.md)

1. Mesure un Player de référence puis des variantes sur le même build, matériel, scénario météo, seed et trajet. Fixe qualité, VSync, limite, résolution interne/externe et anti-aliasing. Réchauffe shader/historiques puis collecte temps CPU main/render, GPU et p50/p95/p99 de trame avec une durée et un nombre de mesures explicites. Consigne VRAM et allocations, coût de lecture/profilage, delta CPU de contrôleur, sondes et audio.
2. Isole pluie proche, transparence, fog, distorsion, exposition/DOF/Motion Blur, reflets et Underwater. Compare absence et pic du phénomène, reprojection et franchissement de zone. Le Frame Debugger confirme les passes et ressources. Le Profiler et les outils GPU pris en charge mesurent le coût, dans le Player représentatif. [Unity Profiler 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/profiler)
3. Lorsque la météo est inactive, désactive ou mets en sommeil les émetteurs et traitements coûteux selon leur cycle de vie. Évite allouer et chercher des composants à chaque trame. Réutilise ressources et requêtes bornées, et évite deux passes qui produisent la même information. Distingue le filtre de confort des réductions de résolution et de distance du profil graphique.
4. Calibre High et Ultra sur la marche et les variations météo. Cinematic peut augmenter la qualité du rendu pour une capture. Vérifie les régressions d’image dans les transitions et l’éventuel repli Metal/DirectX. Pour un effet coûteux, note le coût relatif au budget du reste de la vallée.

[Profilage Evoria](../../evoria-performance-engineering/references/profiling-run.md) · [HDRP](hdrp-integration.md) · [Ressorts](inertia-spring-damping.md)
