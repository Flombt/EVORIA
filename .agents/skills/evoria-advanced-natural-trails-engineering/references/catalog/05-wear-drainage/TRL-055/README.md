# TRL-055 — Ruissellement transversal

**Interface candidat · P2**

Préserver l’itinéraire d’un petit flux qui coupe le passage selon le dévers. Limiter les modifications à l’emprise nécessaire.

## Réemploi

[NAT-07-18](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-18/README.md) · [WAT-030](../../../../../evoria-advanced-waterways-engineering/references/catalog/02-streams/WAT-030-runoff-rill/README.md) · [WAT-130](../../../../../evoria-advanced-waterways-engineering/references/catalog/10-hydrologic-states/WAT-130-delayed-rainfall-runoff/README.md) · [NAT-12-15](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-15/README.md)

## Réglage et vérification

- **Paramètres.** Cotes amont et aval et au croisement, orientation du flux, afflux, dévers, capacité de passage existante et profil d’appui.
- **Incompatibilités.** Bordure qui fait barrage, chenal transversal nivelé, eau détournée vers une zone non prévue ou confusion entre interface et simulation.
- **Coût.** S’appuyer sur les champs et le profil du réseau. Limiter le terrain dense et les contrôles à la traversée utile.
- **Contrôle.** Vérifier en coupe que l’eau peut traverser le corridor, que la reprise de drainage est claire et que les ressauts conviennent à la marche.

[Drainage et traversées](../../../hydrology/drainage-and-crossings.md) · [Tracé et coupes](../../../design/route-and-profiles.md) · [Contrat modulaire](../../../modular/assembly-contract.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-055)
