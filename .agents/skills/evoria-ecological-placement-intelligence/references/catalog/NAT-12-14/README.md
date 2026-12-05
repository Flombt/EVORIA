# NAT-12-14 — Exclusion de sentier

**Règle d’exclusion proposé.** Bande de chemin praticable issue d’un tracé et d’une largeur utile liés à la locomotion.

**Cible du cahier des charges.** Préserver le passage praticable.

## Réemploi

[NAT-06-12](../../../../evoria-forest-ground-assembly/references/catalog/NAT-06-12/README.md) · [NAT-07-16](../../../../evoria-terrain-erosion/references/catalog/NAT-07-16/README.md) · [Placement déterministe et retouches](../../../../evoria-procedural-generation/references/deterministic-placement.md)

## Réalisation

Construire un volume ou un masque avec marge à la capsule et aux organes mobiles. Évaluer toute l’emprise de l’objet et la garde en hauteur après la pose.

## Placement et interfaces

Le terrain possède tracé et largeur. Les retouches verrouillées et gabarit de marche sont lus avant la composition visuelle.

## Contrôle ciblé

Tester un pivot extérieur dont une branche traverse le chemin et un patch dont seuls les brins périphériques restent admis.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
