# SOIL-060 — Raccord universel de parcelles

**Contrat · P1**

Réutiliser les ports NAT-07 et les données de placement déterministe. SOIL-060 définit le raccord de surface pour un assemblage paramétrique. [NAT-07-20](../../../evoria-terrain-erosion/references/catalog/NAT-07-20/README.md)

## Contexte et échelle

Deux parcelles de terre au sein d’une grille monde commune. Contrôler des emprises différentes, avec taille des granulats et support constant.

## Géométrie, matière et variante

- **Structure.** Partager hauteurs et échantillons de pente aux limites, mélange des reliefs et une marge de placement. Résoudre chaque candidat à un seul propriétaire.
- **PBR.** Mélanger les propriétés et données PBR de profil au même repère. Partager la projection métrique et les masques de transition.
- **Variante.** Prévoir bords continus ou ports compatibles avec orientation, pente et tolérances explicites. Respecter le sens aval.

## Implantation et contrôle

Publier cote, normale, continuité de composition, exclusions et clés de placement. Rejeter ports et jeux d’appui incompatibles. Comparer mêmes points, tailles, normales, instances uniques et matériau à travers le bord dans le fichier de l’assemblage.

**Contrôle V2.** Échantillonner le même XY des deux côtés et comparer les champs V2, la pente transversale et les candidats frontaliers. Vérifier sans végétation, à la même taille de grain.

## Prompt individuel

> Relie les deux parcelles demandées par le contrat métrique partagé. Calcule le profil de bord et vérifie hauteur, pente, normales et calibre du grain, puis traite les instances frontalières avec un propriétaire unique. Consigne les valeurs réellement utilisées dans le maître. Renseigne le contrat dans le maître de l’assemblage demandé et conserve les données de raccord. Pour une demande de fiche, livre la spécification seule.

[Contrat modulaire](../modular-surface-contract.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Workflow Blender](../blender-procedural-workflow.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
