---
id: WAT-063
category: 05-standing-water
source_title: "Mare forestière peu profonde"
english_alias: "Shallow forest pond"
source_type: "plan d'eau"
kind: Reservoir
priority: V1
status: Planned
---

# WAT-063 — Mare forestière peu profonde

**Alias anglais** Shallow forest pond · **Type** Reservoir · **Priorité** V1 · [Index](../../../index.md#wat-063)

Eau calme, rides de vent et fond visible par endroits; niveau global, contours irréguliers.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Essai de mare irrégulière de 2–6 m de large et profondeur utile de 0,15–0,6 m. Mesurer emprise/volume à 3 niveaux. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Mare isolée ou échange faible documenté. Lier contours, fond, pente de berge et bord libre. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-091 Berge terreuse douce](../../07-banks-beds/WAT-091-gentle-earth-bank/README.md) · [WAT-114 Ondes de vent de petit plan d'eau](../../09-water-effects/WAT-114-small-waterbody-wind-waves/README.md) · [WAT-115 Ondulations concentriques de pluie](../../09-water-effects/WAT-115-concentric-rain-ripples/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer rides de vent et quelques cercles d’impact. Observer un fond visible proche d’une rive et une poche plus profonde. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Pool ou mesh local de faible courant, niveaux et profils d’eau indépendants des rives. Prévoir variante de couvert et vent léger. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder le contour et un mouvement discret, réduire bandes de rides et profondeur des contributions de caustique.

## Contrôles et livrables

Comparer une cible de fond proche et lointaine, relever dérive locale et démontrer absence de courant directionnel généralisé.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T35](../../../validation/scenarios.md#t35) · [T43](../../../validation/scenarios.md#t43) · [T47](../../../validation/scenarios.md#t47).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
