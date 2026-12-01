---
id: WAT-075
category: 05-standing-water
source_title: "Lac trouble riche en particules"
english_alias: "Turbid lake optics"
source_type: "profil/plan d'eau"
kind: OpticalProfile
priority: V2
status: Planned
---

# WAT-075 — Lac trouble riche en particules

**Alias anglais** Turbid lake optics · **Type** OpticalProfile · **Priorité** V2 · [Index](../../../index.md#wat-075)

Diffusion accrue et visibilité réduite, sans couleur uniforme; profondeur et concentration indépendantes.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc à trois concentrations et géométrie constante. Noter unité et étalonnage (concentration, extinction ou turbidité mesurée), profondeurs et distance de visibilité. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Appliquer à un plan d’eau porteur sans produire de nouveau bassin imposé. Règle de transition si mélange avec un affluent. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-063 Mare forestière peu profonde](../WAT-063-shallow-forest-pond/README.md) · [WAT-074 Lac profond oligotrophe de référence](../WAT-074-deep-oligotrophic-lake-optics/README.md) · [WAT-124 Front de mélange de turbidité](../../09-water-effects/WAT-124-turbidity-mixing-front/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Faire passer un nuage de particules sous surface animée et observer la perte de contraste de cibles, à profondeur fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil de diffusion et absorption selon relation mesurée/artistique déclarée. Turbidité séparée du fond et de la lumière. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Préférer un petit nombre de zones de concentration à lointain, sans variation brutale de transparence.

## Contrôles et livrables

Comparer clair/trouble avec mêmes cotes et lumière. Documenter l’atténuation en profondeur et la transition homogène ou spatiale.

Dans le `.blend`, prévoir profil optique versionné et démonstration sur hôte existant avec cibles à plusieurs profondeurs. Vérifier contrastes mesurés à géométrie et exposition constantes selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T43](../../../validation/scenarios.md#t43) · [T44](../../../validation/scenarios.md#t44) · [T46](../../../validation/scenarios.md#t46) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
