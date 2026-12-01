---
id: WAT-144
category: 11-tides-estuaries
source_title: "Surcote météorologique"
english_alias: "Meteorological storm surge"
source_type: "état"
kind: StateProfile
priority: Futur
status: Planned
---

# WAT-144 — Surcote météorologique

**Alias anglais** Meteorological storm surge · **Type** StateProfile · **Priorité** Futur · [Index](../../../index.md#wat-144)

Contribution de vent et pression séparée de la marée; niveau régional et inondation si terrain compatible.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Série météo de vent et de pression et surcote en m au datum choisi. Prendre deux cas ayant même marée avec et sans perturbation. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Transmettre perturbation à une région côtière connectée, sélectionner l’emprise inondable et les exutoires. Conserver constituants harmoniques inchangés. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-136 Estran sableux à marée haute](../WAT-136-sandy-tidal-flat-at-high-tide/README.md) · [WAT-143 Cycle vives-eaux/mortes-eaux](../WAT-143-spring-neap-tide-cycle/README.md) · [WAT-150 Mer agitée par tempête](../../12-marine/WAT-150-stormy-sea-state/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer recouvrement supplémentaire du même terrain puis retrait. Montrer interactions locales réelles des vagues et de la rive. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Ajouter un état météo distinct à la cote régionale, avec délais et limite d’emprise. L’eau courante se règle selon gradients. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Laisser temps et cote régionaux actifs même hors écran, réduire VFX locaux au loin.

## Contrôles et livrables

Comparer deux courbes de niveau, isoler la contribution météo et vérifier emprise et run-up au terrain.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T15](../../../validation/scenarios.md#t15) · [T52](../../../validation/scenarios.md#t52) · [T54](../../../validation/scenarios.md#t54) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
