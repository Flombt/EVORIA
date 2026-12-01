---
id: WAT-116
category: 09-water-effects
source_title: "Remous derrière obstacle"
english_alias: "Obstacle eddy"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-116 — Remous derrière obstacle

**Alias anglais** Obstacle eddy · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-116)

Zone de recirculation locale, trajectoires de mousse cohérentes; pas de rotation de toute la rivière.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Domaine d’essai centré sur un obstacle de 0,3–1 m et quelques longueurs en aval. Mesurer durée d’échange et rayon de recirculation. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Axe de passage, volume solide et champ principal. Le remous s’insère derrière l’obstacle et se mélange au flux à sa limite. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-086 Bloc de rivière émoussé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-086-rounded-river-boulder/README.md) · [WAT-026 Ruisseau entre blocs](../../02-streams/WAT-026-brook-between-boulders/README.md) · [WAT-089 Poche de stagnation derrière obstacle](../../06-wetlands/WAT-089-obstacle-slackwater-pocket/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer des traceurs guidés par champ local ou solveur mutualisé, puis comparer en plan haut sans obstacle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ local désactivable et VFX parcimonieux. Gérer transition et absence de pénétration au niveau de test. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Retirer éléments fins hors champ et garder une zone d’agitation limitée au sillage.

## Contrôles et livrables

Tracer trajectoires dans une et plusieurs rotations, confirmer échange et direction dominante hors poche.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T26](../../../validation/scenarios.md#t26) · [T34](../../../validation/scenarios.md#t34) · [T37](../../../validation/scenarios.md#t37) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
