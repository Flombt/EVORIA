---
name: evoria-weather-environment
description: >-
  Régler et synchroniser les états et transitions météo courants d’Evoria pour le vent, les rafales, la pluie, l’humidité, la brume, les nuages, l’éclairage, l’eau et le son.
---

# Météo et état environnemental partagé

Pour brancher le mouillage, la neige et les autres états sur un asset naturel, suivre le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Lis le jalon et distingue les références d’éclairage fixes des variations effectivement demandées. Définis une configuration lisible par le concepteur et un propriétaire runtime minimal de l’état environnemental. Spécifie les unités et bornes des valeurs partagées, par exemple direction et vitesse du vent, intensité normalisée de pluie et humidité retenue au sol.
2. Donne à chaque consommateur sa réponse à un même état. La direction et la phase du vent entraînent la végétation, les rides et les particules. La pluie entraîne les impacts, l’ambiance audio et l’évolution des surfaces. Ajuste la lumière diffuse, les nuages et la brume selon le scénario et les options HDRP disponibles.
3. Interpole les états sur une durée définie. Traite l’humidité comme une accumulation et une décroissance pour conserver la cohérence à l’arrêt de la pluie. Un consommateur activé tard doit obtenir l’état courant. Planifie une mise à jour groupée pour les paramètres globaux, puis applique les variations locales seulement où elles sont observables.
4. Garde la configuration sobre pour l’ambiance recherchée. Compare les coûts des nuages, de la brume, des particules et des sources audio dans le cas le plus dense prévu. Adapte la représentation au profil sans faire diverger la direction du vent ou la chronologie entre systèmes.

## Exemple et validation

Prépare une transition du temps calme à une averse, puis un retour au calme. Pose des repères sur la première rafale, les premiers impacts, la hausse de la smoothness des roches humides et l’atténuation des sons. Interromps ou inverse la transition à mi-course et réactive un consommateur. Vérifie les continuités, les valeurs bornées et la cohérence perceptuelle depuis la rive et la prairie.

Associe `evoria-lighting-atmosphere`, `evoria-vegetation-engineering`, `evoria-water-simulation` ou `evoria-environmental-audio` selon les consommateurs modifiés. Pour définir l’horloge et les données d’autorité du climat, concevoir des fronts ou traiter un événement rare, utilise [la compétence atmosphère avancée](../evoria-advanced-atmosphere-weather-engineering/SKILL.md). [Manuel HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)
