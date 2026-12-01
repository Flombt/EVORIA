---
id: WAT-146
category: 12-marine
source_title: "Océan au large"
english_alias: "Offshore ocean"
source_type: "plan d'eau"
kind: MarineSurface
priority: Futur
status: Planned
---

# WAT-146 — Océan au large

**Alias anglais** Offshore ocean · **Type** MarineSurface · **Priorité** Futur · [Index](../../../index.md#wat-146)

Houle multi-échelle, surface étendue à LOD; modèle spectral ou HDRP natif selon coût.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Étendue du large, données de houle par bandes et directions. Choisir domaine de validation et distance d’horizon selon le point de vue. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Surface partagée pour l’horizon et couplage aux profils côtiers. Sources de vent et spectres versionnées. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-145 Mer côtière calme](../WAT-145-calm-coastal-sea/README.md) · [WAT-147 Houle de longue période](../WAT-147-long-period-swell/README.md) · [WAT-150 Mer agitée par tempête](../WAT-150-stormy-sea-state/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer bandes de longueurs d’onde et directions distinctes. Comparer à ras de l’eau et en vue large, puis tester plusieurs longueurs de boucle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface native ou spectres (p. ex. FFT) et LOD infinis selon coût. Utiliser du temps commun entre tuiles avec optique calibrée. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Tessellation adaptative et regroupement des reflets, conserver phase et silhouettes de houle de l’horizon.

## Contrôles et livrables

Profiler trois distances, vérifier stabilité de l’horizon, spectre et transitions entre tuiles. Vérifier la fluidité de lecture dans le viewport. Pour une intégration Unity demandée, confirmer le support de l’API cible.

Dans le `.blend`, prévoir surface animée, contraintes de côte/horizon et profil de houle, de profondeur et de rendu. Vérifier vues au ras de la surface et au large, mesures de phase et de cote selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T32](../../../validation/scenarios.md#t32) · [T38](../../../validation/scenarios.md#t38) · [T59](../../../validation/scenarios.md#t59) · [T60](../../../validation/scenarios.md#t60).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [USACE, vagues](../../../sources.md#waves) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
