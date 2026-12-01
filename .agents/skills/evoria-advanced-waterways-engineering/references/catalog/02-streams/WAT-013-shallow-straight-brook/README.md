---
id: WAT-013
category: 02-streams
source_title: "Ruisseau droit peu profond"
english_alias: "Shallow straight brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-013 — Ruisseau droit peu profond

**Alias anglais** Shallow straight brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-013)

Lit irrégulier, eau claire sur galets, courant stable; ports amont/aval de même classe et profondeur variable.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de 4–8 m. Dans une coupe témoin rectangulaire de 0,6 m × 0,15 m, Q=0,045 m³/s donne 0,5 m/s. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ports amont et aval de même classe. Imposer sections compatibles avec un lit de galets profilé et un niveau mesuré sur plusieurs coupes. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-077 Petit galet siliceux](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-014 Ruisseau droit en pente douce](../WAT-014-gentle-gradient-brook/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Extruder la surface le long d’une spline droite. Faire suivre des traceurs à deux distances du bord et observer le fond proche à point de vue fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface native ou mesh continu selon mesures, absorption claire et détails mobiles. Les marges plus lentes utilisent un champ distinct. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver profil et vitesse, réduire traceurs et normales à moyenne distance.

## Contrôles et livrables

Vérifier T02 sur la coupe témoin, trajectoires vers aval et continuité entre deux copies.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T02](../../../validation/scenarios.md#t02) · [T17](../../../validation/scenarios.md#t17) · [T34](../../../validation/scenarios.md#t34) · [T43](../../../validation/scenarios.md#t43).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
