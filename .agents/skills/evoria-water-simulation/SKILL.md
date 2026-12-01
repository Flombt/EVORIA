---
name: evoria-water-simulation
description: >-
  Placer et régler dans une scène l’eau des paysages d’Evoria, dont les bassins, ruisseaux, rivières, cascades et berges, avec des surfaces et effets HDRP disponibles.
---

# Eau des paysages

Pour les surfaces au contact de l’eau, appliquer le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md) aux matières et aux états d’immersion.

1. Relève les niveaux, pentes et sections du cours d’eau avant de positionner les surfaces. Fixe le sens de courant de chaque tronçon et le lien entre ruisseau, bassin et cascade. Teste d’abord HDRP Water si le modèle de surface et les cibles le prennent en charge.
2. Calibre l’échelle des ondulations, l’absorption, la réfraction, la lecture de profondeur et les reflets depuis la berge et en regard rasant. Garde les petits rochers lisibles là où le fond est proche. Ajoute la mousse aux obstacles, courbes et zones de cisaillement. Évalue les caustiques lorsqu’elles sont compatibles et perceptibles.
3. Pour placer une forme spécifique, pars d’un maillage orienté par le relief et d’un champ dont le sens et l’échelle sont validés. Les UV servent à l’advection visuelle auxiliaire. À la cascade, assemble la lame continue, la turbulence et mousse du pied, les éclaboussures et une brume localisée. Calibre leur vitesse et intensité avec la hauteur et le débit visuel. [Ruisseau et cascade, du blocage aux preuves](references/stream-and-waterfall.md)
4. Compare le support par profil et API graphique. Prévois une surface de repli au même niveau avec reflets et mouvement suffisants pour préserver la lecture du paysage. Estime séparément le coût de transparence, réfraction, réflexion, ombres et particules.

## Exemple et validation

Sur un coude du ruisseau, suis une zone de mousse de l’amont à l’aval et observe le raccord avec le bassin. Vérifie que la surface ne coupe pas visiblement la rive et observe la disponibilité des reflets en pivotant la caméra. Calibre l’humidité des galets et la transition de couleur du fond. Compare les vues haute et basse et la fluidité en mouvement dans le Player.

Approfondis les [cours d’eau et bassins](../evoria-advanced-fluid-engineering/references/river-hydrodynamics.md), la [chute et son impact](../evoria-advanced-fluid-engineering/references/waterfall-simulation.md) et les [réglages HDRP et replis](../evoria-advanced-fluid-engineering/references/hdrp-integration.md). Choisis [Cours d’eau et hydrologie modulaire](../evoria-advanced-waterways-engineering/SKILL.md) pour produire un WAT dans Blender, établir les niveaux et débits de son réseau, ou valider ses raccords. Choisis [Ingénierie avancée des fluides](../evoria-advanced-fluid-engineering/SKILL.md) pour comparer les solveurs ou relier l’eau à d’autres milieux.

Associe `evoria-terrain-worldbuilding` pour la topographie, `evoria-hlsl-graphics` pour un écoulement personnalisé, `evoria-vfx-graph` pour l’impact, `evoria-environmental-audio` pour les sources et `evoria-performance-engineering` pour les passes. [HDRP Water 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/water.html)
