# SOIL-017 — Matrice à pores apparents

**Composant · P1**

Les vides complètent la structure du profil hôte. GEO-110 fournit un analogue d’agrégats et racines. [GEO-110](../../../evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md)

## Contexte et échelle

Macro d’une matrice agrégée, de 0,25 m de côté. Relever taille des ouvertures en mm et profondeur visible plutôt qu’une porosité volumique non mesurée.

## Géométrie, matière et variante

- **Structure.** Former les pores comme interstices entre mottes ou creux creusés dans la peau. Varier col des ouvertures, parois et terminaison. Réserver forme tubulaire aux passages racinaires documentés.
- **PBR.** Garder couleur de la matrice dans les vides. Utiliser micro-bump à l’échelle optique et l’ombre réelle dans les cavités.
- **Variante.** Varier pores ouverts, obstrués par des fines ou écrasés par le passage.

## Implantation et contrôle

Retourner une exclusion quand une ouverture ne supporte pas l’empreinte. Décrire le fond s’il est la surface de contact recherchée. Faire tourner la lumière et vérifier la parallaxe de chaque pore significatif.

**Contrôle V2.** Vérifier largeur et profondeur des pores sur le maillage. Une même cavité change d’ombre quand la lumière tourne, avec le fond et les parois visibles selon l’angle.

## Prompt individuel

> Sur une matrice agrégée, ouvre des pores irréguliers qui prolongent les contacts entre mottes, choisis quelques zones partiellement obstruées et compare une rasante de chaque côté. Intègre le composant éditable dans le maître de sol qui le demande et partage ses prototypes. Livre le maître en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [PBR métrique](../pbr-microrelief-and-scale.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
