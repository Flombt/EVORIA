# Mesurer la lumière et raisonner sur le PBR

## Quantités et géométrie

| Grandeur | Radiométrie | Photométrie photopique |
|---|---|---|
| Flux total | W | lumen (lm) |
| Intensité par angle solide | W/sr | candela (cd = lm/sr) |
| Flux incident par aire | irradiance (W/m²) | éclairement (lx = lm/m²) |
| Flux par aire projetée et angle solide | radiance (W/(m²·sr)) | luminance (cd/m²) |

La conversion photométrique applique une sensibilité spectrale à la grandeur radiométrique. La constante SI de 683 lm/W s’applique au rayonnement monochromatique à 540 THz dans sa définition. Une conversion générale nécessite le spectre et la fonction photopique. Pour les sources, relève distribution spectrale ou chromaticité, intensité, taille et unités. La CCT décrit une chromaticité par proximité du lieu planckien. Deux spectres de même CCT peuvent rendre les matériaux différemment. Une émission saturée, une raie ou une aurore se décrit par chromaticité ou spectre adapté. [BIPM](https://www.bipm.org/documents/20126/27085544/bipm%20publication-ID-3320.pdf/) · [NIST, réalisation de la candela](https://www.nist.gov/pml/sensor-science/optical-radiation/realization-candela)

Pour une petite source isotrope dans le vide, `I = Φ/(4π)` et `E = I max(0, cos θ)/r²`. Un spot utilise sa distribution angulaire. Une aire étendue proche demande une intégration sur l’angle solide. Le Directional HDRP indique un éclairement sur plan normal au rayon et conserve l’intensité avec la distance. Pour un capteur horizontal dégagé, `E_h = E_n max(0, sin α) + E_ciel,h` avec élévation α et ciel diffus mesuré séparément. Prévoir un terme additionnel si la mesure reçoit des rebonds de l’environnement. Utilise 1 m par unité. [Unités d’éclairage HDRP 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Physical-Light-Units.html)

## Points de départ et incertitude

| État | Ordre de grandeur et géométrie | Utilisation |
|---|---|---|
| Soleil haut, éclairement direct normal de la scène | Ordre de 10⁵ lx sous ciel clair. Le manuel HDRP donne 110–120 klx pour soleil brillant sans protocole instrumenté. | Repère d’auteur. Mesurer ou modéliser le direct normal au site, puis projeter sur le plan au test. Déclarer la contribution diffuse séparément. |
| Ciel dégagé ou couvert, ciel seul | Le manuel cite ~20 klx de ciel bleu à midi et 1–2 klx en couvert. Orientation, nuages, site et incertitude de ces exemples ne sont pas fournis. | Utiliser le plan horizontal masqué du direct pour caractériser le diffus. Les nombres du manuel orientent un premier essai, puis chaque profil prend ses propres données. |
| Échantillonnage naturel jour–crépuscule | Spitschan et al. ont mesuré l’irradiance spectrale en Pennsylvanie sur un plan horizontal, en intégrant l’hémisphère supérieur avec pondération cosinus. Les spectromètres ont été étalonnés en absolu de 380 à 780 nm. | Pour obtenir des lux, appliquer la pondération photopique aux données du site. La mesure contient direct projeté et diffus. Utiliser les paramètres et limites instrumentales décrits dans l’article. [Mesures spectrales](https://pmc.ncbi.nlm.nih.gov/articles/PMC4895134/) |
| Pleine lune dégagée | 0,05–0,10 lx typiques proposés pour l’été tempéré, jusqu’à ~0,20 lx d’éclairement total dans la campagne de Jürgen Krieg. | Utiliser phase photométrique, élévation, distance et atmosphère. Exclure la lumière parasite de la mesure de référence. |
| Nuit sans lune | La campagne de Krieg relève ~0,0005 lx au minimum sous couverture nuageuse, environ 0,00125 lx ou davantage dans ses relevés avec couverture <90 %. Le manuel Unity indique ~0,002 lx pour nuit étoilée avec airglow. | Identifier le ciel, les nuages, la pollution lumineuse et la sensibilité de l’instrument. Mesurer l’ambiant sur plan plutôt que créer une source directionnelle. |

Les plages ci-dessus décrivent des situations et des composantes différentes. Pour réutiliser une valeur, relever date, lieu, géométrie et orientation du capteur, calibrage, champ de mesure, biais de ciel artificiel, source, plage et incertitude disponible. Consigner « inconnue » si elle manque. La luminance d’un ciel en cd/m² nécessite son intégration angulaire pour estimer les lux reçus. [HDRP, estimations](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Physical-Light-Units.html) · [Kyba, Mohar et Posch, 2017](https://doi.org/10.1093/astrogeo/atx025) · [Krieg, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8526603/)

## Transport, BRDF et vérification

Pour une surface opaque, `Lₒ(x, ωₒ) = Lₑ(x, ωₒ) + ∫Ω fᵣ(x, ωᵢ, ωₒ) Lᵢ(x, ωᵢ) max(0, n·ωᵢ) dωᵢ`. La visibilité de la source ou du prochain point et la transmission du milieu entrent dans le calcul de `Lᵢ`. Une BSDF inclut réflexion et transmission. Un modèle de diffusion dans un matériau peut transmettre entre des points de surface différents. Les milieux participants ajoutent extinction et émission/diffusion le long du trajet. [Equation de rendu, Kajiya](https://doi.org/10.1145/15886.15902) · [PBRT, transport](https://pbr-book.org/4ed/Light_Transport_I_Surface_Reflection/The_Light_Transport_Equation)

- Pour les microfacettes, D distribue l’orientation des demi-vecteurs, G modélise le masquage et l’ombrage microgéométriques, F la fraction réfléchie. La BRDF spéculaire simple s’écrit `D G F / [4(n·ωᵢ)(n·ωₒ)]` sur l’hémisphère valide. Une rugosité plus élevée élargit la réponse. Vérifier le mapping du slider perceptuel vers le paramètre de distribution avant de comparer deux shaders. L’effet apparent de la rugosité dépend aussi de la source et de l’exposition. [Heitz, masquage et ombrage](https://jcgt.org/published/0003/02/03/)
- La normale géométrique oriente la surface réelle, sa silhouette et les intersections. La shading normal oriente la réponse locale. Gérer les deux faces, les tangentes interpolées et les réflexions incompatibles avec la surface. Vérifier à incidence rasante. Les lobes de réflexion, diffusion et transmission se partagent le flux. Un coat modifie la lumière disponible aux lobes situés sous l’interface.
- Contrôler une extension sur une surface de Lambert de référence et un ensemble de sphères. Faire varier rugosité, angles rasants, metallic, épaisseur nulle/max et lumière nulle. Rechercher valeurs non finies, blanchiment de bord, lumière sans source, énergie de sortie supérieure à celle reçue en intégrant les lobes, et artefacts de normales. Comparer à l’éclairage uniforme d’une enceinte de radiance constante et aux témoins natifs. Vérifier le coût par passe.
- Le direct natif résout lumière et ombres. Le diffus indirect vient du ciel et des techniques de GI effectivement utilisées. La contribution spéculaire indirecte lit l’environnement et les méthodes de réflexion. Les volumes traitent la lumière du trajet. L’exposition et l’affichage mappent le signal en fin de chaîne. Inspecte chaque contribution dans le Frame Debugger et le Rendering Debugger selon l’[intégration](compatibility.md).

## Choix rapide des sources

| Besoin | Candidat et test |
|---|---|
| Soleil ou lune | Directional. Fixer direct normal, direction, diamètre apparent, budget unique de cascades et association au disque. |
| Flamme, braises, lanterne, bougie, torche ou éclairage électrique | Point/Spot pour source locale ou faisceau. Area si la taille est visible et la version le permet. Décrire portée, distribution, couleur, ombre et volumétrie. Tester cookie ou IES si le faisceau le justifie. |
| Lave, bioluminescence et objet émissif | Émission pour l’apparence de la surface. La contribution au voisinage dépend du bake, des méthodes d’indirect compatibles ou d’une lumière locale pilotée par le même état. Borner le nombre de sources et le scintillement. |
| Environnement et événements | Ciel et sondes pour lumière d’environnement. VFX émissif pour tracés, avec source réelle synchronisée si les surfaces doivent être éclairées. |

Pour un Point/Spot, vérifier les modes lumen, cd et lux à distance de référence dans le type choisi. Pour les Area, vérifier la luminance en nits ou le flux en lumen et les restrictions par forme. EV100 peut aussi servir de paramètre dans certains modes HDRP. Sépare cet usage des réglages caméra. La puissance électrique reste une grandeur distincte. [Propriétés Light HDRP 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/reference-light-component.html)
