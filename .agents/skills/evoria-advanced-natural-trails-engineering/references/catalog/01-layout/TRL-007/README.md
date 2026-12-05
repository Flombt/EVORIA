# TRL-007 — Sentier sinueux en S

**Module candidat · P1**

Relier deux courbures inverses par une inflexion ample motivée par deux ouvertures ou obstacles. Faire évoluer la largeur sur la station.

## Réemploi

[TRL-005](../TRL-005/README.md) · [TRL-006](../TRL-006/README.md) · [NAT-07-20](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-20/README.md) · [NAT-12-14](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-14/README.md)

## Réglage et vérification

- **Paramètres.** Positions et tangentes aux ports, stations de changement de courbure, rayon de chaque lobe et sections intermédiaires.
- **Incompatibilités.** Succession sinusoïdale, rupture de direction à l’inflexion ou influence d’un lobe sur la peau de son voisin.
- **Coût.** Réutiliser la peau et les champs communs. Densifier la courbe seulement aux endroits où les sections en ont besoin.
- **Contrôle.** Le profil, les épaules et les détails progressent sans torsion ni brusque resserrement au changement de courbure.

[Tracé et coupes](../../../design/route-and-profiles.md) · [Contrat modulaire](../../../modular/assembly-contract.md) · [Soil Microstructure First et PBR](../../../soil/surface-and-materials.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-007)
