# NAT-12-03 — Sélection par humidité

**Règle de filtre proposé.** Humidité de station avec sémantique, résolution et durée. Distinguer état superficiel immédiat et sol.

**Cible du cahier des charges.** Profil documenté, inconnu traité explicitement.

## Réemploi

[NAT-07-18](../../../../evoria-terrain-erosion/references/catalog/NAT-07-18/README.md) · [NAT-10-04](../../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-04/README.md) · [Affinités écologiques et pose de la flore](../../../../evoria-advanced-forest-flora-engineering/references/placement.md)

## Réalisation

Traiter explicitement disponibilité et unité du champ. Vérifier la station contre les plages documentées et employer une préférence douce à l’intérieur des contraintes.

## Placement et interfaces

Météo ou terrain fournit le champ et sa validité. Le profil de taxon indique s’il s’agit d’une condition dure.

## Contrôle ciblé

Vérifier sol compatible, trop humide et valeur absente. La dernière reste inconnue et la règle indispensable empêche l’admission.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
