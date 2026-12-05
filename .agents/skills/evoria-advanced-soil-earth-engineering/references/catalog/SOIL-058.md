# SOIL-058 — Transition terre sèche–humide

**Raccord · P1**

Relier le gradient aux champs NAT-10 et au drainage NAT-07. Employer le même profil physique de substrat sur la bande sauf preuve d’apport. [NAT-10-04](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-04/README.md) · [NAT-10-19](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-19/README.md) · [NAT-07-18](../../../evoria-terrain-erosion/references/catalog/NAT-07-18/README.md)

## Contexte et échelle

Transition sèche–humide à travers un seuil de rétention ou d’exposition. Repérer un haut et un bas, même sur quelques mètres.

## Géométrie, matière et variante

- **Structure.** Garder terrain, agrégats, fragments et racines continus. Modéliser de petites différences de position ou de dépôt si le témoin les montre.
- **PBR.** Lier teinte, rugosité et film à la rétention et aux matériaux du site. Les zones de saturation ont leur propre état et validité.
- **Variante.** Faire varier frontière par drainage et temps sans rerépartir arbitrairement les ressources.

## Implantation et contrôle

Vérifier positions, rotations et clés d’instances de part et d’autre avec état d’aptitude transmis séparément. Le passage se lit en éclairage stable et garde texture, géométrie et appuis continus.

**Contrôle V2.** Contrôler couleur et rugosité indépendamment d’un déplacement de végétation. Maintenir les mêmes profils, positions, supports et reprises locales.

## Prompt individuel

> Prépare un gradient sèche–humide dans le même support. Fais remonter l’humidité selon la rétention depuis les creux et vérifie que les pierres et les appuis restent stables aux deux extrêmes. Intègre le raccord dans le maître de terrain concerné ou dans le module de raccord demandé. Livre la source en MODEL_ONLY.

[États de surface](../moisture-and-surface-states.md) · [Contrat modulaire](../modular-surface-contract.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
