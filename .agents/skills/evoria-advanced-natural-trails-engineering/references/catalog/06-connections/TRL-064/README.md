# TRL-064 — Transition de pente

**Interface candidat · P1**

Relier deux pentes en gardant un profil vertical continu sur toutes les sections. Adapter le bord au relief porteur et à l’eau.

## Réemploi

[NAT-07-20](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-20/README.md) · [NAT-07-17](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-17/README.md) · [TRL-008](../../01-layout/TRL-008/README.md) · [Gabarit de locomotion](../../../../../evoria-cinematic-camera/SKILL.md)

## Réglage et vérification

- **Paramètres.** Cotes et tangentes verticales aux ports, stations de changement de pente, dévers, ressauts et exutoire.
- **Incompatibilités.** Marche cachée au raccord, bosse de compensation, tronçon à pente incompatible ou creux ajouté sans sortie.
- **Coût.** Évaluer localement la surface de marche et son proxy. Conserver les groupes Terrain et SOIL communs.
- **Contrôle.** Comparer les profils calculés et la peau Blender en long et en travers. Vérifier la plus forte pente, les appuis et le drainage.

[Contrat modulaire](../../../modular/assembly-contract.md) · [Tracé et coupes](../../../design/route-and-profiles.md) · [Drainage et traversées](../../../hydrology/drainage-and-crossings.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-064)
