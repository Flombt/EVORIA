# SOIL-046 — Terre à micro-rigoles

**Application · P1**

Réutiliser GEO-123 et NAT-06-14 dans un chemin. Employer les règles NAT-07 pour l’amont, l’aval et les coupes hors chemin. [GEO-123](../../../evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-123-runoff-rilled-trail/README.md) · [NAT-07-15](../../../evoria-terrain-erosion/references/catalog/NAT-07-15/README.md) · [NAT-06-14](../../../evoria-forest-ground-assembly/references/catalog/NAT-06-14/README.md)

## Contexte et échelle

Petit chenal superficiel issu d’une pente et d’un parcours du ruissellement. Prendre un tronçon de 1 à 2 m si cela couvre sa section et son aval.

## Géométrie, matière et variante

- **Structure.** Tailler un fond et des bords asymétriques, avec petits seuils et zones d’affouillement. Amener fines et grains triés aux ralentissements en aval.
- **PBR.** Faire suivre changement de phase minérale et humidité au passage, avec grains lavés aux points exposés.
- **Variante.** Varier sillon actif ou trace ancienne comblée. Garder les ports d’orientation et la largeur utiles.

## Implantation et contrôle

Calculer le contact au niveau du fond évalué, filtrer les pentes latérales et les zones WAT si présentes. Vérifier profil longitudinal, écoulement vers sortie et lecture des sections de profil.

**Contrôle V2.** Contrôler en profil la pente, les irrégularités des berges et le tri du sédiment aux points de ralentissement. En macro, confirmer les vrais creux.

## Prompt individuel

> Construis une rigole à partir du drainage calculé et de la méthode GEO-123 si un chemin existe. Trace sa sortie, érode les berges par endroits et accumule les fines au ralentissement. Compare le profil humide et ressuyé à géométrie constante. Livre la source éditable en MODEL_ONLY selon le standard de la bibliothèque Ground.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [Contrat modulaire](../modular-surface-contract.md) · [États de surface](../moisture-and-surface-states.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
