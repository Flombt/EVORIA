---
id: WAT-126
category: 10-hydrologic-states
source_title: "Débit normal de référence"
english_alias: "Baseline discharge"
source_type: "état"
kind: StateProfile
priority: V1
status: Planned
---

# WAT-126 — Débit normal de référence

**Alias anglais** Baseline discharge · **Type** StateProfile · **Priorité** V1 · [Index](../../../index.md#wat-126)

Profil calibré par section, niveau et vitesse stables; animation de base reproductible.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Définir un cas stable de référence Q, A et v par type. Par exemple 0,12 m³/s, 0,12 m² et 1 m/s pour WAT-014 en banc. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Appliquer l’état à un gabarit approuvé et fixer conditions aux limites, variant et seed. Renseigner les deux ports sans duplications. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-014 Ruisseau droit en pente douce](../../02-streams/WAT-014-gentle-gradient-brook/README.md) · [WAT-031 Rivière droite à courant modéré](../../03-rivers-junctions/WAT-031-moderate-straight-river/README.md) · [WAT-125 Étiage](../WAT-125-seasonal-low-flow/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Observer quelques secondes après stabilisation avec traceurs d’échelle, puis un second essai avec même configuration. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil d’état numérique, cadence physique fixe et phase documentée. Réutiliser même matériaux, hôte et optique. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder débit de référence et position de la cote à travers changement de graphisme.

## Contrôles et livrables

Vérifier Q à plusieurs coupes, répétabilité des niveaux et des traces à 30/60/120 FPS.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T02](../../../validation/scenarios.md#t02) · [T03](../../../validation/scenarios.md#t03) · [T14](../../../validation/scenarios.md#t14) · [T16](../../../validation/scenarios.md#t16).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
