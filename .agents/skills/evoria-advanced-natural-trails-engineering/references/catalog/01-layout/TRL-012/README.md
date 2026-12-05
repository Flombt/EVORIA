# TRL-012 — Passage entre deux obstacles

**Module candidat · P2**

Identifier le goulot entre deux emprises indépendantes. Adapter le tracé et le couvert bas sans déplacer les obstacles ni créer de mur de bordure.

## Réemploi

[NAT-12-14](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-14/README.md) · [NAT-12-06](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-06/README.md) · [NAT-12-08](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-08/README.md) · [Gabarit de locomotion](../../../../../evoria-cinematic-camera/SKILL.md)

## Réglage et vérification

- **Paramètres.** Largeur utile minimale, hauteur libre, saillies et ressauts, section de passage et marges aux deux obstacles.
- **Incompatibilités.** Largeur mesurée entre les pivots au lieu des formes, tige animée gênante, rétrécissement impossible à franchir avec le gabarit.
- **Coût.** Filtrer emprise et hauteur avant d’instancier les bordures. Garder la résolution élevée autour du goulot seulement.
- **Contrôle.** Tester les coupes aux bords des deux emprises et le point le plus étroit, végétation comprise. Dévier l’axe si le passage présumé échoue.

[Tracé et coupes](../../../design/route-and-profiles.md) · [Bordures et usure](../../../ecology/edges-and-wear.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-012)
