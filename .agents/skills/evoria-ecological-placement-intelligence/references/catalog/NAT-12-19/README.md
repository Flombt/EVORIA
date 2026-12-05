# NAT-12-19 — Transition de biome

**Règle de transition proposé.** Écotone entre deux profils NAT-11 avec largeur et champs locaux partagés.

**Cible du cahier des charges.** Contraintes locales et gradients.

## Réemploi

[NAT-11-20](../../../../evoria-biome-architecture/references/catalog/NAT-11-20/README.md) · [NAT-11-08](../../../../evoria-biome-architecture/references/catalog/NAT-11-08/README.md) · [Affinités écologiques et pose de la flore](../../../../evoria-advanced-forest-flora-engineering/references/placement.md) · [Placement déterministe et retouches](../../../../evoria-procedural-generation/references/deterministic-placement.md)

## Réalisation

Mélanger les préférences par distance et conditions, après les exclusions dures. Garder des sous-zones et conserver les nuances de densité aux marges.

## Placement et interfaces

Consommer les deux révisions de profil, le champ de mélange et les incompatibilités propres au point.

## Contrôle ciblé

Comparer centre de chaque biome et plusieurs positions de marge, dont un point incompatible malgré un poids élevé.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
