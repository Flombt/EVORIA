---
name: evoria-environmental-audio
description: >-
  Concevoir ou mixer l’ambiance sonore naturelle d’Evoria avec zones, sources 3D, atténuation, réverbération et variations selon l’environnement.
---

# Audio environnemental

Pour les sons pilotés par l’état d’un asset naturel, lire les champs de surface associés au terrain et à la météo selon le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Définis les couches qui identifient chaque zone. Utilise un fond large pour l’air du paysage et des `AudioSource` 3D pour des causes localisées comme l’eau, les oiseaux ou les insectes. Choisis les distances d’atténuation, le volume et la spatialisation en fonction de l’échelle réelle et de la vitesse de promenade.
2. Répartis les couches dans un Audio Mixer, par exemple fond, vent, végétation, faune et eau. Règle les transitions et la réverbération de la forêt et de la prairie à partir d’un mouvement réel d’écoute. Garde les sons lointains lisibles derrière les sources proches et vérifie les crêtes lorsque les couches se cumulent.
3. Donne aux événements naturels des intervalles, des variations de clips et des amplitudes contrôlés, avec des limites de voix. Sépare la longue texture d’ambiance d’un événement court. Relie vent, pluie et heure à des paramètres explicites et ralentis les changements de zone pour permettre un fondu.
4. Vérifie licence, source et conditions de partage des sons. Configure le format, le mode de chargement et la compression dans Unity selon la durée et le nombre de sources lues. Mesure la charge, le nombre de voix et l’usage mémoire dans l’Audio Profiler.

## Exemple et validation

Parcours clairière, sous-bois et bord de bassin à vitesse normale, puis reste immobile et écoute assez longtemps pour repérer une boucle répétitive. Vérifie que l’eau gagne en présence à l’approche et que l’ambiance forestière revient en s’éloignant. En cas de seuil audible ou de saturation, isole les bus et vérifie atténuation, superpositions, priorités et niveaux.

Associe `evoria-weather-environment` pour les transitions, `evoria-water-simulation` pour la localisation de l’écoulement et `evoria-photorealistic-assets` pour le contrôle de provenance. [Audio Profiler](https://docs.unity.com/en-us/engine/6000.6/manual/audio/profiler)
