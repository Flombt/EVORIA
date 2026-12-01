---
id: WAT-028
category: 02-streams
source_title: "Ruisseau temporaire"
english_alias: "Ephemeral brook"
source_type: "segment/état"
kind: Reach
priority: V2
status: Planned
---

# WAT-028 — Ruisseau temporaire

**Alias anglais** Ephemeral brook · **Type** Reach · **Priorité** V2 · [Index](../../../index.md#wat-028)

Lit identifiable à sec, mise en eau graduelle lors des apports; états humides conservant le support.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Petit lit d’essai sec puis alimenté par un hydrogramme. Mesurer volume initial nul, seuil de mouillage et temps de retrait. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Même lit et ports marqués pour les états sec, en cours de remplissage et mouillé. Propager les données du bassin. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-008 Source intermittente](../../01-sources/WAT-008-intermittent-spring/README.md) · [WAT-030 Rigole de ruissellement](../WAT-030-runoff-rill/README.md) · [WAT-134 Assèchement progressif](../../10-hydrologic-states/WAT-134-progressive-dry-down/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer front progressif, puis courant réel lorsque le lit est plein. Montrer les taches de mouillage après la vidange. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil d’état et surface conditionnelle sur le même support. Interpoler masque de mouillage et gérer le cas sans eau libre. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire détail pendant les phases sèches sans perdre le tracé du lit.

## Contrôles et livrables

En vue haute, relever temps d’arrivée par section et conserver le bilan lorsque plusieurs cellules se vident.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T10](../../../validation/scenarios.md#t10) · [T12](../../../validation/scenarios.md#t12) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
