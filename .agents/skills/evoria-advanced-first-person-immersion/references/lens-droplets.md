# Gouttes optiques, buée et traînées

## Donner une origine à l’effet

Une goutte dans l’air appartient au paysage. Une goutte fixée à une lentille appartient à la surface optique du mode Cinematic Lens. En Human Vision, garde l’effet désactivé ou transitoire et très faible, avec une commande indépendante. La pluie directe, l’embrun, la buée et la sortie de l’eau sont des entrées de l’état optique. Le retour à une zone abritée interrompt le dépôt direct. Les gouttes présentes peuvent se réorganiser, couler et disparaître.

| État | Données et mise à jour |
|---|---|
| Dépôt | Coordonnée optique, rayon, âge et volume relatif. Échantillonner avec une graine et un débit selon l’exposition ou une impulsion. |
| Adhésion | Centre et contour varient selon l’âge et les accélérations du mode photo. Une partie reste accrochée jusqu’à un seuil choisi. |
| Coalescence | Deux gouttes proches fusionnent. Conserver un volume relatif et recalculer forme et rayon selon le modèle 2D ou volumique utilisé. |
| Ruissellement | Projeter la gravité sur le plan optique, intégrer une vitesse bornée et tracer une pellicule qui s’estompe. Inclure la variation de cadrage et désactiver la poussée du vent sous abri si justifié. |
| Séchage ou détachement | Diminuer couverture et épaisseur. Relâcher l’état lors d’un changement de mode ou d’une téléportation selon le contrat. |

Pour quelques gouttes, une liste compacte ou un petit atlas d’instances paramétrées suffit. Pour des traînées nombreuses, compare simulation en texture ping-pong ou VFX ancré à l’objectif. Conserve les dimensions de gouttes cohérentes quand la fenêtre change d’aspect. Évite les resets synchrones ou une seule texture figée. Si l’objectif est incliné, projette l’accélération sur les axes de la lentille. Une caméra horizontale et une vue vers le sol ont des directions visuelles de ruissellement différentes.

## Calcul de réfraction approché

Génère une hauteur ou une normale 2D par goutte, et un masque d’épaisseur ou de couverture pour borner le déplacement. Échantillonne une source couleur lisible avec `uv + offset`. Filtre le raccord et borne les UV au viewport courant. Le [calcul HLSL d’exemple](../assets/examples/CameraLensDistortion.hlsl) prend un gradient, un masque et un déplacement maximal en pixels internes. La passe qui l’utilise décide quelle texture est valide, convertit les UV vers son RTHandle et respecte l’ordre de rendu. Échantillonne dans une ressource lisible distincte de la destination lorsque la passe lit la couleur. Pour la résolution dynamique et DLSS, utilise les helpers HDRP appropriés au chemin choisi. [Custom post-processing et résolution dynamique HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/custom-post-processing-dynamic-resolution-dlss.html) · [Intégration](hdrp-integration.md)

Rejoue une pluie, une sortie d’eau et un abri avec un point de mire lisible. Compare lentille désactivée, faible et photo. Mesure couverture, amplitude en pixels, délai de disparition, comportement sur les bords et coût GPU. Vérifie historique temporel et changement de ratio. [Vision sous-marine](underwater-vision.md) · [Optique physique](physical-camera-optics.md)
