# Modèle de données et unités

Le contrat nommé ici est une proposition. Utilise des objets authoring sérialisés par Unity, des calculs purs et des instantanés runtime immuables calculés avant les adaptateurs. Étiquette schéma, version de génération et version de données pour le replay. Donne aux lecteurs un temps d’échantillon et un ID de zone. Les réservoirs sont versionnés et restaurables.

| Bloc | Champs |
|---|---|
| `WorldTime` et site | Instant UTC ou temps de calendrier, date, échelle et état de pause, latitude/longitude géodésiques en degrés, altitude et coordonnées en m |
| `CelestialState` | Directions unitaires Soleil/Lune monde, azimut/élévation et convention, rayons, phase lunaire 0–1 et sens, saison, géomagnétisme avec sémantique et provenance |
| `WeatherSample` | Températures air, sol et surface en °C, pression station hPa avec éventuelle pression de référence, humidité relative en %, point de rosée en °C, vecteur vent en m/s, rafales, couvert 0–1 par couche, visibilité m avec seuil documenté |
| `PrecipitationFlux` | Taux en mm/h d’équivalent-eau en altitude et au sol, fractions par phase de somme 1 quand le taux est positif, exposition 0–1 et aire si intégration en volume |
| `SurfaceState` | Film et capacité en mm, humidité du sol avec sémantique (par exemple fraction volumique), neige en mm d’équivalent-eau et profondeur en m, glace, historique ou couche persistante |
| `WeatherEvent` | ID stable, type, seed, début, durée, domaine spatial, intensité spécifiée, stage, source du déclenchement et conditions de visibilité |
| `RenderProfile` | Limites et cadences HDRP, réglages de couleur, confort et qualité. Les mesures physiques résident dans les blocs d’autorité. |

Conventions d’adaptation. Pa = 100 × hPa. K = °C + 273,15. Le vent passe de m/s à km/h par facteur 3,6. Les équations utilisent des radians après conversion des données en degrés. L’éclairement se mesure en lux et la luminance en cd/m². Convertis une pluie en volume par aire et durée comme dans [le bilan hydrologique](hydrological-cycle.md).

Sauvegarde les stocks, événements, pas et générateurs, puis restaure et recalcule les liaisons de présentation. Vérifie valeurs finies, unités, limites d’échantillonnage, cohérence des phases et métadonnées requises avant de consommer un fichier. Le [JSON d’exemple](../assets/templates/weather-scenario.json) couvre une colonne de pluie liquide. Le [validateur](../scripts/validate_weather_scenario.py) vérifie aussi sa lame d’eau de contrôle.
