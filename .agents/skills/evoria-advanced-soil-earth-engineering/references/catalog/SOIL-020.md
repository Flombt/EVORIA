# SOIL-020 — Petits galets inclus

**Composant · P1**

GEO-090 définit le lit enchâssé. Réutiliser GEO-077 et, sur le parent approprié, GEO-081 dans leur plage de tailles. [GEO-077](../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [GEO-081](../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-081-quartz-veined-pebble/README.md) · [GEO-090](../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md)

## Contexte et échelle

Dépôt dont la source et le transport rendent plausible l’émoussement. Pour un petit patch, caler axe intermédiaire et émergence avec la coupe.

## Géométrie, matière et variante

- **Structure.** Faire pénétrer les galets de tailles différentes dans une matrice continue. Donner orientation par fabrique, forme d’appui et direction documentée.
- **PBR.** Réemployer matériaux éprouvés et moduler les faces mouillées au contact, en conservant peau et veines.
- **Variante.** Varier rondeur, émergence et tri hydrologique selon le secteur.

## Implantation et contrôle

Faire de la matrice la surface plantable. Les têtes de galets sont des obstacles pour les taxons concernés. Regarder les assises en coupe ou en rasante et la continuité du petit lit.

**Contrôle V2.** L’émergence et l’émoussement suivent le dépôt documenté. Contrôler la matrice qui rejoint les bords et la variation minérale entre les galets.

## Prompt individuel

> Instancie les galets prêts du parent compatible dans un patch enchâssé selon GEO-090. Laisse la matrice apparaître entre les faces arrondies et compare les alignements associés à l’imbrication et aux appuis. Intègre le composant éditable dans le maître de sol qui le demande et partage ses prototypes. Livre le maître en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Sources prêtes et provenance](../sources-and-reuse.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
