---
name: evoria-advanced-atmosphere-weather-engineering
description: >-
  Concevoir ou valider le temps, l’astronomie et les conditions atmosphériques d’Evoria sous Unity 6 HDRP. Utiliser pour les cycles jour-nuit et saisonniers, les positions célestes, l’optique atmosphérique, les fronts et microclimats, les événements rares ou extrêmes et les interactions météo entre éclairage, surfaces, eau et vivant.
---

# Atmosphère, astronomie et météo d’Evoria

Pour les champs reçus par les surfaces naturelles, appliquer le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md) et vérifier leurs propriétaires.

## Périmètre

Utilise cette compétence pour définir les données d’autorité du monde atmosphérique, calculer le ciel d’un lieu et d’une date, concevoir une météo spatiale ou rare, calibrer son optique ou éprouver ses effets cumulés. Pour régler une transition locale à partir d’états existants, utilise [météo opérationnelle](../evoria-weather-environment/SKILL.md). Pour traduire les états météo et célestes en éclairage, ombres, reflets et réponse des surfaces, associe [éclairage avancé](../evoria-advanced-lighting-engineering/SKILL.md). Pour composer un plan fixe, utilise [la procédure courte](../evoria-lighting-atmosphere/SKILL.md).

Vérifie le [jalon](../../../docs/ROADMAP.md), l’[éditeur exact](../../../ProjectSettings/ProjectVersion.txt), les [packages résolus](../../../Packages/packages-lock.json) et le [pipeline graphique](../../../docs/GRAPHICS_PIPELINE.md). Dans la Fondation, le moment de lumière fixe de la vallée reste la référence. Applique ce guide aux études, aux choix d’intégration et à la préparation du laboratoire selon le livrable demandé.

## Méthode

1. Établis le contexte mesurable. Note l’instant UTC ou le calendrier fictif, le site, le relief, le profil climatique, le type de ciel et la cible optique. Choisis explicitement les référentiels, les sources et l’étendue de validité. Identifie dans le résultat les calculs physiques, les approximations de jeu et les réglages artistiques.
2. Construis la chaîne à partir des causes. L’horloge fournit un instant, les éphémérides fournissent des directions et la météo fournit des champs et événements. Expose un instantané global immuable et des échantillons locaux versionnés. Préserve les stocks qui évoluent dans le temps. Dérive le rendu, les sons et les effets proches du même état.
3. Pars des fonctions HDRP adaptées, puis isole les besoins qui justifient une extension. Un disque, sa lumière directe, ses ombres et son reflet partagent la même direction. Une averse a une phase en altitude, un flux distinct au sol, une zone d’abri et un stockage qui persiste. Les nuages d’altitude lisent leur propre couche de vent.
4. Qualifie sur une séquence reproductible à la caméra fixe et mobile. Vérifie séparément trajectoires, transitions, rendu et coût. Les preuves astronomiques décrivent l’instant et le référentiel. Les preuves graphiques viennent d’Unity. Les budgets viennent d’un Player et d’un profil identifiés.

## Références par décision

| Décision | Références à ouvrir |
|---|---|
| Horloge, Soleil, saisons à haute latitude | [Temps](references/world-time-system.md), [référentiels](references/astronomical-calculations.md), [Soleil](references/solar-position.md), [cycle journalier](references/day-night-cycle.md), [crépuscules et relief](references/sunrise-sunset-twilight.md), [jours et nuits polaires](references/polar-day-night.md) |
| Lune, ciel nocturne et événements spatiaux | [Phases](references/lunar-position-phases.md), [clair de lune](references/moonlight-rendering.md), [étoiles](references/stars-constellations.md), [Voie lactée et planètes](references/milky-way-planets.md), [éclipses](references/eclipses-transits.md), [météores](references/meteor-showers.md), [aurores](references/auroras-space-weather.md) |
| Ciel, diffusion, profondeur et phénomènes optiques | [Composition de l’air](references/atmospheric-physics.md), [diffusion et absorption](references/atmospheric-scattering.md), [ciel physique HDRP](references/physically-based-sky.md), [perspective](references/atmospheric-perspective.md), [photométéores et mirages](references/atmospheric-optical-phenomena.md) |
| Lumière directe, indirecte et perception | [Éclairage solaire](references/solar-lighting.md), [ombres géométriques](references/dynamic-shadow-engineering.md), [éclairage indirect](references/global-illumination.md), [ombres nuageuses](references/cloud-shadow-rendering.md), [lumière volumétrique](references/volumetric-lighting.md), [exposition](references/exposure-human-vision.md), [reflets](references/environment-reflections.md) |
| Météo déterministe, climat et fronts | [Architecture météo](references/weather-architecture.md), [profils climatiques](references/climate-biome-profiles.md), [génération d’états](references/weather-state-generation.md), [pression, température et humidité](references/pressure-temperature-humidity.md), [fronts](references/weather-fronts.md), [vent et topographie](references/wind-turbulence.md) |
| Nuages et brouillards | [Classification](references/cloud-classification.md), [rendu volumétrique](references/volumetric-clouds.md), [formation et dissipation](references/cloud-formation-dissipation.md), [brouillards et brumes](references/fog-mist-haze.md) |
| Précipitations et dépôts | [Pluie et virga](references/rain-precipitation.md), [neige](references/snow-snowfall.md), [grêle et verglas](references/hail-sleet-freezing-rain.md), [rosée et givre](references/dew-condensation-frost.md) |
| Épisodes rares et événements extrêmes | [Orages et éclairs](references/thunderstorms-lightning.md), [tornades et trombes](references/tornadoes-waterspouts.md), [cyclones](references/cyclones-hurricanes.md), [blizzards](references/blizzards-winter-storms.md), [tempêtes de poussière](references/sand-dust-storms.md), [températures extrêmes](references/extreme-temperature-events.md), [phénomènes rares](references/rare-weather-phenomena.md) |
| Flux et mémoire des surfaces | [Mouillage](references/dynamic-wetness.md), [neige et glace](references/snow-ice-accumulation.md), [bilan hydrologique](references/hydrological-cycle.md), [crues et ruissellement](references/flooding-runoff.md), [terrain](references/terrain-weather-interactions.md), [arbres](references/tree-weather-interactions.md), [dommages](references/environmental-damage.md) |
| Saisons vivantes et perception | [Cycle saisonnier](references/seasonal-transitions.md), [phénologie](references/vegetation-phenology.md), [faune](references/wildlife-weather-responses.md), [audio](references/environmental-audio.md), [première personne](references/first-person-weather-immersion.md) |
| Intégration et profilage | [HDRP](references/hdrp-integration.md), [HLSL](references/hlsl-atmospheric-rendering.md), [compute](references/gpu-weather-simulation.md), [VFX Graph](references/weather-vfx-graph.md), [modèle de données](references/weather-data-models.md), [budgets](references/weather-performance.md), [diagnostic](references/weather-debugging.md) |
| Auteur, comparaison et preuves | [Atmosphere Studio](references/weather-editor-tooling.md), [Atmosphere Laboratory et 65 scénarios](references/weather-laboratory.md), [audit visuel](references/visual-quality-audit.md), [validation scientifique](references/scientific-validation.md) |

