# SOIL-016 — Mottes fragmentées

**Composant · P2**

La terre meuble GEO-118 donne un comparateur si la fragmentation concerne un sol de chemin. Employer les matériaux du profil porteur. [GEO-118](../../../evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-118-loose-earth-trail/README.md)

## Contexte et échelle

Bord de motte broyée ou tombée. Sur un coupon de 0,25 m, relier les éclats de quelques millimètres au bloc source.

## Géométrie, matière et variante

- **Structure.** Fractionner une motte parent en quelques pièces de volumes inégaux et générer un bourrelet de fines. Séparer surfaces cassées et contours anciens.
- **PBR.** Assigner la matière fraîche aux plans de rupture et maintenir granulation sèche sur la poussière.
- **Variante.** Décliner rupture récente ou fragments émoussés et partiellement réincorporés.

## Implantation et contrôle

Sur les pièces mobiles ou pointes fragiles, définir un support de pose à la matrice et des exclusions locales. Contrôler la ligne de chute ou de broyage et le sens des faces en rasant.

**Contrôle V2.** Rattacher la distribution de tailles aux morceaux d’une même rupture. Montrer les fragments partiellement enterrés et des fines dans leurs contacts.

## Prompt individuel

> Divise une motte en éclats compatibles avec un seul volume parent. Fais décroître la taille des fragments depuis la cassure, puis redonne du support à chaque volume dans la matrice. Intègre le composant éditable dans le maître de sol qui le demande et partage ses prototypes. Livre le maître en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [PBR métrique](../pbr-microrelief-and-scale.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
