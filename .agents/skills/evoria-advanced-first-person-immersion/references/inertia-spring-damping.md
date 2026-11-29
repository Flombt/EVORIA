# Inertie, ressorts et amortissement

## Choisir une réponse avec unités

| Méthode | Paramètre | Usage et limites |
|---|---|---|
| Interpolation linéaire sur une durée | Temps depuis début / durée | Transition au départ et à l’arrivée connus. Une remise à zéro à chaque image change la réponse. |
| Poursuite exponentielle | Demi-vie en s ou constante `λ` en s⁻¹ | Résidu réduit à intervalle régulier. `α = 1 - exp(-λ Δt)`, avec `λ = ln(2)/demi_vie`. Pour une cible constante, stable à différentes découpes du même temps. |
| `Mathf.SmoothDamp` | Durée caractéristique, vitesse interne, vitesse maximale, pas explicite | Lissage Unity pratique pour hauteur ou FOV. Conserve la variable de vitesse par instance et réinitialise-la aux changements de pose. Ignore un dt nul. |
| Ressort analytique | Fréquence propre `ω` en rad/s et rapport d’amortissement `ζ` | Contrôle indépendant de l’élasticité et du retour. Pour une cible variable, l’échantillonnage de la cible reste important. |

Pour l’écart `e = x - cible` à cible fixe, le modèle classique est `e'' + 2 ζ ω e' + ω² e = 0`. `ζ < 1` donne une réponse oscillante que l’on peut employer avec un faible poids sur un impact stylisé. `ζ > 1` amortit sans oscillations avec une récupération souvent plus longue. À `ζ = 1`, la réponse à un échelon depuis le repos s’approche rapidement de la cible sans dépassement. Une vitesse initiale forte peut tout de même franchir la cible. [Mathf.SmoothDamp Unity 6.6](https://docs.unity3d.com/6000.6/Documentation/ScriptReference/Mathf.SmoothDamp.html)

### Intégration exacte critique sur un pas

À cible constante sur `Δt`, pose `c = v_0 + ω e_0` puis calcule ce nouvel état.

```text
e_1 = (e_0 + c Δt) exp(-ω Δt)
v_1 = (v_0 - ω c Δt) exp(-ω Δt)
x_1 = cible + e_1
```

Le [code C#](../assets/examples/CameraMotionMath.cs) calcule cette réponse et un poids exponentiel. Pour une rotation secondaire de faible amplitude, traite les axes locaux ou un vecteur angulaire borné avant conversion en quaternion. Pour une rotation arbitraire, conçois un modèle sur orientations ou utilise l’interpolation quaternionique avec le plus court chemin. Évite une intégration Euler naïve d’un ressort raide à un pas variable.

## Choisir l’horloge et les limites

- Au freinage, distingue accélération du corps, filtre de vitesse de mesure et retard visuel. Un ressort secondaire sympathique à la vue ne compense pas une motricité lente. Sur la hauteur des yeux, borne la trajectoire par la clearance disponible, même si la cible est libre.
- Pour l’atterrissage, initialise la vitesse de la couche à partir de l’événement borné ou donne une cible temporaire. Quand une correction coupe une amplitude ou déplace sa référence, enlève la vitesse qui continuerait de pousser contre la limite.
- Pour une pause, applique une politique de temps planifiée. Le déplacement et les couches physiques suivent le temps de jeu, la caméra d’inspection peut utiliser le temps non mis à l’échelle. Au retour de téléportation, chargement ou pause avec mouvement non échantillonné, réinitialise. Un long dt peut être subdivisé ou traité comme discontinuité selon la provenance du signal.
- Compare un pas de 1 s à soixante pas de 1/60 s pour une cible constante, puis des pas irréguliers et une suite de cibles horodatées. Mesure l’écart, le dépassement et la vitesse de retour. Pour l’image, contrôle le mouvement avec la caméra et une mire fixe sur le parcours. [Horloges](camera-performance.md)
