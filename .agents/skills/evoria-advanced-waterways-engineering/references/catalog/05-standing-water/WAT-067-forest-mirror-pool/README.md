---
id: WAT-067
category: 05-standing-water
source_title: "Bassin miroir forestier"
english_alias: "Forest mirror pool"
source_type: "plan d'eau"
kind: Reservoir
priority: V1
status: Planned
---

# WAT-067 — Bassin miroir forestier

**Alias anglais** Forest mirror pool · **Type** Reservoir · **Priorité** V1 · [Index](../../../index.md#wat-067)

Surface calme avec micro-ondes, réflexion des arbres et de la lune; ouvertures libres de plantes.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Bassin test de 3–8 m de large. Cote constante en essai, vent abrité et amplitude de micro-ondes mesurable. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Prendre un site de rive calme avec ouvertures sans plante et support de canopée approuvé. Déclarer entrée et sortie ou isolation. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-063 Mare forestière peu profonde](../WAT-063-shallow-forest-pond/README.md) · [WAT-103 Nénuphar blanc — Nymphaea alba](../../08-aquatic-flora/WAT-103-white-water-lily-interface/README.md) · [WAT-114 Ondes de vent de petit plan d'eau](../../09-water-effects/WAT-114-small-waterbody-wind-waves/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Observer le reflet d’un objet témoin simple avec micro-ondes en faible vent. Changer la source neutre puis le point de vue dans la vue 3D. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Pool et reflets adaptés, normale fine à mouvement bas. L’éclairage et l’heure déterminent le reflet. Varier vent, ciel et couverture de plantes. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire mises à jour et résolution de reflet selon distance, conserver lisibilité spéculaire principale.

## Contrôles et livrables

La silhouette reflétée change avec observation et lumière. Mesurer faible agitation et absence de traînée solaire fixe.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T40](../../../validation/scenarios.md#t40) · [T41](../../../validation/scenarios.md#t41) · [T45](../../../validation/scenarios.md#t45).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
