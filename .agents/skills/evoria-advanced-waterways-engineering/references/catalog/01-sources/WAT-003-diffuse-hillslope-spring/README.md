---
id: WAT-003
category: 01-sources
source_title: "Source de versant diffuse"
english_alias: "Diffuse hillslope spring"
source_type: "source"
kind: Source
priority: V1
status: Planned
---

# WAT-003 — Source de versant diffuse

**Alias anglais** Diffuse hillslope spring · **Type** Source · **Priorité** V1 · [Index](../../../index.md#wat-003)

Plusieurs suintements convergent dans une rigole; animation de films d'eau et collecte sans multiplication artificielle du débit.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Bande humide témoin de 2–5 m, plusieurs petites voies alimentées par un seul total. Différencier flux surfacique et stock. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Délimiter aire de recharge locale et interstices autorisés. Additionner les fractions dans une rigole munie d’un seul port aval. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-135 Dépôt colluvial](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-135-colluvial-deposit/README.md) · [WAT-030 Rigole de ruissellement](../../02-streams/WAT-030-runoff-rill/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Tracer des films sur relief à l’aide de masques et Geometry Nodes. Animer les zones de confluence des filets en vue de dessus fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Masques d’émergence et d’humidité distincts, petit champ d’advection. Faire varier la fraction active et garder le même support. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper les filets proches en bandes à distance en conservant le débit de collecte.

## Contrôles et livrables

Couper une voie et vérifier que le débit global suit le modèle de redistribution et que la rigole collecte sans création de volume.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T10](../../../validation/scenarios.md#t10) · [T34](../../../validation/scenarios.md#t34) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
