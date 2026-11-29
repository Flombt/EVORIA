# Camera sway lors des changements de mouvement

## Définir la cause et la base

Filtre une accélération horizontale dérivée de la vitesse résolue, puis projette-la sur droite et avant du rig de lacet. Une variation latérale peut produire une translation secondaire opposée et un petit roulis. Un freinage peut produire un léger tangage ou une translation longitudinale. Le signe exprime le report de poids recherché et se vérifie en test. Une entrée latérale tenue produit principalement un transitoire lors de l’accélération. Quand la vitesse se stabilise, la composante dérivée décroît.

Pour un mouvement de regard rapide, utilise éventuellement une seconde entrée issue de la variation angulaire commandée, en degrés/s sur la fenêtre choisie. La rotation principale est appliquée directement. Calcule cette contribution après le traitement souris ou manette, puis borne-la indépendamment. Autour du passage de 0° à 360°, estime la différence angulaire la plus courte. Lors d’une diminution de cadence, filtre la dérivation ou écarte les échantillons d’un saut de pose.

## Calibrer le retour

1. Normalise chaque signal physique par une valeur documentée, par exemple une accélération latérale de référence. Applique zone morte et saturation. Multiplie par une amplitude en mètres ou degrés et par le réglage utilisateur.
2. Fais évoluer l’offset vers cette cible avec un lissage exponentiel court ou un ressort critique. Si le paramètre de commande reste nul, la cible revient à zéro. Pour une séquence repos–virage–repos, mesure temps jusqu’au pic et temps jusqu’à la marge de neutralité. [Ressorts](inertia-spring-damping.md)
3. Garde des plafonds par axe et un roulis débrayable. À l’arrêt, aucune vitesse dérivée du bruit de contact ne doit entretenir un mouvement. Près de branches ou d’un mur, donne une enveloppe spatiale plus restrictive. Les forces et la trajectoire du corps restent à la charge du moteur. [Collisions](collision-management.md)
4. Lors d’une téléportation ou d’une perte de focus, efface les dérivées et le ressort. Un obstacle transforme la vitesse résolue en un freinage qui peut mériter une faible réponse. Si une secousse couvre déjà ce choc, décide quelle couche fournit la réaction afin de conserver une lecture unique.

## Tester avec le regard libre

Rejoue deux virages à 90° et une inversion, puis un déplacement latéral constant devant des repères verticaux. Déplace la souris rapidement pendant un freinage sans réorienter la commande de mouvement. Observe la trajectoire, la tenue de l’horizon et la vitesse effective. Écarte une réponse qui retarde la visée ou se maintient comme une oscillation après retour au neutre. Compare Comfort et Natural avec les mêmes entrées. [Locomotion](human-locomotion.md) · [Composition](camera-architecture.md) · [Confort](motion-sickness-prevention.md)
