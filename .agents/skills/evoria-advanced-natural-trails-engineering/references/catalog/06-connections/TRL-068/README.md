# TRL-068 — Jonction latérale en T

**Module candidat · P2**

Introduire un embranchement latéral motivé par une destination réelle. Couper et raccorder la peau dans la jonction commune en conservant la lecture du chemin principal.

## Réemploi

[NAT-07-20](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-20/README.md) · [NAT-12-14](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-14/README.md) · [TRL-002](../../01-layout/TRL-002/README.md) · [TRL-050](../../05-wear-drainage/TRL-050/README.md)

## Réglage et vérification

- **Paramètres.** Ports entrant et sortant de l’axe principal, angle et pente de la branche, largeur utile, emprise commune et état de fréquentation.
- **Incompatibilités.** Bande secondaire superposée, seuil de pente, excavation en angle rigide, masque principal qui gomme toute la reprise latérale.
- **Coût.** Limiter le recalcul aux zones incidentes et arbitrer une seule fois les poses dans l’emprise commune.
- **Contrôle.** Le départ secondaire se lit et le principal garde sa direction. Contrôler continuité, garde libre au virage et absence de duplication.

[Contrat modulaire](../../../modular/assembly-contract.md) · [Tracé et coupes](../../../design/route-and-profiles.md) · [Bordures et usure](../../../ecology/edges-and-wear.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-068)
