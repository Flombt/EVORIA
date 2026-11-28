# Mécanique des fluides et choix de méthode

## Décrire le phénomène

Mesure la taille caractéristique `L`, la vitesse `U`, l’épaisseur ou profondeur `h` et la durée observée. Prends le diamètre pour une goutte, la profondeur hydraulique pour le Froude d’un cours d’eau et la maille pour le Courant numérique. Deux scènes peuvent partager un matériau et relever de régimes différents.

| Grandeur | Relation et unités SI | Décision dans Evoria |
|---|---|---|
| Masse volumique `ρ` | Masse sur volume, kg/m³. La densité relative est le rapport à une référence et est sans unité. | Couplage gravité, flottabilité, stratification, inertie |
| Viscosité dynamique `μ` et cinématique `ν` | `μ` en Pa·s, `ν = μ/ρ` en m²/s | Dissipation et résistance au cisaillement. Pour un fluide newtonien, contrainte de cisaillement `τ = μ γ̇`. |
| Pression | Au repos et à `ρ` uniforme `p = p_surface + ρ g h` en Pa. `q = ρ U²/2` est la pression dynamique de référence. | Caler la colonne d’eau et l’échelle des impacts. Appliquer Bernoulli uniquement le long d’une ligne de courant dans son domaine de validité. |
| Compressibilité | `β_T = (1/ρ)(∂ρ/∂p)_T` en Pa⁻¹, module volumique `1/β_T` | Approximation incompressible si les variations relatives de `ρ` sont faibles. À faible Mach, un gaz chauffé peut encore varier en densité par dilatation. |
| Tension interfaciale `σ` | N/m. Pour une interface sphérique, saut de pression `2σ/R` avec `R` en m. | Arrondi des gouttes et jets, coalescence et capillarité. L’adhésion au solide se lit dans l’angle de contact et son hystérésis. |
| Poussée d’Archimède | `F_b = -ρ V_immergé g⃗` pour un fluide de masse volumique uniforme. | Appliquer au centre de volume immergé. Pour un profil stratifié, intégrer le poids des tranches déplacées. |

Dans un domaine fermé, la conservation de masse impose la constance de la masse totale. Dans un domaine ouvert, suivre les flux aux frontières et les sources, notamment évaporation et infiltration si elles sortent du domaine choisi. La quantité de mouvement évolue avec les forces et les flux. La dissipation visqueuse convertit de l’énergie mécanique en chaleur. Pour juger un solveur graphique, examiner les bilans qu’il revendique et annoncer les effets d’amortissement ajoutés.

| Nombre | Calcul | Lecture |
|---|---|---|
| Reynolds | `Re = U L/ν` | Inertie sur viscosité. Un écoulement laminaire conserve des structures ordonnées. Un régime turbulent présente des fluctuations et des tourbillons sur plusieurs échelles. La transition dépend des obstacles, de la rugosité, de la géométrie et des perturbations. |
| Weber | `We = ρ U² L/σ` | Inertie sur capillarité. Un Weber plus élevé favorise la déformation ou la fragmentation selon la géométrie d’impact. |
| Froude | `Fr = U/√(g D_h)` en eau peu profonde, `D_h = A/T` pour aire mouillée `A` et largeur de surface `T` | Sous-critique si `Fr < 1`, une perturbation peut remonter le courant. Supercritique si `Fr > 1`, elle est advectée vers l’aval dans ce modèle. Utiliser au voisinage des seuils et rapides. |
| Courant | `C = U_max Δt/Δx` en advection simple | Rapport entre déplacement et maille. Inclure la vitesse d’onde `√(gh)` pour l’eau peu profonde et appliquer la borne du schéma retenu. |
| Péclet | `Pe = U L/α`, `α = k/(ρ c_p)` en m²/s pour la chaleur | Prioriser transport par courant ou diffusion thermique. Adapter la diffusivité pour un soluté. |

La vorticité `ω = ∇ × u` caractérise la rotation locale. Un tourbillon derrière un rocher peut être rendu par un champ stationnaire et des traceurs. Si sa dynamique détermine le transport ou la réponse à un changement de débit, évalue une grille. Les conditions aux limites contrôlent le résultat autant que le modèle. Distingue paroi imperméable avec ou sans glissement, niveau ou débit imposé à l’entrée, sortie ouverte, surface libre et interfaces entre phases. Au solide mobile, spécifie sa vitesse normale.

## Comparer les représentations

