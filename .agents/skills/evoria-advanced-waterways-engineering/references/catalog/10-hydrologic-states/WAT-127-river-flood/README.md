---
id: WAT-127
category: 10-hydrologic-states
source_title: "Crue de rivière"
english_alias: "River flood"
source_type: "état"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-127 — Crue de rivière

**Alias anglais** River flood · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-127)

Débit accru, montée du niveau et éventuel débordement suivant terrain; turbidité et mousse ajustées.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Hydrogramme de montée et décrue avec débit de pointe et niveau, et temps représentatif à définir en mètres/secondes. Cartographier emprise de débordement. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Caler fournisseurs météo et bassin, contraintes terrain, cotes de débordement, stockage des plaines et exutoire. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-137 Dépôt de crue à débris](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-137-flood-debris-deposit/README.md) · [WAT-081 Prairie humide inondable](../../06-wetlands/WAT-081-floodable-wet-meadow/README.md) · [WAT-129 Débordement de bassin](../WAT-129-reservoir-overflow-state/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer montée de niveau et zones inondables, puis montrer ride et turbulences à vitesse réelle. Conserver même obstacles. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mettre en œuvre état avec modèle documenté (bilan, propagation si disponible), turbidité et mousse en couches distinctes. Pas de modification durable sans terrain. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Limiter effet sur zones hors cadre, conserver le domaine hydraulique et la décrue.

## Contrôles et livrables

Tracer séquence d’arrivée et d’évacuation, bilan du débit et emprise aux cotes. Relever temps et état de terre mouillée après retrait.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T10](../../../validation/scenarios.md#t10) · [T13](../../../validation/scenarios.md#t13) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
