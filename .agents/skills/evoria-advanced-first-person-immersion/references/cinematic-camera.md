# Caméra dirigée, trajectoires et vidéo

## Concevoir la séquence à partir de repères

Décris sujet, trajectoire, durée, cible, sens du regard, focale et transition de chaque plan. Enregistre les repères avec transformations monde, identifiant de scène, ratio et profil HDRP. Une spline combine un déplacement courbe et une fonction de progression. Pour garder une vitesse constante le long de courbures irrégulières, échantillonne ou paramètre par distance plutôt que par le paramètre brut de la spline. On peut imposer des rampes d’accélération en début et fin pour un travelling, ou caler un panoramique sur un point de mire fixe. Évite un look-at dégénéré si la cible croise l’axe vertical. Vérifie tangentes, continuité de rotation et interpolation de focale.

| Type de plan | Éléments à retenir |
|---|---|
| Travelling | Trajectoire, distance, profil de vitesse, marge aux obstacles et parallaxe du premier plan |
| Panoramique | Pivot, angle, vitesse angulaire et cible d’arrivée, horizon constant ou intention documentée |
| Coupe | Poses de départ et arrivée, instant de coupe et redémarrage éventuel de l’historique temporel |
| Transition fondue | Durée, changement de volume, exposition et audio, un seul propriétaire de la caméra active |
| Capture répétable | Temps de simulation, seed, météo, assets et courbe identifiés, durées et images de référence |

## Choisir les outils compatibles

La Fondation ne résout ni Cinemachine, ni Timeline, ni Recorder dans `Packages/packages-lock.json`. Pour une trajectoire simple, un rig et une courbe contrôlée par le code existant peuvent suffire. Pour des séquences montées, évalue Cinemachine pour le pilotage et les blends, Timeline pour l’ordre des plans, et Recorder pour capturer depuis l’éditeur. Le choix d’une version passe par Package Manager, le lock et la documentation résolue de cette version. Les liens vers Cinemachine 3.1, Timeline 1.8 et Recorder 5.1 illustrent les concepts. [Package Manager Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/packages-list/managing-packages-window/upm-ui-actions/upm-ui-update) · [Cinemachine Impulse](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineImpulse.html) · [Timeline](https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/index.html) · [Recorder](https://docs.unity3d.com/Packages/com.unity.recorder@5.1/manual/index.html)

Si Cinemachine Brain gère l’image pendant un plan, rends ce mode exclusif et suspends l’écriture du compositeur de jeu sur la caméra finale. Utilise une transition déclarée pour rétablir la pose d’exploration, les entrées et l’écouteur. Pour un effet d’Impulse conservé sur le rig maison, lis ou adapte le signal selon l’API de cette version, puis applique les budgets et préférences du compositeur. [Architecture](camera-architecture.md) · [Secousses](camera-shake.md)

## Rejouer et capturer

Fixe une cadence de capture, un temps de simulation ou une politique pour son échantillonnage. Prépare quelques secondes d’échauffement de l’image en début et après coupe si nécessaire. Vérifie durée, nombre d’images, ordre, résolution de sortie et synchronisation du son. Conserve le même chemin avec deux profils de rendu pour une comparaison de végétation, eau ou exposition. Observe le plan complet, la stabilité du mouvement et les raccords temporels. Pour une cinématique destinée au joueur, applique les préférences de confort pertinentes. [Mode photo](photo-mode.md) · [Mesures temporelles](camera-performance.md)