## Ordre de développement possible

| Fenêtre | Résultat à prouver avant d’étendre |
|---|---|
| Fondation actuelle | Qualifier soleil, ciel physique, ombres et lecture du relief sur un instant de référence. Utiliser le laboratoire comme protocole pour les futurs jalons. |
| Premier jalon dynamique compatible | Horloge et cycle complet, ciel à différentes latitudes, ombres, phases et clair de lune, étoiles, nuages et ombres nuageuses, brouillard, vent, pluie et mouillage. |
| Interactions | Étendre à l’orage, au tonnerre, à la neige, à la rosée, au givre, aux saisons, aux aurores et aux effets optiques. Rejouer des transitions combinées. |
| Phénomènes avancés | Introduire les épisodes extrêmes, l’hydrologie avancée et les mutations persistantes à mesure que leurs systèmes propriétaires sont disponibles. |

## Frontières avec les autres compétences

Publie zones, vents par couche, flux et événements. Le [système de fluides](../evoria-advanced-fluid-engineering/SKILL.md) possède le niveau d’eau, la surface et le milieu aquatique. [Arbres](../evoria-advanced-tree-ecosystem-engineering/SKILL.md), [végétation](../evoria-vegetation-engineering/SKILL.md) et [faune](../evoria-wildlife-animation/SKILL.md) possèdent leurs réponses. Le [terrain](../evoria-terrain-worldbuilding/SKILL.md) fournit relief et drainage. L’[immersion](../evoria-advanced-first-person-immersion/SKILL.md), l’[audio](../evoria-environmental-audio/SKILL.md) et le [post-traitement](../evoria-post-processing/SKILL.md) transforment l’état local en perception. Associe [HDRP](../evoria-hdrp-rendering/SKILL.md), [matériaux](../evoria-shaderlab-materials/SKILL.md) et [performance](../evoria-performance-engineering/SKILL.md) selon la décision à vérifier. Pour les textures de ciel ou de particules préparées dans Blender, applique le [pipeline d’assets](../evoria-blender-pipeline/SKILL.md) et consigne leur provenance.

Pour la configuration des consommateurs, choisir [vent et déformation végétale](../evoria-wind-vegetation-physics/SKILL.md), [phénologie végétale](../evoria-seasonal-vegetation/SKILL.md) ou [réponses des surfaces](../evoria-environmental-surface-interactions/SKILL.md). Les champs, l’horloge et les stocks partagés gardent leurs propriétaires.

## Exemples

- [Transition en vallée](assets/templates/weather-scenario.json), [profil climatique tempéré](assets/templates/temperate-valley-climate.json) et [grille de conception](assets/templates/weather-design-review.md). Valide la transition depuis la racine de la compétence avec `python scripts/validate_weather_scenario.py assets/templates/weather-scenario.json`. [Validateur Python](scripts/validate_weather_scenario.py)
- [Direction horizontale en C#](assets/examples/SolarHorizontalMath.cs) à partir d’angles astronomiques et [intégration d’un milieu en HLSL](assets/examples/AtmosphereTransmittance.hlsl) en unités métriques.
- [Compte rendu de laboratoire](assets/templates/weather-validation-report.md) pour associer l’hypothèse, les données sources, les captures et les mesures réellement disponibles.
