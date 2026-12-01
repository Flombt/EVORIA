---
id: WAT-011
category: 01-sources
source_title: "Source de talus sableux"
english_alias: "Sandy bank seep"
source_type: "source"
kind: Source
priority: V2
status: Planned
---

# WAT-011 — Source de talus sableux

**Alias anglais** Sandy bank seep · **Type** Source · **Priorité** V2 · [Index](../../../index.md#wat-011)

Front de suintement diffus, dépôt et chenal de drainage; stabilité du talus dépendant du profil géologique.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Front de suintement de 0,3–1,5 m pour un banc paramétrique. Mesurer largeur mouillée, collecte diffuse et inclinaison stable documentée. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Couche sableuse avec appui, apport par porosité représenté et petit port aval de collecte. Liens vers le dépôt et l’évolution autorisée. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-129 Sable grossier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-129-coarse-sand/README.md) · [GEO-130 Sable fin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-130-fine-sand/README.md) · [WAT-019 Ruisseau à lit sableux](../../02-streams/WAT-019-sand-bed-brook/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer front humide et plusieurs filets peu marqués qui rejoignent une petite rigole. Variable de perméabilité apparente dans une démo séparée. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Masque de saturation progressif et champ de faible vitesse. La turbidité du flux est indépendante du matériau sableux. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire le nombre de filets et garder la bande humide. Utiliser un profil statique de stabilité sans simulation de grains si non demandée.

## Contrôles et livrables

Mesurer le gradient, tracer débits du front et du drain, vérifier que le sable ne flotte pas au-dessus de l’eau.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T10](../../../validation/scenarios.md#t10) · [T25](../../../validation/scenarios.md#t25) · [T44](../../../validation/scenarios.md#t44).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
