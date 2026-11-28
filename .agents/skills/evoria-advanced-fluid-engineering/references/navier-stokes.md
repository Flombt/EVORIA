# Navier–Stokes, transport et stabilité

## Modèle et hypothèses

Pour un milieu newtonien incompressible de masse volumique et viscosité uniformes, les équations en vitesse–pression s’écrivent ci-dessous. La pression en Pa impose la contrainte de divergence et `a` contient les accélérations externes, dont la gravité.

```text
∇·u = 0
∂u/∂t + (u·∇)u = -(1/ρ)∇p + ν∇²u + a
∂c/∂t + u·∇c = ∇·(D∇c) + s_c
```

La dernière relation transporte un scalaire comme une concentration ou une température pour un modèle à propriétés constantes. Pour une masse volumique variable, appliquer la conservation `∂ρ/∂t + ∇·(ρu) = s_ρ` et choisir la formulation pression/densité pertinente. L’approximation de Boussinesq conserve une densité de référence dans l’inertie et retient une anomalie faible dans la flottabilité. Les fluides viscoplastiques ou non newtoniens emploient la divergence d’un tenseur de contraintes choisi pour leur loi. [Rhéologie](non-newtonian-fluids.md) · [Thermique](thermal-fluid-dynamics.md)

Sur une grille MAC, placer les composantes normales de vitesse aux faces et la pression aux centres. Les opérateurs divergence et gradient doivent correspondre, y compris les faces solides et les frontières ouvertes. Une paroi impose la composante normale de sa propre vitesse. En no-slip, elle impose aussi la vitesse tangentielle. À une surface libre, tenir compte de la pression externe et du saut capillaire si résolu. Sur un domaine fermé à conditions de Neumann, fixer une référence de pression et vérifier que le bilan de flux rend le problème compatible.

## Décomposer un pas

1. Échantillonne les sources, la géométrie et le mouvement des frontières au même instant physique. Applique les forces, l’advection et la diffusion selon l’intégrateur choisi. Une advection semi-lagrangienne remonte le long du champ vers `x - u Δt`. La diffusion implicite réduit la contrainte de pas du terme visqueux, au prix d’une résolution supplémentaire.
2. Calcule la divergence de la vitesse provisoire `u*` et résous `∇²p = (ρ/Δt) ∇·u*` pour ce cas uniforme. Puis applique `u = u* - Δt ∇p/ρ`, en conservant les conditions aux faces.
3. Transporte l’interface ou les traceurs avec le champ corrigé suivant la séquence et l’échantillonnage choisis. Réserve une méthode conservative (par exemple volumes finis pour le traceur) aux quantités qui doivent fermer un bilan. Une advection semi-lagrangienne interpolée amortit et peut perdre un scalaire. Une correction MacCormack ou BFECC demande un limiteur pour éviter le dépassement des extrema.
4. Publie divergence, résidu de pression, pertes du traceur, flux aux bords, vitesse maximale et coût par étape. Pour Jacobi, mesure la convergence à résolution croissante. Un multigrille ou un gradient conjugué préconditionné peut accélérer les grandes grilles si l’opérateur et ses frontières sont compatibles.

Un bruit tourbillonnaire ou un confinement de vorticité peut restaurer des détails perceptuels après diffusion numérique. Le confinement injecte de l’énergie et mérite un coefficient, une limite et un cas de comparaison. Traite la dissipation artistique comme une entrée explicite.

## Pas, sous-étapes et diagnostics

- Utilise une horloge fixe pour le solveur. Pour chaque tick, calcule des sous-pas adaptés à `Δx`, aux vitesses, aux ondes et aux termes explicites. En advection explicite, la vitesse pertinente est la composante par axe ou le flux des faces. En eau peu profonde, la célérité locale ajoute `√(g h)`. Un pas de diffusion explicite centré en `d` dimensions à maille uniforme demande `Δt ≤ Δx²/(2 d ν)` pour le Laplacien standard. Une pression de SPH faiblement compressible implique aussi une vitesse d’onde acoustique artificielle.
- Choisis le budget de rattrapage à la conception. Signale les ticks différés ou tronqués et garde le temps consommé dans le journal. Conserve les états précédents pour interpoler le rendu. Pour un impact rapide, vérifie la distance parcourue entre deux tests de paroi et utilise un test balayé ou des sous-pas si le mouvement traverse une maille ou une épaisseur utile.
- Contrôle convergence, flottabilité, vitesse aberrante et nombres non finis au premier passage qui les produit. Mesure en comparaison avec `Δx/2` ou `Δt/2` selon le symptôme. Comparer à 30, 60 et 120 Hz de rendu avec la même trajectoire horodatée révèle une dépendance accidentelle au framerate.
- Au repos, vérifie niveau et débits nuls après projection. Dans une boîte fermée, relève divergence et dérive de masse. Pour les sources et sorties ouvertes, mesure sur la frontière et ajoute l’intégration des sources au bilan. Une dérive qui suit la caméra signale souvent une réinitialisation du domaine plutôt qu’une instabilité du schéma. [Diagnostic](fluid-debugging.md) · [Laboratoire](validation-benchmarks.md)

[Stable Fluids, Stam](https://www.dgp.toronto.edu/~stam/reality/Research/pdf/ns.pdf) · [Décomposition GPU de Navier–Stokes, Harris](https://developer.nvidia.com/gpugems/gpugems/part-vi-beyond-triangles/chapter-38-fast-fluid-dynamics-simulation-gpu)
