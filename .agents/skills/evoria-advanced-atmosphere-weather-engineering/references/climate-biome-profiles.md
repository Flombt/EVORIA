# Profils climatiques de biome

Décris les statistiques saisonnières et leurs variations par latitude, altitude et exposition. Un profil de production donne distributions de température et amplitude jour-nuit, précipitations en équivalent-eau et durées, vent par couche et direction dominante, probabilité conditionnelle de fronts et épisodes extrêmes, sols et stocks d’eau, et microclimats. Étalonne par station et période de normales identifiées pour un lieu réel. Utilise altitude et distance à la côte comme entrées avec les limites du profil. [OMM, normales climatologiques](https://community.wmo.int/en/activity-areas/climate-services/climate-products-and-initiatives/wmo-climatological-normals)

| Biome | Paramètres qui le distinguent et événement à vérifier |
|---|---|
| Tempéré | Cycle annuel et fronts, pluies de saison, première gelée, sous-bois plus humide |
| Méditerranéen | Saison sèche et chaleur, pluies épisodiques, fort ruissellement possible sur les versants, vents régionaux |
| Tropical | Saisons sèches/humides ou gradient de mousson, convection, relief sous le vent, cyclone selon bassin |
| Équatorial | Amplitude annuelle de durée du jour faible, forte humidité possible, convection et variations saisonnières locales de pluie |
| Océanique | Amplitude thermique modérée par mer, fronts fréquents, vent exposé, brouillard d’advection sur eau froide |
| Désertique | Précipitations rares et hétérogènes, fort cycle de surface, vent, poussière et pluie qui s’évapore avant le sol |
| Montagnard | Profil vertical, expositions au vent, ascendance et ombre pluviométrique, froid de vallée, hauts sommets |
| Polaire | Photopériode extrême, neige transportée, ciel sec ou vents côtiers selon site, aurores conditionnées par la géomagnétique |
| Glaciaire | Stock de neige et glace durable, froid de surface, fonte locale et vent descendant |
| Volcanique | Climat régional complété par un flux extérieur de chaleur, cendres ou gaz émis par un système géophysique |
| Souterrain | Champ local amorti, humidité et condensation, apports d’eau et circulation par ouvertures |
| Marécageux | Haut stock d’eau, fortes inversions locales possibles, brouillard de basses terres et variations de niveau |

Assure la version des unités et plages. Une identité de biome peut se construire par un cycle et des conséquences à durée distincte, par exemple marais de plaine avec brouillard matinal, pluie courte puis conservation d’eau, ou versant montagnard avec vent en crête et ombre pluviométrique au sol. La fréquence des événements extrêmes reste conditionnée à leur zone de formation et au climat. Analyse plusieurs années virtuelles sans rendu pour comparer fréquences saisonnières, durées, distributions d’intensité et humidité résiduelle. Voir [génération](weather-state-generation.md).

## Profil de vallée pour le laboratoire

Le [profil tempéré montagnard](../assets/templates/temperate-valley-climate.json) est un réglage artistique de démonstration. Résous les ancres dans le calendrier de l’année courante et interpole de manière cyclique, y compris entre octobre et janvier. Autour de 900 m, corrige la température de base par le gradient du profil et un modèle local d’exposition. Déduis la phase des précipitations à partir du profil thermique vertical selon [les phases hivernales](hail-sleet-freezing-rain.md).

À l’entrée d’un nouveau régime, pondère les poids saisonniers par la plausibilité locale puis normalise les régimes admissibles. Interprète les durées comme médianes séparées, par exemple pour une distribution lognormale à dispersion choisie lors de l’intégration. Les poids règlent un tirage de régime et les durées déterminent ensuite la part de temps réalisée. Le taux de précipitation est une cible d’équivalent-eau en phase humide. Statistiques de saison, pression, humidité et gradients du profil servent de paramètres d’entrée au générateur. Applique les masques relatifs au terrain ou à l’abri dans les échantillons locaux.

Compare les quatre ancres, le raccord du 31 décembre, un jour à deux altitudes et un orage estival avec témoin sans condition convective. L’écart de température de base attendu entre 900 et 1500 m vaut ici −3 °C avant les corrections locales.
