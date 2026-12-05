# NAT-12-21 — Réexécution identique

**Cas de rejeu proposé.** Deux ou plusieurs exécutions sur les mêmes entrées versionnées et un petit jeu de secteurs.

**Cible du cahier des charges.** Même configuration, mêmes choix.

## Réemploi

[Placement déterministe et retouches](../../../../evoria-procedural-generation/references/deterministic-placement.md) · [NAT-12-17](../NAT-12-17/README.md) · [NAT-12-16](../NAT-12-16/README.md)

## Réalisation

Trier les résultats par identifiants canoniques, comparer décisions et transformées et expliciter tolérance. Tester la lecture des retouches et des marges dans des sessions distinctes.

## Placement et interfaces

Garder profils, état d’horloge pertinent et seed identiques. Journaliser les versions nécessaires si l’implémentation est demandée.

## Contrôle ciblé

Confirmer l’égalité attendue au rejeu, l’indépendance d’ordre promise et des variations bornées après changement de seed.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
