---
id: WAT-119
category: 09-water-effects
source_title: "Écume d'impact de chute"
english_alias: "Waterfall impact foam"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-119 — Écume d'impact de chute

**Alias anglais** Waterfall impact foam · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-119)

Émission au contact de l'eau réceptrice, durée et étendue liées à l'énergie du jet.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Domaine d’impact avec section de jet et énergie documentée. Ajuster rayon de naissance, densité et évolution après débord en aval. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer uniquement au contact jet/bassin. Accrochage temporel à l’arrivée de la lame et liaison au champ d’évacuation. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-047 Cascade basse sur seuil](../../04-waterfalls/WAT-047-low-bedrock-waterfall/README.md) · [WAT-062 Bassin de réception de cascade](../../04-waterfalls/WAT-062-waterfall-plunge-pool/README.md) · [WAT-118 Mousse de surface advectée](../WAT-118-advected-surface-foam/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer en coupe le jet qui arrive, plaque d’écume et amas qui s’écartent et se dissipent. Comparer un débit plus faible. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** FX de mousse liée à énergie, advection et atténuation, possiblement compatible Water Decal selon test. Gérer arrivée et sortie par le bassin. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire échantillons de bord lointain, garder emplacement de l’impact et enveloppe d’extinction.

## Contrôles et livrables

Caler déphasage entre impulsion de lame et émission et contrôler le rayon et masse d’effet après retour au calme.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T36](../../../validation/scenarios.md#t36) · [T37](../../../validation/scenarios.md#t37) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
