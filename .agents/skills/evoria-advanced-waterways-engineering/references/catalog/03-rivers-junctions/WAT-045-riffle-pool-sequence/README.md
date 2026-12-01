---
id: WAT-045
category: 03-rivers-junctions
source_title: "Radier et mouille alternés"
english_alias: "Riffle pool sequence"
source_type: "segment"
kind: Reach
priority: V2
status: Planned
---

# WAT-045 — Radier et mouille alternés

**Alias anglais** Riffle pool sequence · **Type** Reach · **Priorité** V2 · [Index](../../../index.md#wat-045)

Alternance peu profond turbulent puis plus profond lent; transitions de lit sans rupture visuelle.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Deux ou trois unités radier/mouille sur 8–20 m en essai. Donner les sections et vitesses au point peu profond et au point profond. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Continuité de lit et niveau en amont et aval. Reprendre dépôt de radier et fond de mouille depuis familles autorisées. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-027 Ruisseau à seuil de galets](../../02-streams/WAT-027-pebble-sill-brook/README.md) · [WAT-032 Rivière lente profonde](../WAT-032-deep-slow-river/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un traceur qui accélère sur la faible section et ralentit dans la mouille. Comparer niveaux et substrats en même cadre. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ de vitesse à partir de la coupe et de l’état. Faire varier transparence par profondeur, sans couper les motifs à la frontière. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper les ondes et localiser l’écume aux radiers visibles de près.

## Contrôles et livrables

Traverser toute la séquence en déplaçant lentement le point de vue et vérifier chronologie, Q et transition optique entre les unités.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T05](../../../validation/scenarios.md#t05) · [T20](../../../validation/scenarios.md#t20) · [T34](../../../validation/scenarios.md#t34) · [T44](../../../validation/scenarios.md#t44).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
