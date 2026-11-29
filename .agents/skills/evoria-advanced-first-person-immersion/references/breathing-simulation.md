# Respiration et micromouvements

## Rendre un repos perceptible

La respiration visuelle fournit un faible signal local et lent, par exemple une translation verticale de l’ordre du millimètre au repos et une variation angulaire encore plus discrète. Calibre ces valeurs sur une cible de proche et de lointain. Une oscillation qui se lit comme une dérive de repère mérite une réduction. Prévois des profils silencieux et stables pour une longue observation.

Pour animer le cycle, intègre la phase `φ = φ + 2π f(t) Δt`. Interpole fréquence et amplitude à partir d’une enveloppe d’effort lue du moteur, en donnant un délai indépendant à la montée et au retour. Une courbe périodique et continue peut avoir inspiration plus brève, expiration plus longue et une plage calme. Un profil d’essai peut commencer à 0,22 Hz au repos et monter temporairement vers 0,38 Hz après une course. Ces chiffres servent à calibrer un effet de jeu. Donne une phase continue lorsque la fréquence varie.

## Partager le signal et désactiver chaque couche

| Consommateur | Signal utile | Contrôle |
|---|---|---|
| Compositeur de pose | Phase, poids et très petit déplacement local | Gain visuel de zéro à la valeur de profil, roulis indépendant, marge aux surfaces |
| Audio | Enveloppe d’effort et éventuellement repère d’inspiration | Gain et activation propres. Son discret proche du joueur, sans réverbération corporelle systématique. |
| Mode photo et pause | Instant de référence ou gel explicite | La pose et l’audio basculent dans leur mode. À la sortie rééchantillonner l’état courant. |

La respiration peut être alimentée par une vitesse réellement parcourue et une durée d’effort. Évite un coût par frame pour des couches désactivées et garde des délais fluides en réactivant l’effet. Les limites de confort et l’overlay audio peuvent supprimer ce canal sans affecter le déplacement ni la nage. Les réactions restent des choix de perception, avec des réglages hors du système de survie ou de ressources du joueur. [Accessibilité](camera-accessibility.md) · [Perception audio](spatial-audio.md)

Rejoue une minute immobile face à une mire, une montée en course pendant dix secondes et la récupération à l’arrêt. Note phase, amplitude maximale, niveau sonore subjectif et temps de retour. Bascule la respiration visuelle et audio séparément et vérifie qu’une longue observation reste stable avec Comfort. [Head bob](head-bobbing.md) · [Bilan d’essai](validation-benchmarks.md)
