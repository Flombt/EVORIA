# TRL-067 — Bifurcation en Y

**Module candidat · P2**

Construire une bifurcation en Y justifiée par deux destinations. Relier trois ports à une surface unique et façonner un décrochement de bord plausible.

## Réemploi

[NAT-07-20](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-20/README.md) · [NAT-12-14](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-14/README.md) · [SOIL-060](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-060.md) · [TRL-061](../TRL-061/README.md)

## Réglage et vérification

- **Paramètres.** Angle des branches, emprise de fusion, cotes et largeurs des ports, continuité de marche, masques de pose et drainage.
- **Incompatibilités.** Addition de trois masques de densité, petite île artificielle, overlap de peaux ou filiation de branche indéterminée.
- **Coût.** Arbitrer les candidats une fois dans l’emprise commune et instancier les collections déjà partagées. Densifier la peau localement.
- **Contrôle.** Vérifier que les deux bras se lisent à l’approche et que la convergence ne contient ni double densité ni zone coplanaire.

[Contrat modulaire](../../../modular/assembly-contract.md) · [Tracé et coupes](../../../design/route-and-profiles.md) · [Bordures et usure](../../../ecology/edges-and-wear.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-067)
