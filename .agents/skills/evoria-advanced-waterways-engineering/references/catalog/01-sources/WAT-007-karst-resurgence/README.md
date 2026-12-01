---
id: WAT-007
category: 01-sources
source_title: "Résurgence karstique"
english_alias: "Karst resurgence"
source_type: "source"
kind: Source
priority: Futur
status: Planned
---

# WAT-007 — Résurgence karstique

**Alias anglais** Karst resurgence · **Type** Source · **Priorité** Futur · [Index](../../../index.md#wat-007)

Sortie d'un réseau souterrain dans un contexte calcaire compatible; débit variable, grotte et conduit réutilisés.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Ouverture et gabarit à relever en milieu carbonaté. Tester conduit de l’ordre du mètre et débit lent puis haut, en documentant le stock souterrain. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Connexion au conduit réemployé et sortie gravitaire. Associer fractures, lithologie et débits à une observation de bassin karstique. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-144 Fissure de résurgence](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-144-spring-emergence-fissure/README.md) · [WAT-031 Rivière droite à courant modéré](../../03-rivers-junctions/WAT-031-moderate-straight-river/README.md) · [WAT-127 Crue de rivière](../../10-hydrologic-states/WAT-127-river-flood/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Construire une vue en coupe du conduit témoin puis montrer l’émergence volumique à deux niveaux. Tester une petite simulation à la bouche. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ de sortie local couplé à un profil hydrographique retardé et un milieu clair ou trouble selon observations. Atelier distinct de la vallée V1. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver la silhouette, regrouper jets et vibrations de sortie à distance.

## Contrôles et livrables

Contrôler le cycle hydrographique et vérifier que la sortie devient plus ou moins noyée en restant dans l’emprise de roche.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T10](../../../validation/scenarios.md#t10) · [T26](../../../validation/scenarios.md#t26) · [T44](../../../validation/scenarios.md#t44).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
