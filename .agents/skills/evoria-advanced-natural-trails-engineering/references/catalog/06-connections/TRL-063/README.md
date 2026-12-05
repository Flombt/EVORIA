# TRL-063 — Transition de largeur

**Interface candidat · P1**

Modifier progressivement la largeur utile près d’un élargissement naturel ou d’un resserrement. Retoucher épaule et garde selon les appuis.

## Réemploi

[NAT-06-12](../../../../../evoria-forest-ground-assembly/references/catalog/NAT-06-12/README.md) · [NAT-12-14](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-14/README.md) · [TRL-037](../../04-edges/TRL-037/README.md) · [TRL-069](../TRL-069/README.md)

## Réglage et vérification

- **Paramètres.** Largeur d’entrée et de sortie, longueur de transition, asymétrie et variations de l’emprise latérale par station. Avec un voisin verrouillé, conserver la largeur de section, les masques et le gabarit à son port.
- **Incompatibilités.** Étirer le maillage et ses organes, pincer l’épaule, créer une limite en diagonale abrupte ou empiéter sur une racine.
- **Coût.** Recalculer masques et appuis sur l’emprise ancienne et nouvelle en tenant compte de la portée des filtres. Lire les poses du voisin verrouillé comme contraintes. Si la transition ne tient pas dans le tronçon édité, réduire ou déplacer l’élargissement.
- **Contrôle.** Contrôler la largeur en plusieurs coupes et la transition à hauteur humaine. Les grains et plantes gardent taille et ancrage. Au port fixe, comparer cotes, largeur et masques, puis vérifier les IDs et les transformations des poses du voisin.

[Contrat modulaire](../../../modular/assembly-contract.md) · [Tracé et coupes](../../../design/route-and-profiles.md) · [Bordures et usure](../../../ecology/edges-and-wear.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-063)
