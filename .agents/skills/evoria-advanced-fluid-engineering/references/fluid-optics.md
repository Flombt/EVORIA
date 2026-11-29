# Optique physique des fluides

## Interface, trajet et volume

Les angles de Snell–Descartes se mesurent par rapport à la normale. Pour deux indices réels `n_i` et `n_t`, `n_i sin(θ_i) = n_t sin(θ_t)`. Au-delà de l’angle critique `asin(n_t/n_i)` pour `n_i > n_t`, il y a réflexion interne totale. Mesure l’orientation de la normale et inverse le couple de milieux lorsque la caméra passe sous la surface. Pour eau–air avec `n_eau ≈ 1,33`, l’angle critique vu de l’eau est proche de 49°. Sur un plan lisse, les directions du reflet et du rayon transmis dérivent de la même normale. Pour une surface rugueuse, la distribution des micronormales élargit le reflet et modifie le lobe transmis.

La réflectance d’un diélectrique à incidence normale est `F0 = ((n_i - n_t)/(n_i + n_t))²`. Pour air–eau, elle vaut environ 2 %. À incidence rasante, Fresnel accroît la réflexion. Un shader simple peut employer Schlick `F = F0 + (1 - F0)(1 - cos θ)^5` pour un lobe diélectrique et traiter séparément la réflexion interne totale. Sur un conducteur, l’indice est complexe et le lobe réfléchi peut être coloré. Utilise un shader conducteur si l’eau n’est pas le modèle du matériau, par exemple pour un métal fondu. [Optique des diélectriques et conducteurs, PBRT](https://www.pbr-book.org/4ed/Reflection_Models/Specular_Reflection_and_Transmission)

Dans un milieu homogène, `T(λ, ℓ) = exp(-σ_t(λ) ℓ)` atténue un rayon direct sur un trajet `ℓ` en mètres. `σ_t = σ_a + σ_s` en m⁻¹ somme absorption et diffusion hors du rayon. Le rayonnement reçu comporte aussi la lumière diffusée vers la caméra et parfois l’émission. Dans un liquide clair, le terme diffus peut être simplifié. Pour un fluide trouble, conserve une dépendance à l’éclairage et à l’épaisseur plutôt qu’un alpha constant. L’épaisseur optique est `τ = ∫ σ_t ds`. Le trajet dépend de l’angle et des frontières, donc distinguer profondeur verticale, épaisseur géométrique d’un film et distance parcourue. [Transmittance, PBRT](https://www.pbr-book.org/4ed/Volume_Scattering/Transmittance) · [Mesures spectrales de l’eau pure, Pope et Fry](https://pubmed.ncbi.nlm.nih.gov/18264420/)

```hlsl
// Coefficients en m^-1 et distance en mètres, toutes entrées linéaires.
float3 FluidTransmittance(float3 extinction, float distanceMeters)
{
    return exp(-max(extinction, 0.0) * max(distanceMeters, 0.0));
}
```

À coefficients constants, doubler le trajet donne `T(2ℓ) = T(ℓ)²`, un test simple des conversions. Pour une transmission de 50 % à 2 m dans un canal, `σ_t = -ln(0,5)/2 ≈ 0,347 m⁻¹` pour le rayon direct. Applique une seule fois l’atténuation sur chaque portion du trajet partagé par le matériau et le volume. Calibre en espace linéaire avec exposition fixe et laisse le tonemapping au pipeline.

## Reflets et réfraction en HDRP

| Source | Usage pertinent | À vérifier sur le mouvement |
|---|---|---|
| Ciel et sondes de réflexion | Repli directionnel ou local, cohérent hors écran. Sondes corrigées par proxy pour les espaces adaptés. | Parallaxe au bord du plan d’eau, fondu entre sondes et coût des mises à jour. |
| Screen Space Reflections | Détails dynamiques présents dans les buffers de la caméra | Perte en bord de cadre, objets masqués ou hors écran, accumulation temporelle et repli effectif pour l’eau. |
| Sonde planaire | Surface approximativement plane où un reflet proche est structurant | Cadrage, coût du rendu réfléchi, déformation si la surface s’écarte du plan et culling. |
| Ray tracing compatible | Comparaison sur plateforme HDRP adaptée si le reflet de géométrie hors écran est nécessaire | Support matériel et API, coût et qualité à faible échantillonnage. Vérifier ce que les surfaces d’eau peuvent refléter et leur participation au reflet. |

Pour une réfraction écran, pars de la profondeur opaque et de la couleur disponibles au point d’injection effectif. Rejette un échantillon réfracté qui pointe vers un objet au premier plan ou hors des buffers et mélange vers un repli stable. Sur une transparence superposée, inspecte l’ordre des surfaces et la prépasse de profondeur avant de retoucher l’IOR. Choisis le modèle d’épaisseur du matériau à partir de sa forme et de distances mesurables. Les options de réflexion et de réfraction sont spécifiques au shader, à l’Asset et aux Frame Settings. [Réflexions HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Reflection-in-HDRP.html) · [Modèles de réfraction HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/refraction-models.html) · [Intégration](hdrp-integration.md)

## Films minces, caustiques et dispersion

Un film tel qu’une nappe d’huile forme deux interfaces. Leur différence de trajet optique comprend environ `2 n_film d cos θ_film`, avec `d` l’épaisseur, et le déphasage des réflexions. Calcule la couleur via un modèle ou LUT angulaire/épaisseur adapté à un intervalle optique, puis module selon le masque de couverture issu du courant. Une dispersion chromatique exige une dépendance de l’indice à la longueur d’onde et mérite une vue qui la montre. Quand le film s’épaissit ou se brouille, sa réponse peut sortir du régime d’interférence visuellement lisible. Évalue une photo comparable avant de généraliser la saturation.

Les caustiques concentrent la lumière réfractée à la surface. Commence avec la fonction Water lorsque compatible, ou une projection animée orientée par la lumière et limitée aux récepteurs immergés. Fais évoluer l’échelle et la netteté selon profondeur et mouvement. Atténue par turbidité et ombres. Une projection avancée peut réfracter des échantillons depuis les normales, accumuler leur éclairement dans une grille puis projeter sur les récepteurs. Contrôle repli, variation d’énergie et filtrage. Compare eau immobile, lumière oblique, fond profond et surface trouble. [Vision sous-marine](underwater-rendering.md) · [Qualité visuelle](visual-quality-standards.md)
