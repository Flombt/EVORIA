# Cycle hydrologique local, ruissellement et drainage

## Réservoirs et échanges

Représente un bassin versant par des réservoirs de surface, de sol et éventuellement de nappe simplifiée. Ajoute des tronçons et plans d’eau comme réservoirs connectés. La météo publie précipitation, vent, humidité relative, température et exposition. Une canopée reçoit d’abord une part de la pluie. Les gouttes traversantes et les écoulements de tronc alimentent le sol. Là, rétention, infiltration et ruissellement repartissent l’apport selon la carte de substrat. La nappe peut restituer une source lente. L’eau rejoint ruisseaux, rivières, lacs et plus tard l’océan si le domaine le comprend. Évaporation et transpiration sont des flux vers l’atmosphère. Condensation et formation de nuages restent des états météo prescrits tant qu’un modèle atmosphérique couplé n’est pas requis. [Cycle de l’eau USGS](https://www.usgs.gov/special-topics/water-science-school/water-cycle)

Pour un volume de surface `V` dans une cellule d’aire `A`, avec flux verticaux en m/s et débits latéraux en m³/s, intègre cette relation.

```text
ΔV = Δt [A (P_sol - I - E) + Q_entrant - Q_sortant]
```

Le bilan du bassin global annule les échanges entre ses cellules et entre ses réservoirs internes. L’infiltration retire de la surface et remplit le sol dans le domaine du bassin. Si le test ne couvre que la surface, l’infiltration est un flux sortant. Borne les retraits par le stock disponible. Pour des flux de fonte ou de condensation, ajoute l’eau aux cellules qui la reçoivent et enlève la même masse à toute phase source incluse dans le domaine. Publie un débit reconstruit en m³/s à partir d’un volume transféré par tick plutôt qu’une intensité VFX. [Bilan du laboratoire](validation-benchmarks.md)

À l’échelle d’un tronçon, une courbe volume–cote et une loi débit–cote étalonnée à l’exutoire peuvent suffire. Le stock calcule la cote et le débit qui modulent le champ de courant prescrit. Utilise une grille locale si la montée d’eau change les passages autour des obstacles ou l’étendue inondée.

## Choisir la résolution du drainage

- Sur roche, tronc ou falaise de petite taille, dessine les filets selon les sillons et la composante tangente de la gravité. Utilise une carte de flux et un masque d’humidité alimentés par le même signal d’eau. Pour une goutte détachée, oriente l’émetteur vers le prochain support.
- À l’échelle du terrain, dérive un graphe de drainage d’une heightmap ou d’un modèle de bassin. Un routage vers la pente de descente la plus forte sur huit voisins donne des chemins nets et peut privilégier les axes de la grille. Un partage vers plusieurs voisins réduit cet effet pour des écoulements diffus. Marque les fosses et cols intentionnels. Un prétraitement de remplissage global peut effacer les dépressions nécessaires aux flaques.
- Pour une montée d’eau qui modifie le trajet ou submerge des obstacles, traite une zone active par grille d’eau peu profonde. À la frontière, échange débit ou stock avec le réservoir voisin selon une convention horodatée. Utilise le relief réel et vérifie débordement et retour vers le lit. [Hydrodynamique](river-hydrodynamics.md)

## Horloges et scénario

Tique la pluie visible et les impacts à la cadence graphique, les stocks et apports à une cadence plus lente définie par la réponse du terrain. Évalue la fréquence du solveur de courant à partir de sa stabilité. Les producteurs publient des instantanés horodatés, utilisables par les consommateurs activés en cours de scène. Rééchantillonne les exutoires et entrées de découpage de zone sans perdre le volume.

Lors d’une averse, les premiers impacts et le vent sont immédiats. L’eau retenue sur les feuilles s’égoutte et les creux se remplissent. Un débit retardé rejoint le ruisseau, les sédiments peuvent augmenter la turbidité, puis la cascade produit plus d’écume et de brume. À l’arrêt, les flux vers les creux décroissent, infiltration et évaporation réduisent les stocks et la végétation continue de libérer une partie de l’eau retenue. Vérifie les délais aux repères feuilles, flaque, seuil et cascade. [Contrats des modules](fluid-interactions.md) · [Sédiments](erosion-sedimentation.md)
