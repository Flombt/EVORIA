# Validation astronomique, météo et optique

| Type de preuve | Protocole |
|---|---|
| Astres | Comparer directions Soleil/Lune, altitudes et azimuts dans mêmes coordonnées, même échelle de temps et mode de réfraction. Calculer écart vectoriel. Consigner angles et dates des événements. |
| Géographie | Comparer deux hémisphères, horizon plat et masqué, hautes latitudes, solstices et équinoxes. Distinguer conventions de crépuscule et occultation locale. |
| Météo | Tester conditions nécessaires et témoins, transitions spatiales, distributions sur seeds et durée. Pour une région réelle, référencer les stations et la période. |
| Optique | Tester angles, limites du milieu homogène, ordre de transmittance des couches, occultations, signal avant exposition. |
| Flux et persistance | Fermer les bilans en unités définies par pas et à l’échelle du scénario, puis contrôler reprise de sauvegarde et dépendance à la cadence. |

Pour les éphémérides, archive la requête d’observateur et les réponses. Les [six relevés Horizons](../assets/examples/horizons-horizontal-samples.csv) éprouvent la projection [C#](../assets/examples/SolarHorizontalMath.cs) sur le Soleil (`10`) et la Lune (`301`) le 22 septembre 2026 à 06:00, 12:00 et 18:00 UTC. Configure `SITE_COORD=6.7,45.4,0.9`, `CENTER=coord@399`, `COORD_TYPE=GEODETIC`, `QUANTITIES=2,4,7`, `APPARENT=AIRLESS` et `ANG_FORMAT=DEG`. Journalise époque et source de la rotation terrestre. Convertis le temps sidéral apparent local lu en heures avec le facteur 15°/heure. Compare la sortie de l’exemple au champ d’horizon Horizons avec une tolérance de test de 0,001°. Cela évalue la conversion horizontale. Le solveur d’éphémérides, le relief et l’optique demandent leurs propres preuves. [API JPL Horizons](https://ssd-api.jpl.nasa.gov/doc/horizons.html), [définitions USNO](https://aa.usno.navy.mil/faq/RST_defs)

Pour météo et hydrologie, décris la part de simulation, la recette déterministe et les effets artistiques. Un modèle météo de jeu vise une évolution cohérente pour le biome et les effets simulés. Le jugement scientifique reste limité par ses entrées, hypothèses, échelles et données de référence. Consulte [OMM](https://cloudatlas.wmo.int/en/home.html), [NOAA NWS](https://www.noaa.gov/jetstream) et [USGS](https://www.usgs.gov/water-science-school/water-cycle) selon le phénomène.
