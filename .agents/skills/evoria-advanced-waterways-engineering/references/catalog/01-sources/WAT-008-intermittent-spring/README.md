---
id: WAT-008
category: 01-sources
source_title: "Source intermittente"
english_alias: "Intermittent spring"
source_type: "état/source"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-008 — Source intermittente

**Alias anglais** Intermittent spring · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-008)

Émission activée selon disponibilité hydrologique, avec vidange progressive du chenal; état sec rendu sans disparition brutale.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Configuration d’essai sur une fissure et un chenal. Définir deux seuils de stock (activation et extinction), un débit minimal et une durée de vidange. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Profil appliqué à WAT-001 ou WAT-002 avec alimentation et exutoire existants. Maintenir le même lit à sec. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-001 Source ponctuelle de fissure](../WAT-001-fissure-spring/README.md) · [WAT-028 Ruisseau temporaire](../../02-streams/WAT-028-ephemeral-brook/README.md) · [WAT-134 Assèchement progressif](../../10-hydrologic-states/WAT-134-progressive-dry-down/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Montrer l’amorçage, quelques secondes de flux réel, puis la décroissance et le lit restant humide. Étiqueter l’ellipse accélérée. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Courbe de débit et enveloppe de mouillage. Dissiper les flux résiduels et traiter le résultat de requête Dry à l’arrêt. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Espacer les mises à jour du stock sans sauter le franchissement des seuils. Garder le séchage de rive perceptible.

## Contrôles et livrables

Mesurer chronologie et volume de vidange, absence de scintillement aux seuils et réactivation au bon niveau.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T11](../../../validation/scenarios.md#t11) · [T12](../../../validation/scenarios.md#t12) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
