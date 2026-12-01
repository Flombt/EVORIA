---
id: WAT-030
category: 02-streams
source_title: "Rigole de ruissellement"
english_alias: "Runoff rill"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-030 — Rigole de ruissellement

**Alias anglais** Runoff rill · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-030)

Faible largeur, film d'eau et petits filets suivant microrelief; activation par état de pluie partagé.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Réseau de rigoles de 2–15 cm de large comme coupon. Convertir pluie efficace et aire contributive en petit débit de collecte. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Microrelief du terrain, état pluie partagé, sortie vers un chenal ou infiltration enregistrée. Ajouter un port uniquement si passage connecté. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-085 Petite flaque forestière](../../06-wetlands/WAT-085-small-forest-puddle/README.md) · [WAT-087 Nappe d'eau sur dalle rocheuse](../../06-wetlands/WAT-087-rock-sheet-runoff/README.md) · [WAT-130 Ruissellement après pluie](../../10-hydrologic-states/WAT-130-delayed-rainfall-runoff/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer l’activation des petits filets conditionnée par itinéraire et relief. Inspecter en vue rapprochée avec repère de pente. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Film local et rugosité dynamique. Présentation accélérée pour la montée puis quelques secondes réelles de filets. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Fusionner petits filets en masque visuel à distance. Garder flux agrégé dans le réseau.

## Contrôles et livrables

Tracer le délai après ajout de pluie et comparer eau reçue par la rigole, infiltration et sortie.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T10](../../../validation/scenarios.md#t10) · [T12](../../../validation/scenarios.md#t12) · [T34](../../../validation/scenarios.md#t34) · [T47](../../../validation/scenarios.md#t47).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
