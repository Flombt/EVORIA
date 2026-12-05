# TRL-039 — Lisière d'herbe très dense

**Assemblage candidat · P1**

Réutiliser les modules d’herbes denses et régler une transition locale vers la marche. Laisser de petites ouvertures dans le couvert pour varier la silhouette.

## Réemploi

[Maître d’herbes du dépôt](../../../../../../../ASSETS_3D_READY/Grass/EVORIA_ADVANCED_GRASS_LIBRARY_MASTER_01.blend) · [NAT-02-05](../../../../../evoria-grass-ground-cover/references/catalog/NAT-02-05/README.md) · [NAT-02-13](../../../../../evoria-grass-ground-cover/references/catalog/NAT-02-13/README.md) · [SOIL-053](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-053.md) · [NAT-12-14](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-14/README.md)

## Réglage et vérification

- **Paramètres.** Densité et taille des touffes, répartition par côté, longueur et largeur d’influence, taille projetée et portée du vent.
- **Incompatibilités.** Duplication du terrain de présentation du maître, bord coupé au cordeau, trou à la transition de LOD et dentelle d’alpha coûteuse.
- **Coût.** Instancier les collections utiles et mesurer un mètre avec la vraie densité, puis garder la couverture apparente aux LOD.
- **Contrôle.** La lisière dense reste continue sans barrer le cœur. Le passage entre couvert proche et lointain est stable à hauteur humaine.

[Bordures et usure](../../../ecology/edges-and-wear.md) · [Contrôles de coût](../../../performance/production-gates.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-039)
