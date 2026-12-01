---
id: WAT-002
category: 01-sources
source_title: "Résurgence sous bloc"
english_alias: "Boulder seep spring"
source_type: "source"
kind: Source
priority: V1
status: Planned
---

# WAT-002 — Résurgence sous bloc

**Alias anglais** Boulder seep spring · **Type** Source · **Priorité** V1 · [Index](../../../index.md#wat-002)

Eau émergeant sous un rocher réutilisé; filet convergent, zone humide et petite sortie unique.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Bloc réemployé sur un lit de 0,5–1,5 m de large. Régler la hauteur libre sous sa face basse en fonction de la section et du débit de source. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Position d’émergence masquée par le bloc, appui du bloc au terrain, deux filets éventuels convergeant vers un seul port aval. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-086 Bloc de rivière émoussé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-086-rounded-river-boulder/README.md) · [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-014 Ruisseau droit en pente douce](../../02-streams/WAT-014-gentle-gradient-brook/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Régler une coupe asymétrique et animer les filets sous l’arête du bloc. Montrer au ras du lit le mouillage avant et après convergence. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Canal collecteur continu et champ de convergence léger. Le masque humide occupe le bas du bloc. Variantes selon ouverture, avec débit partagé documenté. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver silhouette et zone de sortie. Remplacer les filets secondaires par un film visible à la distance requise.

## Contrôles et livrables

Relever le débit en aval du regroupement et vérifier que l’arche laisse un volume libre à l’eau et au ruisseau.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T25](../../../validation/scenarios.md#t25) · [T26](../../../validation/scenarios.md#t26) · [T34](../../../validation/scenarios.md#t34).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
