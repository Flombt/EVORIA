# Rhéologie non newtonienne

## Associer la loi au comportement

Considère des grandeurs de cisaillement positives `γ̇` en s⁻¹ et `τ` en Pa. Pour un fluide généralisé newtonien en 3D, le scalaire de déformation peut être `γ̇ = √(2 D:D)`, avec `D` partie symétrique de `∇u`. La contrainte visqueuse suit alors `2 μ_app D`. Pour la mémoire élastique, une variable de contrainte supplémentaire est recherchée.

| Observation | Modèle et paramètres | Limite d’usage |
|---|---|---|
| Viscosité diminue quand le cisaillement augmente (pseudoplastique) | Loi de puissance `τ = K γ̇^n` avec `0 < n < 1` et `K` en Pa·sⁿ. Carreau ou Cross si plateaux mesurés. | Une loi de puissance doit être limitée à une plage de cisaillement. Peinture, latex et gels peuvent demander aussi un seuil ou de la mémoire. |
| Rhéoépaississement | Même loi avec `n > 1` sur la plage mesurée ou loi à transition | En dehors de la plage, valider un plateau ou adapter le modèle à la suspension. |
| Viscoplasticité avec seuil et pente constante | Bingham `τ = τ_y + μ_p γ̇` après seuil. `τ_y` en Pa et `μ_p` en Pa·s. | En dessous du seuil, un modèle idéal reste sans écoulement de cisaillement. |
| Seuil et pente variable | Herschel–Bulkley `τ = τ_y + K γ̇^n` après seuil | Plusieurs paramètres à estimer sur une courbe. Vérifier séparément le départ du front et sa vitesse après le seuil. |
| Reprise élastique, mémoire ou fil prolongé | Maxwell ou Oldroyd-B sur une plage adaptée, en ajoutant temps de relaxation `λ` et viscosité polymérique | Évaluer le nombre de Weissenberg `Wi = λ γ̇`, la stabilité et la limitation du modèle pour une forte extension. |
| Viscosité diminue au cours du cisaillement et remonte au repos (thixotropie) | État de structure `a ∈ [0,1]` avec reconstruction au repos et destruction dépendante du cisaillement | Calibrer temps de récupération et cycle aller-retour. Distinguer cette mémoire d’un simple rhéofluidifiant instantané. |

## Discrétiser et tester

La division `μ_app = τ/γ̇` crée une singularité près du repos pour un seuil. Une approximation régularisée remplace la contribution Bingham `τ_y/γ̇` par `τ_y (1 - exp(-m γ̇))/γ̇` avec `m` en s et limite `τ_y m` quand `γ̇` tend vers zéro. En calcul explicite, une forte viscosité apparente restreint le pas. Une régularisation autorise une lente déformation sous contrainte. Quantifie ce fluage sur la durée du plan. Si une empreinte doit rester quasi statique, compare une solution constitutive appropriée sur grille ou un modèle élastoplastique, par exemple MPM. [MPM](sph-pbf-flip-mpm.md)

1. Reproduis deux taux de cisaillement et un cycle de repos si la matière est thixotrope. Pour une couche sur pente, `τ_fond ≈ ρ g h sin(θ)` donne une comparaison simple au seuil. Consigne `h` et `θ` avant et après le test.
2. Fixe la plage du profil, estime les coefficients à partir de mesures ou de références et documente leur origine. Pour la matière viscoélastique, teste le relâchement après déformation et observe les filaments dans un gros plan contrôlé.
3. Réserve les champs constitutifs persistants aux effets qui en dépendent. Pour une boue de berge hors interaction, une carte d’épaisseur et une trace statique contrôlée peuvent suffire. Pour des traces jouables, mesure géométrie, vitesse de reprise et rétention de l’empreinte.
4. Compare la même matière à deux pas et résolutions. Un pseudo-seuil qui change fortement avec `Δt` ou la grille demande de revoir la régularisation et l’intégrateur.

[Herschel et Bulkley](https://link.springer.com/article/10.1007/BF01432034) · [Profil et unités](fluid-properties.md) · [Cas de validation](validation-benchmarks.md)
