# NAT-08-17 — Transition LOD en mouvement

**Règle LOD proposé.** Deux représentations d’un même sujet, observées à la distance de bascule et durant la rafale.

**Cible du cahier des charges.** Continuité temporelle.

## Réemploi

[Vent, visibilité et coût](../../../../evoria-vegetation-engineering/references/production-and-validation.md#vent-visibilité-et-coût) · [NAT-08-03](../NAT-08-03/README.md) · [NAT-08-04](../NAT-08-04/README.md)

## Réalisation

Partager pose globale, phase et état de l’instance pendant la bascule. Réduire les mouvements de détail loin et maintenir les volumes extrêmes.

## Placement et interfaces

Publier enveloppe et correspondance des poids. Pour HDRP, réutiliser les mêmes données entre ombres et autres passes utiles.

## Contrôle ciblé

Alterner les seuils dans la même rafale. Vérifier silhouette, culling, ombres et éventuels vecteurs de mouvement en intégration demandée.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
