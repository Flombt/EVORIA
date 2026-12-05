# SOIL-033 — Terre en cours de séchage

**État paramétrique · P1**

NAT-10 couvre sécheresse et séchage. Employer la rétention et le drainage de la station de départ. [NAT-10-06](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-06/README.md) · [NAT-10-19](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-19/README.md)

## Contexte et échelle

Après pluie, parcelle avec écarts d’exposition et de drainage. Relever les hauts qui sèchent et les refuges de fraîcheur selon le témoin.

## Géométrie, matière et variante

- **Structure.** Préserver les reliefs et les IDs de géométrie. Si un retrait significatif intervient, le traiter comme un changement documenté de support.
- **PBR.** Animer ou régler un masque de rétention gardant les creux frais plus longtemps lorsque cela convient à la matrice.
- **Variante.** Autoriser un gradient temporel piloté ou des instantanés de marche dans le fichier de travail.

## Implantation et contrôle

Conserver les mêmes candidats et matrices de placement. Revalider localement si le support change. À deux valeurs d’état, les taches de séchage suivent l’exposition sans déplacement des objets.

**Contrôle V2.** Revoir la progression entre hauts ressuyés et bas plus frais, avec géométrie et graines stables tant que le support reste identique.

## Prompt individuel

> Applique la courbe de ressuyage au maître de terre avec deux secteurs d’exposition. Garde des traces humides dans des reliefs compatibles et renseigne explicitement si la géométrie reste constante. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[États de surface](../moisture-and-surface-states.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
