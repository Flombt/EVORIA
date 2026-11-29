---
name: evoria-water-simulation
description: >-
  Placer et régler l’eau des paysages d’Evoria, dont les bassins, ruisseaux, rivières, cascades et berges, avec HDRP Water ou des surfaces et effets ciblés.
---

# Eau des paysages

1. Relève les niveaux, pentes et sections du cours d’eau avant de positionner les surfaces. Fixe le sens de courant de chaque tronçon et le lien entre ruisseau, bassin et cascade. Teste d’abord HDRP Water si le modèle de surface et les cibles le prennent en charge.
2. Calibre l’échelle des ondulations, l’absorption, la réfraction, la lecture de profondeur et les reflets depuis la berge et en regard rasant. Garde les petits rochers lisibles là où le fond est proche. Ajoute la mousse aux obstacles, courbes et zones de cisaillement. Évalue les caustiques lorsqu’elles sont compatibles et perceptibles.
3. Pour une forme spécifique, utilise un maillage orienté par le relief et un débit visuel porté par UV ou champ de direction. À la cascade, assemble la lame continue, la turbulence et mousse du pied, les éclaboussures et une brume localisée. Calibre leur vitesse et intensité avec la hauteur et le débit visuel. [Ruisseau et cascade, du blocage aux preuves](references/stream-and-waterfall.md)
4. Compare le support par profil et API graphique. Prévois une surface de repli au même niveau avec reflets et mouvement suffisants pour préserver la lecture du paysage. Estime séparément le coût de transparence, réfraction, réflexion, ombres et particules.

## Exemple et validation

Sur un coude du ruisseau, suis une zone de mousse de l’amont à l’aval et observe le raccord avec le bassin. Vérifie que la surface ne coupe pas visiblement la rive et observe la disponibilité des reflets en pivotant la caméra. Calibre l’humidité des galets et la transition de couleur du fond. Compare les vues haute et basse et la fluidité en mouvement dans le Player.

Approfondis les [cours d’eau et bassins](../evoria-advanced-fluid-engineering/references/river-hydrodynamics.md), la [chute et son impact](../evoria-advanced-fluid-engineering/references/waterfall-simulation.md) et les [réglages HDRP et replis](../evoria-advanced-fluid-engineering/references/hdrp-integration.md). Choisis [Ingénierie avancée des fluides](../evoria-advanced-fluid-engineering/SKILL.md) lorsqu’il faut comparer des solveurs, établir un bilan de débit ou relier l’eau à d’autres milieux.

Associe `evoria-terrain-worldbuilding` pour la topographie, `evoria-hlsl-graphics` pour un écoulement personnalisé, `evoria-vfx-graph` pour l’impact, `evoria-environmental-audio` pour les sources et `evoria-performance-engineering` pour les passes. [HDRP Water 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/water.html)
