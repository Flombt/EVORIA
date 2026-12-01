---
id: WAT-021
category: 02-streams
source_title: "Ruisseau à lit rocheux"
english_alias: "Bedrock brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-021 — Ruisseau à lit rocheux

**Alias anglais** Bedrock brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-021)

Eau épousant irrégularités du socle, chenaux secondaires courts et remous aux obstacles.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Tronçon témoin 4–8 m avec petits sillons et léger étranglement. Relever section minimale et hauteur des reliefs du socle. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Port unique par extrémité. Circulations secondaires débouchent dans le chenal et restent distinctes des sorties réseau. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-098 Fond rocheux fissuré](../../07-banks-beds/WAT-098-fractured-bedrock-bed/README.md) · [WAT-116 Remous derrière obstacle](../../09-water-effects/WAT-116-obstacle-eddy/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Lier une dalle fissurée autorisée et animer un champ dans les sillons. Observer en vue haute les détours et remous aux ruptures de relief. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh orienté ou géométrie custom suivant version. Masques de film et seuils d’écume localisés, matériau de roc indépendant. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier la collision au socle et garder la silhouette à proximité du courant.

## Contrôles et livrables

Vérifier en section que l’eau reste au-dessus du volume solide, suit le sillon et conserve le débit au port.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T04](../../../validation/scenarios.md#t04) · [T26](../../../validation/scenarios.md#t26) · [T34](../../../validation/scenarios.md#t34) · [T43](../../../validation/scenarios.md#t43).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
