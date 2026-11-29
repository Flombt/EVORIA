# Hydrodynamique des cours d’eau, bassins et marais

## Préparer les sections et les champs

Trace une spline en mètres dans le sens amont–aval et relève la cote du lit `z_b`, les sections mouillées, les matériaux et les seuils. Échantillonne à la longueur d’arc avec orientation continue. Place des clés de largeur, cote libre `η`, profondeur `h = max(0, η - z_b)`, débit `Q` en m³/s et zones de turbulence. La section mouillée `A` donne la vitesse moyenne `U = Q/A` pour un débit de référence. Par exemple, `Q = 0,30 m³/s` dans `A = 0,60 m²` donne `U = 0,5 m/s`. Les apports, les stockages et la pente peuvent modifier la relation entre sections. Documente les obstacles, les variations de largeur et les niveaux au bassin ou à la chute.

Prévois un aperçu de coupe, l’affichage de la tangente et la possibilité de peindre des corrections locales. Sur le terrain, détecte croisements de courbes, retournements de normales, berges sous ou au-dessus de la cote attendue et traversées de relief. Utilise une section qui s’évase à la jonction du bassin. Évite le chevauchement de deux surfaces réfractantes. Réutilise la forme et le débit entre la surface, le transport des traceurs, le son et les zones d’écume. [Outils et annulation](fluid-debugging.md)

| Zone | Lecture visuelle et champ utile |
|---|---|
| Régime établi | UV en mètres et vitesse variable. Une section étroite à débit fixé peut accélérer le courant. Près des bords, atténuer le champ et varier la direction selon la géométrie. |
| Rocher émergé | Déflection en amont et sur les côtés, accélération locale au contournement, sillage et poches de retour derrière. Un obstacle immergé peut modifier la surface sans former une barrière totale. |
| Seuil ou pente vive | Accélération et baisse possible du tirant d’eau, très fortes variations de normale, écume aux ressauts. Contrôler le `Fr` local et les changements de régime. |
| Courbe et confluence | Orienter le courant principal, afficher cisaillement et recirculation via traceurs et masques. Mélanger les sédiments à partir du transport si cette différence est visible. |
| Bord et fond | Profondeur du chemin optique, sable, pierres et végétation visible où l’eau est claire. La teinte émerge de la lumière, du fond, de l’absorption et des particules. |

Pour un maillage animé, advecte les motifs dans la direction et la phase communes. Superpose deux phases avec fondu ou utilise un champ intégré pour limiter les sauts de remise à zéro du motif. Calibre les mètres parcourus par seconde avec une feuille ou des points témoins. Pour une vague stationnaire, fixe la zone source au seuil tandis que les rides secondaires et traceurs continuent avec le courant. [Optique](fluid-optics.md) · [Écume](foam-bubbles-spray.md)

## Niveaux et débits dynamiques

Si seule la cote moyenne ou le débit global doit évoluer, teste d’abord un bilan par réservoir ou par tronçon, avec une loi de sortie et un champ de courant prescrit à chaque obstacle fixe. Lorsque la répartition du flux autour d’un obstacle, la cote locale ou l’inondation doit réagir à l’état, évalue une grille d’eau peu profonde. Les inconnues conservées sont `h` et `h u`, avec `u` horizontale moyennée verticalement. Les équations ci-dessous supposent une masse volumique uniforme et une pression hydrostatique.

```text
∂h/∂t + ∇·(h u) = S_h
∂(h u)/∂t + ∇·(h u ⊗ u + g h² I/2) = -g h ∇z_b + S_q
```

`S_h` contient les sources en m/s (pluie, infiltration, captage). `S_q` inclut frottement du fond et impulsion apportée ou retirée. Utilise des volumes finis avec flux aux faces. Une reconstruction hydrostatique bien équilibrée vise à préserver le repos `u = 0, η = constante` et la positivité de `h`. Choisis un seuil sec/mouillé lié à la résolution, évite la division par `h` près de zéro et vérifie où va la masse affectée par ce seuil. La vitesse d’onde `|u| + √(g h)` fixe la borne de CFL selon le schéma et les directions. Le long des bords, imposer niveau, débit ou sortie d’onde selon le nombre de caractéristiques entrantes. La chute verticale, les jets et les écoulements avec plusieurs couches indépendantes demandent une représentation complémentaire. [Audusse et al., reconstruction hydrostatique](https://epubs.siam.org/doi/10.1137/S1064827503431090)

Pour jauger le débit, intègre `Q = ∫ h (u·n) ds` le long d’une section orientée. Si la section suit des faces du maillage, somme les flux volumiques signés du solveur. Mesure en amont et en aval, ou sur chacun des bras qui contournent un rocher émergé représenté par des faces imperméables. Compare l’écart à la variation de stock et aux sources entre jauges. [Hydrologie](hydrological-cycle.md)

## Eaux calmes

Pour un lac, limite houle et courant selon sa longueur exposée au vent. Superpose les rides de pluie, de poissons, d’oiseaux ou d’objets via impacts et heightfield amorti. Un plan d’eau calme conserve des zones de réflexion stables et des perturbations localisées. Dans un marais, place végétation aquatique, zones boueuses, débris organiques et bulles à partir de la profondeur et de la couverture du sol. Fais varier concentration et rugosité par zone et garde une lecture des limites et des connexions saisonnières.

Vérifie d’abord plan et rives en coupe. Rejoue ensuite le passage d’un traceur sur trois sections, fixe la caméra vers un rocher puis éloigne-la, et compare un bassin avant et après une impulsion de pluie. Pour un solveur, teste repos, débit connu, obstacle et ouverture d’une zone sèche. [Bilan](validation-benchmarks.md)
