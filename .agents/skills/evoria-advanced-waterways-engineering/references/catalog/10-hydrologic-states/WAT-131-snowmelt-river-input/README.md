---
id: WAT-131
category: 10-hydrologic-states
source_title: "Fonte de neige alimentant rivière"
english_alias: "Snowmelt river input"
source_type: "état"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-131 — Fonte de neige alimentant rivière

**Alias anglais** Snowmelt river input · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-131)

Apport fourni par météo/fluide thermique, délai et variation de débit; pas de double comptage.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Profil illustratif avec stock neige en équivalent d’eau, séries de température et durée de fonte. Exprimer débits m³/s et unités de flux. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Consommer fonte du propriétaire météo/thermique, stock et routage de bassin. Aucun deuxième asservissement des précipitations. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-125 Étiage](../WAT-125-seasonal-low-flow/README.md) · [WAT-127 Crue de rivière](../WAT-127-river-flood/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Repérer la fonte avec son échelle de temps distincte puis lire à vitesse réelle le ruisseau qui reçoit les apports retardés. Montrer l’évolution de neige via masque partagé. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Transférer une seule fois le volume d’équivalent eau et appliquer les variations cohérentes d’eau et de berge au module hôte. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Calculs lents par bassin, garder interpolation à la fonte et débits de sortie étalonnés.

## Contrôles et livrables

Contrôler volumes avant/après, retards par station et aucun apport supérieur au stock disponible si autres apports absents.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T10](../../../validation/scenarios.md#t10) · [T11](../../../validation/scenarios.md#t11) · [T15](../../../validation/scenarios.md#t15) · [T51](../../../validation/scenarios.md#t51).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
