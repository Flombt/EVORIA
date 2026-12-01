---
id: WAT-014
category: 02-streams
source_title: "Ruisseau droit en pente douce"
english_alias: "Gentle gradient brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-014 — Ruisseau droit en pente douce

**Alias anglais** Gentle gradient brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-014)

Profil longitudinal descendant continu, rides advectées et accélération plausible; largeur et pente bornées.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas d’essai de 6 m, dénivelé 0,12 m, largeur 0,6 m et h=0,20 m. Q=0,12 m³/s donne v=1 m/s pour une coupe simplifiée. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Amont au datum local, aval à −0,12 m. Les ports de gabarit doux exposent longueur, pente et section avant adaptation. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-013 Ruisseau droit peu profond](../WAT-013-shallow-straight-brook/README.md) · [WAT-037 Transition faible vers forte pente](../../03-rivers-junctions/WAT-037-mild-to-steep-grade-transition/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Extruder une surface continue inclinée. Animer les traceurs par distance réelle le long de la pente, avec zones de vitesse si le modèle le justifie. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Comparer géométrie native Custom avec une surface de mesh sur spline. Conserver paramètres de débit et de rendu dissociés et recalculer la section après variation. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder le raccord et les vitesses de traceur avec une surface à moindre tessellation.

## Contrôles et livrables

Mesurer niveaux amont/aval, angle, Q et v. Inspecter le profil latéral entre deux tronçons à 30, 60 et 120 FPS.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T04](../../../validation/scenarios.md#t04) · [T14](../../../validation/scenarios.md#t14) · [T20](../../../validation/scenarios.md#t20) · [T24](../../../validation/scenarios.md#t24).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
