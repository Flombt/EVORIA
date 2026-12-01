---
id: WAT-138
category: 11-tides-estuaries
source_title: "Mare de marée isolée"
english_alias: "Isolated tide pool"
source_type: "plan d'eau"
kind: Reservoir
priority: Futur
status: Planned
---

# WAT-138 — Mare de marée isolée

**Alias anglais** Isolated tide pool · **Type** Reservoir · **Priorité** Futur · [Index](../../../index.md#wat-138)

Cuvette résiduelle coupée de la mer à basse mer, échange lors du recouvrement; niveau indépendant temporaire.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cuvette de 0,5–3 m au banc. Mesurer seuil de connexion marin, profondeur résiduelle et pertes pendant isolement. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Port d’échange lorsque le seuil est recouvert. Appliquer bilan local entre deux connexions. Garder le niveau indépendant tant que la mare est isolée. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-137 Estran rocheux](../WAT-137-rocky-intertidal-shore/README.md) · [WAT-139 Chenaux de marée](../WAT-139-reversing-tidal-channel/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer recouvrement et retrait, puis observer en temps réel les micro-ondes de la mare isolée. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface du pool et réservoir temporaire. Au recouvrement, partager la frontière sans superposition, tenir compte du mélange éventuel. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier petites rides isolées à distance, garder cote et contour corrects à la renverse.

## Contrôles et livrables

Relever niveaux mer/mare pendant tout un cycle, prouver isolation et renouvellement des volumes et validité des requêtes.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T09](../../../validation/scenarios.md#t09) · [T52](../../../validation/scenarios.md#t52) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
