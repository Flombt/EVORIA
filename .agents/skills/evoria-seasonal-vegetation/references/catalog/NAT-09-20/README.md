# NAT-09-20 — Transition printemps-été

**Transition proposé.** Passage printanier vers le feuillage mature sur des cohortes et dates fixées.

**Cible du cahier des charges.** États reproductibles sans saut brutal.

## Réemploi

[NAT-09-02](../NAT-09-02/README.md) · [NAT-09-03](../NAT-09-03/README.md) · [NAT-09-04](../NAT-09-04/README.md) · [Horloge et calendrier EVORIA](../../../../evoria-advanced-atmosphere-weather-engineering/references/world-time-system.md)

## Réalisation

Évaluer les fenêtres de déploiement et conserver les attaches et l’ordre de bascule stables entre groupes. Lisser les paramètres optiques pendant l’ouverture utile.

## Placement et interfaces

Garder version et phase par cohorte. Reconstruire l’état après chargement ou changement de date.

## Contrôle ciblé

Comparer une avance continue et un saut à la même date avec mêmes entrées, puis vérifier la continuité entre LOD.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
