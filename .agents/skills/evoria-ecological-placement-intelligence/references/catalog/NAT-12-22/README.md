# NAT-12-22 — Modification locale

**Règle de mise à jour proposé.** Modification localisée d’un champ ou d’un objet, avec halo de dépendances documenté.

**Cible du cahier des charges.** Ne pas reconstruire inutilement toute la carte.

## Réemploi

[Placement déterministe et retouches](../../../../evoria-procedural-generation/references/deterministic-placement.md) · [Aperçu et annulation d’éditeur](../../../../evoria-editor-tooling/SKILL.md) · [NAT-12-07](../NAT-12-07/README.md) · [NAT-12-21](../NAT-12-21/README.md)

## Réalisation

Identifier les cellules touchées et les dépendances à recalculer jusqu’à stabilisation des conflits. Prévisualiser le delta et réappliquer aux seules instances générées concernées.

## Placement et interfaces

Conserver positions manuelles, identités des zones stables et statuts de versions. Gérer les ajouts, changements et retraits avec une transaction d’éditeur si demandée.

## Contrôle ciblé

Comparer résultat local au résultat global selon la garantie choisie. Vérifier marges, voisins, invariance hors emprise et préservation des retouches.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
