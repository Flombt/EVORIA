# NAT-08-04 — Rafale locale

**Scénario proposé.** Rafale locale traversant au moins deux pivots séparés à distance connue.

**Cible du cahier des charges.** Front spatial et retour amorti.

## Réemploi

[Vent partagé et rafales](../../../../evoria-advanced-atmosphere-weather-engineering/references/wind-turbulence.md) · [Réponses de la flore au vent](../../../../evoria-advanced-forest-flora-engineering/references/environment-response.md#vent-et-contact)

## Réalisation

Réutiliser le paquet de rafale partagé. Répartir temps d’arrivée par position puis filtrer la pose et son retour.

## Placement et interfaces

Le front conserve la vitesse et l’horloge d’autorité. Les variations d’instance restent secondaires.

## Contrôle ciblé

Mesurer passage et retour aux deux pivots. Le délai varie avec leur projection sur la direction du front.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
