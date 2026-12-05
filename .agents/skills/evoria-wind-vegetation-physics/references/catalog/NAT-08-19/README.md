# NAT-08-19 — Changement de direction

**Scénario proposé.** Rotation de la direction du vent dans un temps défini, avec passage éventuel par le calme.

**Cible du cahier des charges.** Interpolation temporelle sans retournement brutal.

## Réemploi

[Vent partagé et rafales](../../../../evoria-advanced-atmosphere-weather-engineering/references/wind-turbulence.md) · [NAT-08-01](../NAT-08-01/README.md) · [NAT-08-05](../NAT-08-05/README.md)

## Réalisation

Interpoler le vecteur dans le repère monde. Traiter vitesse faible et renversement pour préserver la pose et le retour aux valeurs stables.

## Placement et interfaces

Conserver la chronologie de la météo et la même phase de base pendant la rotation.

## Contrôle ciblé

Comparer des pas de temps différents. Vérifier absence de bascule brusque à vitesse quasi nulle.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
