# SOIL-055 — Transition terre–gravier

**Raccord · P1**

GEO-098 couvre le mélange matrice–gravier. GEO-120 sert pour le chemin diffus. GEO-127 s’applique si la marge donne aussi sur de la litière. [GEO-098](../../../evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-098-gravel-mixed-with-soil/README.md) · [GEO-120](../../../evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-120-diffuse-gravel-trail/README.md) · [GEO-127](../../../evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-127-gravel-to-litter-trail-edge/README.md)

## Contexte et échelle

Marge de dépôt ou de chemin passant de matrice terreuse à un gravier plus concentré. Relever largeur et classes de clastes de chaque secteur.

## Géométrie, matière et variante

- **Structure.** Faire évoluer inclusion, fraction émergée et tailles en continu. Laisser quelques langues de matrice dans la zone de gravier et inversement.
- **PBR.** Mélanger matière minérale et terre par phase et état, avec la rugosité conservée de chaque constituant.
- **Variante.** Varier largeur et proportions selon le dépôt, garder le parent et l’échelle de chaque fragment.

## Implantation et contrôle

Publier les exclusions solides et densités admissibles. Attribuer une cellule unique aux clastes de bord. Lire en relief le changement de composition à travers la bande, sans ligne uniforme ni bande dénudée de joint.

**Contrôle V2.** Contrôler la gradation réelle de tailles, d’inclusion et d’humidité à travers le raccord. Les granulats frontaliers gardent une seule instance.

## Prompt individuel

> Raccorde une matrice GEO-098 à un secteur plus riche en gravier. Fais varier le tri et l’enfouissement en zone de mélange, puis vérifie la continuité des clastes et des appuis le long du joint. Intègre le raccord dans le maître de terrain concerné ou dans le module de raccord demandé. Livre la source en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [Contrat modulaire](../modular-surface-contract.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
