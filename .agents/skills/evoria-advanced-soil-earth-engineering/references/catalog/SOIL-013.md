# SOIL-013 — Microagrégats granuleux

**Composant · P1**

Employer la matrice du sol cible. GEO-110 sert de comparateur d’agrégation pour une terre organo-minérale. [GEO-110](../../../evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md)

## Contexte et échelle

Coupon de 0,25 m de côté. Observer des granules visibles de l’ordre du millimètre à quelques millimètres, selon la cohésion.

## Géométrie, matière et variante

- **Structure.** Générer une granulation dense irrégulière par déplacement local et plus fine en bump. Calibrer profondeur des vides et relief sans surélever la peau à chaque octave.
- **PBR.** Faire suivre la microrugosité à la nature des grains et aux contours des regroupements.
- **Variante.** Borner amplitude et densité avec le champ de compaction et la distance de vue.

## Implantation et contrôle

Inclure dans la pose les bandes de déplacement qui modifient réellement le contact. En rasante, le grain paraît irrégulier plutôt qu’identique sur toute la surface.

**Contrôle V2.** Tester deux cadrages au même calibre de grain. Confirmer quelles aspérités se projettent, puis contrôler le passage vers le bump dans les bandes intermédiaires.

## Prompt individuel

> Étalonne le microrelief sur un coupon réel de 0,25 m. Sépare les granules qui portent une parallaxe et les micropores optiques. Vérifie que le changement de dimensions du support conserve le calibre. Intègre le composant éditable dans le maître de sol qui le demande et partage ses prototypes. Livre le maître en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [PBR métrique](../pbr-microrelief-and-scale.md) · [Workflow Blender](../blender-procedural-workflow.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
