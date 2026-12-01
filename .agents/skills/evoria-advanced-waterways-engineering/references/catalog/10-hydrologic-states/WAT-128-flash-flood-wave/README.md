---
id: WAT-128
category: 10-hydrologic-states
source_title: "Crue soudaine"
english_alias: "Flash flood wave"
source_type: "état"
kind: StateProfile
priority: Futur
status: Planned
---

# WAT-128 — Crue soudaine

**Alias anglais** Flash flood wave · **Type** StateProfile · **Priorité** Futur · [Index](../../../index.md#wat-128)

Onde de montée transitoire propagée dans le réseau, temps de réponse et bilan explicites.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc isolé avec hydrogramme rapide et cotes initiales. Donner vitesse de propagation mesurée, amplitude et limites de stabilité. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Apport fort justifié, ports graduant propagation, débits et zone sûre. Contrat de résolution de front et exutoire explicite. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-127 Crue de rivière](../WAT-127-river-flood/README.md) · [WAT-130 Ruissellement après pluie](../WAT-130-delayed-rainfall-runoff/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer la montée localisée et son arrivée à 3 stations. Afficher chronomètre. Illustrer quelques secondes réelles de la dynamique locale. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Solveur partagé approprié si l’observable dépend du front. Animation illustrative documente vitesse et bilan sans présenter le résultat comme simulé. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder le calcul de propagation lorsque l’effet visuel est masqué. Simplifier la mousse avant la hauteur du front.

## Contrôles et livrables

Vérifier temps d’arrivée, résidu, stabilité aux deux pas et absence de crue instantanée générale ou de valeurs non finies.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T10](../../../validation/scenarios.md#t10) · [T13](../../../validation/scenarios.md#t13) · [T14](../../../validation/scenarios.md#t14) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
