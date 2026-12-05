# NAT-10-17 — Fonte progressive

**Contrat de transfert proposé.** Fonte sur une cellule et un intervalle, avec stocks avant et après en unités cohérentes.

**Cible du cahier des charges.** Apports hydrologiques non comptés deux fois.

## Réemploi

[Stocks et fonte de neige](../../../../evoria-advanced-atmosphere-weather-engineering/references/snow-ice-accumulation.md) · [Bilan hydrologique météo](../../../../evoria-advanced-atmosphere-weather-engineering/references/hydrological-cycle.md) · [NAT-10-16](../NAT-10-16/README.md)

## Réalisation

Consommer le taux du propriétaire, borner la fonte au stock disponible puis affecter l’eau au film, à l’infiltration ou au ruissellement selon contrat.

## Placement et interfaces

Donner un propriétaire à chaque stock et un identifiant à chaque transfert. Consigner ce qui est compté comme entrée ou sortie.

## Contrôle ciblé

Vérifier bilan au pas et à la reprise. La somme des apports ne dépasse pas le stock retiré et les entrées déclarées.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
