---
name: evoria-vfx-graph
description: >-
  Créer ou diagnostiquer des effets environnementaux GPU avec Unity Visual Effect Graph dans Evoria, dont pollen, feuilles, éclaboussures, embruns et brume.
---

# Visual Effect Graph pour les paysages

Pour les effets liés à une surface naturelle, utiliser les états publiés et les conditions de rendu du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Définis une cause observable, une zone et la distance où l’effet se lit. Choisis un système continu pour le pollen discret et un événement d’impact pour les gouttes ou éclaboussures. Vérifie la résolution du package Visual Effect Graph, le support GPU et les restrictions HDRP de l’effet.
2. Décris les attributs à l’init, puis fais évoluer force, traînée, rotation et durée en espace monde ou local selon le comportement. Pilote l’opacité, la taille et la couleur par courbes et gradients. Utilise des flipbooks quand le détail animé est visible et une collision approximative compatible avec le cadrage.
3. Fixe capacité, débit, durée de vie et marge pour les rafales. Positionne des bornes qui couvrent la trajectoire réelle, puis définis une distance et un fondu de sortie par qualité. Réduis les grandes couches transparentes qui se recouvrent. Vérifie le coût de simuler et le coût de dessiner séparément si l’effet domine le GPU.
4. Expose les paramètres utiles au contexte, par exemple rafale, humidité ou intensité de l’impact. Compare au repos, au pic d’émission et en entrée/sortie de zone. Pour un effet de profondeur dépendant de la caméra, contrôle ce qui arrive quand l’obstacle sort du champ.

## Exemple et validation

Près du pied d’une cascade, place un émetteur localisé pour les gouttelettes balistiques et un volume de brume plus lent. Une absence intermittente à angle constant demande de vérifier les bornes et la capacité. Une chute de GPU quand la caméra s’approche demande d’inspecter l’overdraw. Vérifie la lecture et la discrétion de l’effet avec et sans lumière rasante, ainsi que le budget et le repli dans le Player.

Associe `evoria-water-simulation` ou `evoria-weather-environment` pour les sources de paramètres et `evoria-performance-engineering` pour le profilage. [Visual Effect Graph](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.6/manual/index.html)
