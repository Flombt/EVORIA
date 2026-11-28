# Océans, houle et littoral

## Choisir la surface et décomposer les échelles

Commence par la surface `Ocean, Sea, or Lake` de HDRP pour un horizon, avec bandes de houle et de rides séparées. Pour un plan d’eau calme, teste `Pool` ou une surface locale avant une grande grille. Utilise une somme de Gerstner si la direction, la phase et la silhouette doivent être contrôlées. Adopte une FFT personnalisée si la couverture spectrale, les champs exportés ou le littoral justifient un solveur dédié. Rejoue la même vue mer ouverte, une vue basse qui montre la silhouette et un trajet côte–large. [HDRP Water 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/water-water-system-simulation.html)

Pour chaque composante, fixe direction horizontale `d`, amplitude `A`, longueur `λ`, nombre d’onde `k = 2π/λ`, fréquence angulaire `ω` et phase initiale. La gravité donne `ω² = g k tanh(k h)` pour une profondeur uniforme `h` en théorie linéaire. La célérité de phase vaut `ω/k`. Pour une Gerstner, utilise la même phase pour l’élévation et le décalage horizontal, puis calcule les normales depuis les dérivées de la surface. Garder `Σ |q_i k_i A_i| < 1` donne une marge contre les replis horizontaux pour des facteurs de déplacement `q_i`. Réserve les très petites longueurs d’onde aux normales et à une rugosité à distance. La dispersion capillaire des petites rides ajoute `σ k³/ρ` au terme gravitaire dans le modèle linéaire.

Un spectre génère des composantes complexes cohérentes en phase et conjugaison. La FFT inverse produit déplacement, pentes et éventuellement un champ de compression. Utilise des bandes spatiales peu redondantes pour la houle distante, les vagues locales et les détails proches. Contrôle leur variance cumulée, la périodicité des tuiles, le raccord des normales, les échelles aliasées et le coût des FFT par cadence. Une représentation de crêtes via le jacobien du déplacement peut alimenter une source d’écume. [Notes de Tessendorf](https://jerrytessendorf.blogspot.com/2011/10/simulating-ocean-surface-jerry.html)

| État visuel | Réglages à varier ensemble |
|---|---|
| Calme | Faible houle et rides peu contrastées, reflets lisibles, écume surtout aux obstacles |
| Légèrement agité | Rides orientées par le vent, une houle longue discrète |
| Houle modérée | Bandes séparées, direction de houle distincte du courant, hauteur et période suivies |
| Forte houle | Crêtes marquées, zones intermittentes d’écume, ressac plus présent |
| Tempête | Spectre plus large, embruns, visibilité réduite et horizons intermittents selon le cadrage |
| Extrême | Scénario dédié avec contrôles de débordement, visibilité, caméra et coût au pic |

Échantillonne l’état de vent publié par la météo. Interpole les amplitudes et directions ou croise deux spectres à phases cohérentes. Le niveau marin de marée évolue sur une horloge lente. Le courant de surface advecte l’écume et les débris et conserve son propre champ. Documente la hauteur et la période des vagues retenues, observées ou estimées, ainsi que la convention de mesure. [Vagues et vent NOAA](https://oceanservice.noaa.gov/facts/wavesinocean.html) · [Marées NOAA](https://oceanservice.noaa.gov/facts/tides.html)

## Raccorder la côte et l’horizon

1. Échantillonne la bathymétrie en mètres et repère transition profonde, zone de shoaling, déferlement, jet de rive et retour vers la mer. En s’approchant, la célérité, la longueur et la direction changent avec la profondeur. Les crêtes se réorientent par réfraction et leur amplitude évolue avant dissipation au déferlement.
2. Superpose localement masque de profondeur, retard de phase et déplacement adapté à la bathymétrie. Ajoute des bandes d’écume advectées, une lame de ressac sur le sable et des impacts aux rochers. Calcule ou peins selon la vue. Les limites natives du déferlement sont détaillées dans [l’intégration HDRP](hdrp-integration.md).
3. Partage le niveau de marée entre les collisions simplifiées, les matériaux sable mouillé et les zones d’émission. Persiste la bande humide entre deux vagues. Si submersion et recul doivent réellement déplacer de l’eau, utilise une zone côtière avec [eau peu profonde](river-hydrodynamics.md) et injecte des conditions de bord cohérentes avec la houle.
4. Utilise un maillage plus dense face à la caméra et des anneaux ou tuiles plus espacés à distance. Préserve l’échelle monde et la phase entre tuiles, amortis les bandes dont les longueurs d’onde approchent le pas de géométrie et stabilise le déplacement lors des changements de LOD. Sur plusieurs kilomètres, vérifie répétitions, joints, précision caméra-relative et ciel reflété.

Vérifie le trajet de marqueurs depuis le large jusqu’au ressac. Associe une capture de profil du déferlement, une prise vers l’horizon et le coût au pic d’écume et d’embruns. [Écume](foam-bubbles-spray.md) · [Performances](fluid-performance.md)
