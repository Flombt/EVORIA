---
id: WAT-133
category: 10-hydrologic-states
source_title: "Dégel et plaques flottantes"
english_alias: "Ice breakup and drifting floes"
source_type: "état"
kind: StateProfile
priority: Futur
status: Planned
---

# WAT-133 — Dégel et plaques flottantes

**Alias anglais** Ice breakup and drifting floes · **Type** StateProfile · **Priorité** Futur · [Index](../../../index.md#wat-133)

Fragmentation optionnelle, dérive et fonte cohérentes; conserver le volume équivalent en eau si simulé.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc futur avec plaques de taille, masse et dérive bornées. Suivre l’équivalent eau si les phases sont calculées. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lier état thermique, courant et limites de bassin. Identifier les éventuels ancrages de plaques et collisions mutuelles utiles. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-132 Gel de bordure de lac](../WAT-132-lake-shore-ice-formation/README.md) · [WAT-134 Assèchement progressif](../WAT-134-progressive-dry-down/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer décollement, dérive et fonte des plaques sur un plan test. Observer trajectoires et lumière au ras. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Instances de plaques réutilisables, advection et collisions sélectionnées. Un rendu illustratif annonce ses limites de transfert de phase. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Grouper petites plaques et réduire collisions hors interactions. Garder masse/stock lorsque nécessaire au bilan.

## Contrôles et livrables

Relever décalage temporel, absence de clipping majeur, conservation d’équivalent eau et continuité du niveau.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T13](../../../validation/scenarios.md#t13) · [T46](../../../validation/scenarios.md#t46) · [T51](../../../validation/scenarios.md#t51) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
