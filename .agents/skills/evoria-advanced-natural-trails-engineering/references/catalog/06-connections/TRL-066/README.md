# TRL-066 — Transition sec-humide

**Interface candidat · P1**

Relier deux états d’une même matrice en fonction du terrain, de l’ombre de pluie, du drainage et de la rétention.

## Réemploi

[SOIL-058](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-058.md) · [NAT-10-19](../../../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-19/README.md) · [NAT-07-18](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-18/README.md) · [TRL-023](../../02-substrates/TRL-023/README.md)

## Réglage et vérification

- **Paramètres.** Portée et direction du gradient, état renseigné, topographie de rétention, remappages d’optique et rugosité.
- **Incompatibilités.** Séparation rectiligne sans rapport avec le flux, mélange qui change le relief ou eau libre sur un port sec.
- **Coût.** Réutiliser le matériau de terre et les champs d’état. Éviter un graphe météo par tronçon.
- **Contrôle.** Le gradient suit la topographie et le champ partagé, jusque dans la litière si pertinente. Les enduits humides ne masquent ni grains ni appuis.

[Contrat modulaire](../../../modular/assembly-contract.md) · [Soil Microstructure First et PBR](../../../soil/surface-and-materials.md) · [Drainage et traversées](../../../hydrology/drainage-and-crossings.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-066)
