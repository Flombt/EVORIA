# Bassin versant, niveaux et états

## Réseau et datums

Délimiter les crêtes, dépressions, drains et exutoires sur le relief. Associer à chaque nœud une résurgence, une jonction, une bifurcation, un stockage, un seuil ou une sortie. Les arêtes portent longueur, sections, altitude, rugosité, débit signé et gabarit d’assets approuvés. Pour le graphe gravitaire, valider le sens à partir de la charge sous les hypothèses retenues. Une zone de remous peut conserver des variations locales du niveau. Autoriser des bras parallèles qui convergent à nouveau sans dupliquer l’apport. Traiter les échanges réversibles tidaux comme une catégorie de frontière dédiée et faire distinguer ces échanges des cycles inattendus du graphe gravitaire.

Une source exige une alimentation de sous-sol, une fracture, une transition de perméabilité ou un aquifère plausible. Un apport de base issu d’un réservoir lent peut suffire pour la représentation. Tester un apport stable et une réponse retardée. Les propriétés karstiques et thermales dépendent d’observations et de la géologie. [BRGM, infiltration et sorties](../sources.md#brgm) · [Vallée](../integration/valley.md)

## Bilan et stockage

À l’instant `t`, convertir les flux en m³/s. Pour un stock `V` en m³, `ΔV = Δt (Qin − Qout + Qpluie_eff − Qinfiltration − Qévaporation + Qfonte)`, avec les signes adaptés aux ports. À une confluence stable `0,04 + 0,08 = 0,12 m³/s`. Après 10 s à `Qin=0,12` et `Qout=0,08 m³/s` sans autre perte, un bassin gagne 0,40 m³. Pour une aire supposée constante de 20 m², cela donne +0,020 m. Pour une aire variable, établir `V(η)=∫ Aplan(z) dz` depuis la bathymétrie, puis inverser monotoniquement. Inclure la profondeur utile et l’hystérésis liée aux zones isolées. Lors d’un pas sec, limiter les sorties au stock disponible et quantifier le résidu.

Une pluie uniforme de 10 mm/h sur 500 m² représente 0,001389 m³/s avant infiltration et rétention. Avec une fraction efficace illustrée de 0,3, environ 0,000417 m³/s est routé via une réponse différée. Éviter la double attribution de la même surface au canal et au versant. Le déversoir possède une cote de seuil. Un modèle simple de seuil libre prend `Qout=C·L·max(H,0)^(3/2)` avec `C` calibré et `H` la charge au-dessus du seuil. Si l’aval noie le seuil, utiliser un modèle adapté. [USACE, déversoir](../sources.md#weir)

## États et chronologie

| État | Forçage et observable |
| --- | --- |
| Étiage, débit normal, hautes eaux et crue | Profil de base et hydrogramme. Modifier niveau, section, vitesse et emprise ensemble. Une montée est retardée et se propage selon le modèle. |
| Pluie légère, pluie forte, ruissellement | Rides locales dès les impacts selon abri, hydrogramme différé, humidité et pertes séparées. Suivre la même tranche de pluie depuis l’entrée jusqu’à l’exutoire. |
| Vent faible ou fort | Direction et exposition spatiale partagées. Adapter surface, embruns et fetch au vent mesuré ou au scénario. |
| Fonte, gel, dégel | Partager conditions thermiques et volume équivalent en eau. Hydrologie applique les entrées et le niveau, la simulation thermique porte le changement de phase. |
| Assèchement et zones inondables | Déduire l’emprise de la cote et de l’altimétrie. Garder masque de mouillage et séchage distincts de l’eau libre. |

Documenter seuils, délais, état initial, durée, trajectoires aller/retour, modèle et approximation visuelle. Tester l’accélération de l’horloge sans modifier courants et impacts locaux au même état. [Météo partagée](../../../evoria-advanced-atmosphere-weather-engineering/references/hydrological-cycle.md) · [Contrat de géologie](../../../evoria-advanced-geology-ground-engineering/references/environment/water-weather-and-erosion.md)

## Marée, estran et estuaire

En mer future, écrire `η = datum + Σ Aᵢ cos(ωᵢt + φᵢ) + η_météo` comme modèle simplifié. Entrées harmonique et marégraphe doivent partager datum, fuseau, phase et conventions. Varier phases et amplitudes locales. M₂ est semi-diurne à environ 12 h 25, et les régimes peuvent être diurnes ou mixtes. Vives-eaux et mortes-eaux dépendent de la superposition des composantes. La surcote ajoute une perturbation météo et doit garder un identifiant distinct. Rendre la houle séparément de la cote et du courant. Un gradient local et une inertie peuvent déphaser la renverse du courant par rapport à la pleine mer.

Les ports tidaux sont bidirectionnels et traversent un débit nul à la renverse. L’estran est découvert selon cote et relief. La mare isolée garde son niveau selon bilan entre deux recouvrements. Pour l’estuaire, transporter une concentration ou séparer les couches si le scénario exige une stratification. Contrôler des bilans de volume et de traceur. La vallée intérieure utilise des limites fluviales et son exutoire. [NOAA](../sources.md#noaa) · [SHOM](../sources.md#shom) · [Guides littoraux](../modeling/coasts-and-marine.md)
