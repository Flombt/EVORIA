# Changements de phase, gel, fonte et condensation

## Choisir la grandeur d’état

Une solution légère conserve un stock et une fraction liquide `f_l ∈ [0,1]`, pilotés par température et temps d’exposition. Pour une transition quantitative, stocke l’enthalpie spécifique `H`. Un modèle à chaleur spécifique constante donne `H = c_p (T - T_ref) + L f_l`, où `L` est la chaleur latente en J/kg. Durant un changement de phase idéal à pression constante, l’enthalpie peut évoluer à température presque constante. Si solidus et liquidus diffèrent, définis une plage et une relation `f_l(T)`. Utilise l’équation d’énergie sur l’enthalpie pour conserver la chaleur latente et teste le flux de chaleur, le temps de transition et les conditions de bord. Garde un bilan en masse lors des conversions. Eau liquide et glace ayant des masses volumiques différentes, un volume fermé peut nécessiter un mécanisme d’expansion ou une approximation explicitée. [Transferts](thermal-fluid-dynamics.md) · [NIST](https://webbook.nist.gov/chemistry/fluid/)

## Gel et fonte dans le paysage

- Pour une flaque ou un lac, pilote la fraction depuis un masque température–exposition et le profil d’épaisseur. Place givre, variations de transmission et bulles piégées avec une chronologie. Une glace mince peut rester transparente tandis qu’un assemblage de bulles, grains et fissures diffusantes réduit la visibilité. Colore via l’épaisseur et la structure, puis évalue depuis le dessus et au ras.
- Pour une pierre ou une branche, déduis glace et stalactites de lieux de goutte et de stocks alimentés. Une formation longue nécessite un flux récurrent. À la fonte, route l’eau vers l’égouttage, le ruissellement ou l’infiltration suivant la localisation. Pour neige humide ou mélange glace–eau, distinguer liquide interstitiel et squelette solide si une empreinte ou un effondrement est visible.
- Pour le test simple, utilise un refroidissement suivi d’un réchauffement, un éclairage fixe et une courbe de fraction. Compare les zones qui gèlent en premier, les fissures, la restitution d’eau et les vitesses de solidification et de fonte sous flux donnés. [Hydrologie](hydrological-cycle.md)

## Passage liquide–gaz

| Phénomène | Modèle utile dans Evoria | Signal visible |
|---|---|---|
| Évaporation | Flux piloté par exposition, renouvellement d’air, température, humidité et stock disponible. Un modèle énergétique peut inclure la chaleur latente au bilan. | Réduction de l’épaisseur et du mouillage, parfois aucune signature gazeuse visible. |
| Condensation | À la surface, vérifier `T_surface < T_rosée` avec une alimentation d’air humide. En volume, la saturation et le refroidissement impliquent un excès de vapeur susceptible de former des gouttes. | Rosée, film et coalescence sur plantes, roches ou matériaux. Déposer une microstructure puis quelques gouttes au premier plan. |
| Ébullition | Température de saturation dépend de la pression et du mélange. Localiser nucléation et flux de chaleur. Définir un taux d’émission lié à la chaleur disponible si quantitatif. | Bulles qui grossissent ou se condensent, remous à la surface et brume lorsqu’un panache humide se refroidit. |
| Congélation ou fusion | Température et changement de fraction avec chaleur latente | Transition d’optique et de résistance mécanique, écoulement issu de la fonte. |

La vapeur d’eau gazeuse est généralement invisible dans le visible. Une brume condensée contient des gouttelettes qui diffusent la lumière. Prévisualise rosée et brume avec la caméra immobile, puis teste une variation d’humidité et une surface à température différente. Pour une approximation locale, choisis une courbe de dessiccation qui conserve la chronologie et explicite les taux. Pour un modèle couplé, attribue les flux d’eau et d’énergie au producteur et aux réservoirs correspondants. [Point de rosée, NWS](https://www.weather.gov/arx/why_dewpoint_vs_humidity) · [Volumes gazeux](gaseous-fluids.md)
