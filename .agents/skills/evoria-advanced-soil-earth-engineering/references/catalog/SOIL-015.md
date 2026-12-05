# SOIL-015 — Mottes polyédriques

**Composant · P1**

Caler les mottes sur la cohésion et les plans de rupture du sol retenu. GEO-116 fournit l’exemple argileux. [GEO-116](../../../evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-116-clayey-forest-soil/README.md)

## Contexte et échelle

Couvrir de quelques centimètres à la taille du témoin. Lire axes, faces et degrés d’émoussement en 3D.

## Géométrie, matière et variante

- **Structure.** Construire plusieurs polyèdres asymétriques en plans et arêtes courtes. Ajouter un coin rompu ou un éclat d’arête et appuyer sur plusieurs faces.
- **PBR.** Employer des nuances distinctes sur faces exposées, cœur plus frais et fines en creux.
- **Variante.** Régler angularité et résistance à l’émiettement par matrice, garder dimensions plausibles.

## Implantation et contrôle

Compter les masses comme appuis durs ou obstacles selon cohésion, étendue et plante. En solide, les cassures n’évoquent ni cailloux homogènes ni boules de terre.

**Contrôle V2.** Comparer assemblage et cassure de motifs polyédriques. Les changements de plans restent lisibles sous deux incidences avec la même texture.

## Prompt individuel

> Sculpte des mottes polyédriques dont certaines faces sont nettes et d’autres émoussées par altération. Instancie en groupes et rétablis la continuité de la terre sous les bases. Intègre le composant éditable dans le maître de sol qui le demande et partage ses prototypes. Livre le maître en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [Structure et profils](../soil-structure-and-profiles.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
