---
id: WAT-134
category: 10-hydrologic-states
source_title: "Assèchement progressif"
english_alias: "Progressive dry down"
source_type: "état"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-134 — Assèchement progressif

**Alias anglais** Progressive dry down · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-134)

Diminution de volume et zones humides résiduelles; le fond reste visible, pas de disparition instantanée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Emprise passant d’un film quelques cm à fond sec. Définir pertes et seuil de profondeur de rendu et de validité de requête. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Garder le fond, exutoire et masque de séchage. Sites restant en flaques isolées ont stocks et états séparés. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-064 Mare temporaire](../../05-standing-water/WAT-064-temporary-pond/README.md) · [WAT-088 Lit humide sans eau libre](../../06-wetlands/WAT-088-wet-bed-with-no-free-water/README.md) · [WAT-125 Étiage](../WAT-125-seasonal-low-flow/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer réduction du volume et de l’emprise, puis lumière reflétée sur sol humide. Montrer dernier filet à vitesse normale. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Courbe de débit et infiltration/évaporation, gestion Dry explicite, transition PBR séparée sur la surface émergée. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Espacer calcul agrégé sans faire clignoter les petites zones au seuil.

## Contrôles et livrables

Prouver volume non négatif, retrait du contour, absence de query d’eau libre hors emprise et séchage résiduel continu.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T11](../../../validation/scenarios.md#t11) · [T12](../../../validation/scenarios.md#t12) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
