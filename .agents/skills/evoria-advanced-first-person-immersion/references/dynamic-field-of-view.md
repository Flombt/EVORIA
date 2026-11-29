# Champ de vision, ratio et transitions

## Définir le champ de référence

Pour une projection perspective symétrique et un aspect `a = largeur/hauteur`, convertis des angles en radians dans la relation suivante, ou utilise les API de `Camera` qui prennent des degrés.

```text
tan(FOVh/2) = a × tan(FOVv/2)
FOVv = 2 atan(tan(FOVh/2) / a)
```

`Camera.fieldOfView` exprime le vertical. La Fondation conserve 90° horizontaux puis calcule la valeur verticale depuis `view.aspect`. À 16:9, cela donne environ 58,72° verticaux. À 21:9, environ 46,40°. Si un futur profil maintient le vertical, l’horizontal varie selon le ratio. Documente ce choix et affiche à l’utilisateur l’axe qu’il règle. Utilise le rapport du viewport actif, même sur une fenêtre redimensionnée ou une cible de rendu recadrée. La résolution interne n’altère le champ que si le viewport ou la projection change. [Camera.HorizontalToVerticalFieldOfView Unity 6.6](https://docs.unity3d.com/6000.6/Documentation/ScriptReference/Camera.HorizontalToVerticalFieldOfView.html) · [Exemple C#](../assets/examples/CameraMotionMath.cs)

## Ajouter une variation optionnelle

1. Réserve un FOV base réglable à l’exploration. Le sprint peut proposer un apport de quelques degrés selon la vitesse réellement atteinte. Calibre ce montant avec une comparaison en mouvement, puis borne le champ effectif. Sur un mur ou lors du freinage, la vitesse résolue réduit la contribution.
2. Interpole l’apport, par exemple avec des demi-vies différentes pour entrée et sortie. Les changements de profil et de ratio recalculent la projection depuis la valeur de référence, sans accumuler d’angles. Le réglage FOV dynamique à zéro donne le champ utilisateur constant. Conserve le contrôle direct du regard au même gain, sauf si une sensibilité par zoom explicite a été prévue.
3. Pour une caméra physique, renseigne la focale et le capteur et vérifie le `Gate Fit`. La modification simultanée de `fieldOfView` et de la focale multiplie les écrivains de la même projection. Donne ce choix au propriétaire du mode actif. [Caméra physique](physical-camera-optics.md)

## Vérifier sur écrans classiques et larges

Reprends une mire à bords rectilignes, un arbre ou tronc proche et un repère au loin. Compare 16:9, 16:10 et 21:9 dans le même point de vue. Change ratio pendant une marche et un sprint, puis désactive l’effet pendant une transition. Mesure angles h/v, durée d’évolution, aspect et vitesse à l’image. Inspecte marge du near plane et étirement perceptuel près des bords. Un ultrawide peut révéler des effets ou collisions latérales auparavant hors cadre. [Collisions](collision-management.md) · [Confort](motion-sickness-prevention.md)
