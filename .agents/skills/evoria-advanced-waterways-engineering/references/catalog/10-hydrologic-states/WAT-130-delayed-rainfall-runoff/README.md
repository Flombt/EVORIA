---
id: WAT-130
category: 10-hydrologic-states
source_title: "Ruissellement après pluie"
english_alias: "Delayed rainfall runoff"
source_type: "état"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-130 — Ruissellement après pluie

**Alias anglais** Delayed rainfall runoff · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-130)

Apports de pluie efficaces selon surface et infiltration, retard et évacuation vers chenaux.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas calculé de 10 mm/h sur 500 m² et 0,3 efficace, soit environ 0,000417 m³/s si quasi-stationnaire; profiler temps de réponse séparément. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Brancher intensité météo, aire, infiltration, stock temporaire et volume qui rejoint chaque chenal. L’attribution d’une aire reste unique. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-030 Rigole de ruissellement](../../02-streams/WAT-030-runoff-rill/README.md) · [WAT-090 Zone de drainage de sous-bois](../../06-wetlands/WAT-090-forest-floor-drainage-area/README.md) · [WAT-115 Ondulations concentriques de pluie](../../09-water-effects/WAT-115-concentric-rain-ripples/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Comparer gouttes immédiates et flux retardé, observer une mise en eau lente et mesurer le débit à la sortie d’un drain d’essai. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Courbe de réponse normalisée et transport de stock, état visuel d’impacts indépendant. Enregistrer forçages et update. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Agrégats par bassin au loin, garder priorités de sources et cours structurants.

## Contrôles et livrables

Mesurer délai et bilan sur plusieurs durées. Supprimer l’impact visuel et vérifier que le débit garde la même réponse.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T10](../../../validation/scenarios.md#t10) · [T12](../../../validation/scenarios.md#t12) · [T47](../../../validation/scenarios.md#t47) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
