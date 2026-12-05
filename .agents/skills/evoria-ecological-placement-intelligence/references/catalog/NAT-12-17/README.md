# NAT-12-17 — Variation contrôlée

**Règle de variation proposé.** Variantes d’une référence admise, orientation et dimensions dans leurs plages qualifiées.

**Cible du cahier des charges.** Ordre et seed reproductibles.

## Réemploi

[Placement déterministe et retouches](../../../../evoria-procedural-generation/references/deterministic-placement.md) · [Profil d’emprise d’arbre](../../../../evoria-advanced-tree-ecosystem-engineering/assets/templates/placement-profile.json) · [NAT-02-05](../../../../evoria-grass-ground-cover/references/catalog/NAT-02-05/README.md)

## Réalisation

Dériver des sous-graines de la cellule et de l’ID canonique. Séparer décision de variante et transformation, puis rescanner les contraintes de taille et rotation.

## Placement et interfaces

Conserver algorithme, encodage, ordre de tri, plages et révision des règles. Ne réordonner les références que par clés stables.

## Contrôle ciblé

Mélanger l’ordre d’entrée, comparer deux sélections et vérifier les extrêmes d’échelle et d’orientation.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
