# Profils de caméra et préférences du joueur

## Profils d’usage

| Profil | Regard, mouvement et rendu |
|---|---|
| Comfort | Regard direct, pose stable, roulis involontaire nul, FOV stable. Bob, sway, shake, respiration visuelle et flou coupés par défaut. Transitions d’environnement lisibles. |
| Natural | Exploration de référence avec Human Vision, mouvements corporels discrets et réponses environnementales progressives. |
| Immersive | Enveloppes un peu plus perceptibles, respiration, impacts et météo de proximité proposés comme options. |
| Cinematic | Cinematic Lens et réglages de capture ou de plans dirigés. Prévisualisation à partir du profil et application des préférences pertinentes. |
| Free Camera | Mode d’inspection à commandes et pose dédiées. Expose vitesse, rotation et retour sûr au rig d’exploration. |

Conserve les préréglages dans des `ScriptableObject` ou une structure sérialisée équivalente. Regroupe moteur, mouvement, optique, environnement et audio selon leur consommateur. Les tailles sont en mètres, les angles en degrés, les durées en secondes, les fréquences en Hz. Les réglages de projection indiquent l’axe de FOV. Garde les assets de référence en lecture seule pendant la session. Applique une copie de valeurs et une version de schéma aux préférences persistantes.

## Préserver les choix dans tous les modes

1. Résous les paramètres à partir du profil de base, des préférences explicites du joueur et des capacités du mode. Les limitations de capacité suppriment un effet indisponible. Une préférence de réduction reste effective après changement de profil ou rechargement. Une réinitialisation choisie permet de revenir aux valeurs du profil. Les valeurs inconnues ou hors plage sont traitées avec des valeurs compatibles lors d’une migration.
2. Donne des commandes indépendantes pour Head Bob, Camera Shake, Camera Sway, roulis, respiration visuelle, flou de mouvement, FOV dynamique, profondeur de champ, effets de lentille, distorsions, flashs intenses et effets météo proches. Garde des commandes distinctes pour les sons corporels et la sensibilité du regard. Explique ce que le réglage modifie avec un libellé concret.
3. Prévois accès aux réglages avec clavier et manette avant un trajet exigeant. Permets réglage ou remappage de la sensibilité, inversion et zone morte. Les événements, obstacles, étapes du parcours, commandes et signaux nécessaires restent accessibles lorsque la totalité des effets secondaires est coupée. Un signal essentiel garde un équivalent dans le monde, l’audio ou l’interface si la scène l’exige.
4. En mode photo, sépare les préférences d’image de celles du jeu. Prévisualise les modifications à partir d’une copie réversible, gère annulation et sortie, puis restaure masques, entrées et états HDRP. Pour une cinématique jouée à l’utilisateur, maintiens les réductions d’effets rapides ou propose un chemin accessible.

Compare Comfort et Natural, puis passe à un troisième profil avec désactivations déjà réglées. Sauvegarde, recharge et teste avec tous les canaux secondaires à zéro. Vérifie le parcours et la visibilité des phénomènes à l’arrêt, en marche et près d’un bord. Contrôle séparément les flashs du contenu livré. [Réglages de mouvement Xbox XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117) · [Photosensibilité XAG 118](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118) · [Tests de confort](motion-sickness-prevention.md)
