# Architecture d’un monde météorologique partagé

La source de vérité est un instantané daté. Le temps et la géographie expliquent le forçage astronomique. Le profil climatique borne les tendances. La simulation météo résout les champs spatiaux et les événements. Les réservoirs de surface avancent à un pas distinct et persistent selon leurs propres règles. Chaque moteur consommateur adapte ce contrat. Le [modèle de données](weather-data-models.md) détaille les unités, les versions et la sauvegarde.

```mermaid
flowchart TD
  Calendar["WorldClock / WorldCalendar"] --> Astro["Géométrie céleste"]
  Calendar --> Weather["Météo régionale et zones"]
  Site["Site, relief, climat"] --> Astro
  Site --> Weather
  Astro --> Weather
  Weather --> Exchange["Flux au sol et événement daté"]
  Exchange --> Reservoir["Stocks de surface et fluides"]
  Astro --> Snapshot["Instantané et échantillon local"]
  Weather --> Snapshot
  Reservoir --> Snapshot
  Snapshot --> View["HDRP, VFX, audio, immersion"]
  Snapshot --> Living["Végétation et faune"]
```

| Périmètre | Noms possibles si la responsabilité existe |
|---|---|
| Temps et astres | `WorldClock`, `WorldCalendar`, `AstronomicalController`, `SolarController`, `LunarController`, `CelestialRenderingController` |
| Climat et événements | `ClimateController`, `WeatherSimulationController`, `WeatherStateMachine`, `WeatherTransitionController`, `WeatherEventDirector`, `WeatherZone`, `SeasonalController` |
| Champs et précipitations | `AtmosphericController`, `CloudSimulationController`, `PrecipitationController`, `WindFieldController`, `TemperatureController`, `HumidityController`, `AtmosphericPressureController` |
| Présentation et contrôle | `LightningController`, `AuroraController`, `EnvironmentalLightingController`, `EnvironmentalAudioController`, `WeatherInteractionReceiver`, `WeatherQualitySettings`, `WeatherDebugTools` |

Le degré de découpage dépend des tests et de la taille du système. Une influence retour, comme une source d’évaporation par le fluide, revient sous forme de flux au pas suivant avec un seul producteur. Fonde le couplage des zones sur des coordonnées stables de monde. Définis les priorités par champ, par exemple mélange de vents, type de précipitation dominant ou fractions, extinction additive pour des milieux distincts et exposition individualisée sous abri. Une caméra lit les conditions à sa position. Une autre pose peut lire un échantillon différent au même instant.

Teste une journée fixe puis une averse traversant la vallée pendant un coucher de Soleil. Vérifie que le régime local, le stock mouillé des abords, la lumière et les sons répondent aux mêmes sources et que deux replays sans caméra produisent le même état.
