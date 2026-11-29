# Capillarité, gouttes et mouillage

## Quantifier l’échelle

Pour une interface entre deux phases, le saut de pression de Young–Laplace vaut `Δp = σ (1/R1 + 1/R2)` selon la convention de courbure. Cohésion et tension tendent à réduire l’aire d’interface. La gravité aplatit les grosses gouttes déposées, et la vitesse ou la traînée déforment les gouttes en vol. Le nombre de Bond `Bo = Δρ g L²/σ` compare poids et capillarité. La longueur capillaire `√(σ/(Δρ g))` donne environ 2,7 mm pour l’interface eau–air à température ambiante. Choisis `L` de façon constante si tu compares plusieurs cas. [IAPWS, tension de l’eau](https://iapws.org/technical-guidance/release/Surf-H2O)

La relation de Young à l’équilibre idéal est `σ_SV - σ_SL = σ_LV cos θ`, avec angle `θ` mesuré côté liquide et indices solide, liquide, vapeur. Sur un matériau réel, rugosité et hétérogénéité créent un intervalle entre angle avançant et angle reculant. Une goutte peut rester accrochée malgré une pente, puis se déplacer quand les conditions de contact sortent de cet intervalle. Garde les valeurs de référence pour les couples fluide–support. Le caractère hydrophile correspond à un mouillage plus étalé dans la géométrie considérée.

## Représenter adhésion, déplacement et perte

1. Construis une petite calotte liée à la normale et à un volume, puis fais varier l’angle ou le rayon de contact avec le matériau. Oriente la déformation selon la gravité tangentielle et le mouvement de la feuille. Une goutte suspendue s’allonge avant détachement si la gravité et les accélérations dépassent la rétention capillaire. Place la source au bord plutôt qu’au centre de la feuille.
2. Pour le glissement, mesure ou ajuste un seuil de rétention et une vitesse. Distingue angle statique et hystérésis avancée/recul, surtout pour de l’eau qui mouille une feuille cireuse ou une paroi. Sur une surface cannelée, guide les filets dans les vallées, et représente les sillons et la microstructure avec une carte indépendante du vent.
3. Pour fusionner deux gouttes, conserve la somme de leurs volumes si le stock est suivi, puis interpole la silhouette et recalcule la zone de contact. Une caméra macro peut justifier une surface implicite ou un solveur local. À distance, une goutte devient un lobe de reflet/normal ou une variation de film. Évite la persistance d’un bruit spéculaire pour des objets sous le pixel.
4. Rends la transmission en tenant compte de la normale et de la trajectoire dans la goutte. Vérifie le gain du détail sur la lumière et le mouvement. Un film continu répond à l’épaisseur et à la matière sous-jacente, avec une normale atténuée par rapport au support sec.

Teste des volumes égaux déposés sur deux surfaces de mouillabilité différente, puis incline lentement le support. Mesure rayon de contact, angle de départ et trajectoire, observe la silhouette et la coalescence à contre-jour. Vérifie un gros plan sur feuille et la transition de repli au déplacement. [Optique des films](fluid-optics.md) · [Interactions avec les plantes](vegetation-interactions.md) · [Laboratoire](validation-benchmarks.md)
