# NAT-10-20 — Transition pluie-neige

**Scénario de transition proposé.** Passage de pluie à neige dans un domaine et un intervalle de météo définis.

**Cible du cahier des charges.** États compatibles, continuité temporelle.

## Réemploi

[Stocks et fonte de neige](../../../../evoria-advanced-atmosphere-weather-engineering/references/snow-ice-accumulation.md) · [Mouillage et rétention](../../../../evoria-advanced-atmosphere-weather-engineering/references/dynamic-wetness.md) · [Bilan hydrologique météo](../../../../evoria-advanced-atmosphere-weather-engineering/references/hydrological-cycle.md)

## Réalisation

Consommer les fractions des phases, distribuer le flux total selon le fournisseur et conserver le film préexistant. Interpoler les couvertures dans les limites du support.

## Placement et interfaces

Publier les unités et le temps de transition. Conserver stocks, phase des précipitations et couche optique séparés.

## Contrôle ciblé

Comparer deux pas de temps et une inversion en cours de transition. Vérifier continuité et bilan.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