`N` désigne les particules, `G` les cellules actives, `k` les voisins moyens et `I` les itérations. Les ordres ci-dessous comptent le travail dominant par pas ou mise à jour.

| Méthode | Atout et observable | Coût et mémoire | Limite et choix GPU |
|---|---|---|---|
| UV advectés, maillage et champ vectoriel | Sens de courant stable, motifs et remous placés | Calcul par vertex/pixel et cartes `O(G)` | État hydrologique externe. Vérifier l’aliasing et le coût des lectures plutôt qu’ajouter du calcul par défaut. |
| Gerstner | Crêtes, silhouette et déplacement horizontal d’un groupe de vagues | `O(K)` par vertex pour `K` vagues, paramètres `O(K)` | Limiter la pente cumulée et adapter la tessellation. [Océans](ocean-rendering.md) |
| Spectre FFT | Houle multiéchelle sur une grande surface | `O(G log G)` et `O(G)` par cascade spectrale, plusieurs champs intermédiaires | Domaine périodique et synchronisation entre étapes FFT. Utiliser des bandes distinctes et envelopper la transition côtière. |
| Heightfield de rides | Impacts, perturbations de faible amplitude | `O(G)` par sous-pas, deux états ou plus en 2D | Une hauteur par colonne. CFL du schéma d’ondes et frontières réfléchissantes à contrôler. |
| Réservoirs connectés | Stock, niveau moyen et débit par tronçon | `O(V + E)` pour `V` stocks et `E` échanges, état compact | Fréquence faible et coût CPU mesurable. La répartition spatiale des vitesses vient d’un champ prescrit. [Hydrologie](hydrological-cycle.md) |
| Équations d’eau peu profonde | Variations mesurables de niveau et débit, drainage et inondation | `O(G)` et `O(G)` par sous-pas en volumes finis, buffers d’état et de flux | Vitesse moyennée sur la profondeur. Pas d’axe vertical résolu. Traiter sec/mouillé et stabilité CFL. [Rivières](river-hydrodynamics.md) |
| Grille eulérienne incompressible | Circulation ou volume advecté avec frontières explicites | `O(I G)` pour une projection itérative classique et `O(G)`, fortement dépendant de la résolution en 3D | Bande passante et convergence de pression. Ajouter une interface pour un liquide à surface libre. [Navier–Stokes](navier-stokes.md) |
| SPH ou PBF | Jets et petits volumes interactifs, obstacles en 3D | Tri/binning puis `O(I N k)` suivant méthode, `O(N + G)` avec grille de hash, plus si listes explicites | Coût variable avec la concentration, collision et reconstruction. [Méthodes particulaires](sph-pbf-flip-mpm.md) |
| FLIP ou APIC | Gouttes, surface libre énergique et obstacles complexes | Transferts sur stencil, projection `O(I G)`, état `O(N + G)` | Dispersion du scatter, atomiques et surface libre, coût 3D sensible à la zone réellement active. [Méthodes hybrides](sph-pbf-flip-mpm.md) |
| MPM | Déformation plastique, neige humide ou mélange pâteux avec loi constitutive | `O(N s + G)` explicite pour stencil `s`, état matriciel par particule et grille temporaire | Paramètres constitutifs, CFL élastique et stabilité. Justifier la solidité persistante ou le passage fluide–solide. |
| SDF | Distance signée aux obstacles, normales et surfaces implicites | Échantillonnage local par requête, champ dense `O(G)` ou tuiles | Représentation géométrique utilisable avec plusieurs solveurs. Vérifier l’épaisseur représentable et le signe sur une coupe. [Calcul GPU](gpu-fluid-simulation.md) |

Monte en complexité si l’observable change. Dupliquer l’état d’un même flux entre un solveur et un effet visuel crée des divergences de niveau et de vitesse. Partager la phase, le champ ou le débit de référence aux interfaces permet de combiner des méthodes sans doubler les flux. Pour température, mélanges et gaz, ouvrir les [transferts thermiques](thermal-fluid-dynamics.md), les [interactions](fluid-interactions.md) ou le [guide des gaz](gaseous-fluids.md) selon le besoin.

[Formulations et propriétés de référence au NIST](https://webbook.nist.gov/chemistry/fluid/) · [Équations utilisées en simulation graphique, Harris](https://developer.nvidia.com/gpugems/gpugems/part-vi-beyond-triangles/chapter-38-fast-fluid-dynamics-simulation-gpu)
