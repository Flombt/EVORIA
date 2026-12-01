---
id: WAT-143
category: 11-tides-estuaries
source_title: "Cycle vives-eaux/mortes-eaux"
english_alias: "Spring neap tide cycle"
source_type: "profil"
kind: TidalProfile
priority: Futur
status: Planned
---

# WAT-143 — Cycle vives-eaux/mortes-eaux

**Alias anglais** Spring neap tide cycle · **Type** TidalProfile · **Priorité** Futur · [Index](../../../index.md#wat-143)

Variation d'amplitude à partir des composantes astronomiques locales, pas un effet quotidien identique.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Profil à partir d’au moins deux composantes locales ou cas illustratif M₂ et S₂, avec amplitudes, phases et datum. Définir fenêtre de test de plusieurs jours. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Publier niveau régional au modèle côtier. Source d’horloge astronomique unique et phase référencée. Aucune marée marine sur un bassin de forêt intérieur. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-135 Estran sableux à marée basse](../WAT-135-sandy-tidal-flat-at-low-tide/README.md) · [WAT-136 Estran sableux à marée haute](../WAT-136-sandy-tidal-flat-at-high-tide/README.md) · [WAT-139 Chenaux de marée](../WAT-139-reversing-tidal-channel/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Présenter la courbe accélérée et les mêmes rives à pleine/basse mer, puis montrer une rive à vitesse réelle avec ses vagues indépendantes. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Données paramétriques et interface vers profils d’estran et chenaux. Garder l’horloge physique locale et la composante météo séparées. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Calcul de cote à cadence adaptée, indépendamment de la distance. Interpoler les effets en rendu.

## Contrôles et livrables

Comparer amplitudes et déphasages à une station ou au scénario synthétique calibré. Vérifier deux amplitudes de pleine mer distinctes.

Dans le `.blend`, prévoir profil régional, datum et éléments de modulation, avec démo animée sur support partagé. Vérifier courbe astronomique et vérification de cote/reflux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T15](../../../validation/scenarios.md#t15) · [T16](../../../validation/scenarios.md#t16) · [T52](../../../validation/scenarios.md#t52) · [T54](../../../validation/scenarios.md#t54).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
