# NAT-12-01 — Sélection par biome

**Règle de filtre proposé.** Sélection de ressources pour une station et une strate, au niveau de la cellule du générateur.

**Cible du cahier des charges.** Filtrer les ressources approuvées et compatibles.

## Réemploi

[NAT-11-01](../../../../evoria-biome-architecture/references/catalog/NAT-11-01/README.md) · [NAT-11-05](../../../../evoria-biome-architecture/references/catalog/NAT-11-05/README.md) · [Registre central des assets](../../../../../../docs/ASSET_REGISTER.md) · [Profil d’emprise d’arbre](../../../../evoria-advanced-tree-ecosystem-engineering/assets/templates/placement-profile.json)

## Réalisation

Construire l’intersection entre palette du biome, rôle dans la strate et ressources approuvées pour la phase. Conserver les alias vers les IDs propriétaires et retirer les variantes indisponibles.

## Placement et interfaces

Consommer profil et révision de catalogue. Exposer motif distinct pour taxon hors biome et ressource non admise.

## Contrôle ciblé

Comparer deux stations et une ressource planifiée. Vérifier qu’aucun poids élevé ne compense une incompatibilité.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
