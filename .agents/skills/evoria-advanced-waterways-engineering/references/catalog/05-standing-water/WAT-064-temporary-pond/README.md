---
id: WAT-064
category: 05-standing-water
source_title: "Mare temporaire"
english_alias: "Temporary pond"
source_type: "état/plan d'eau"
kind: Reservoir
priority: V2
status: Planned
---

# WAT-064 — Mare temporaire

**Alias anglais** Temporary pond · **Type** Reservoir · **Priorité** V2 · [Index](../../../index.md#wat-064)

Remplissage et évaporation graduels, bord humide persistant, végétation appropriée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Mare témoin à trois niveaux depuis fond sec. Caler `V(η)`, pluie, pertes et durée de séchage avec unités et scénario. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Garder la dépression et sa végétation. L’arrivée et l’exutoire dépendent du relief, le bassin peut être fermé avec bilan documenté. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-132 Vase organique](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-132-organic-mud/README.md) · [WAT-063 Mare forestière peu profonde](../WAT-063-shallow-forest-pond/README.md) · [WAT-134 Assèchement progressif](../../10-hydrologic-states/WAT-134-progressive-dry-down/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer remplissage et retrait en accéléré. Montrer les impacts à vitesse réelle et une bande humide juste après retrait. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil de cote, état de fond humide et permissions de requête par seuil d’eau. Les rides suivent la petite emprise. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire précision de rive loin de la vue. Garder montée, drainage et séchage perceptibles.

## Contrôles et livrables

Tracer cote, V et pertes. Sous seuil, afficher validité eau absente et support humide observable.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T12](../../../validation/scenarios.md#t12) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
