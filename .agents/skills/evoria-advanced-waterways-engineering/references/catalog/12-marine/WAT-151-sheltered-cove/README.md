---
id: WAT-151
category: 12-marine
source_title: "Crique abritée"
english_alias: "Sheltered cove"
source_type: "plan d'eau"
kind: MarineSurface
priority: Futur
status: Planned
---

# WAT-151 — Crique abritée

**Alias anglais** Sheltered cove · **Type** MarineSurface · **Priorité** Futur · [Index](../../../index.md#wat-151)

Réduction des vagues par exposition et relief, échanges avec mer, eau calme près du bord.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Crique témoin derrière un cap, comparer deux axes de houle et le fetch intérieur. Relever niveau et profondeur de bouche. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Bouche connectée au profil marin, limites de côte distinctes. Le courant d’échange et l’exposition suivent leur géométrie. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-141 Lagune littorale](../../11-tides-estuaries/WAT-141-coastal-lagoon/README.md) · [WAT-145 Mer côtière calme](../WAT-145-calm-coastal-sea/README.md) · [WAT-147 Houle de longue période](../WAT-147-long-period-swell/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer houle autour du cap et montrer la différence de rugosité à l’intérieur, observer près du bord et de dessus. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Masques spatiaux de vagues et d’optique suivant abri, même cote de référence lorsque connectée. Décliner l’exposition selon direction. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder silhouette du cap et de la zone abritée, limiter les détails de reflets au large.

## Contrôles et livrables

Comparer amplitudes et directions intérieure/extérieur pour deux vents. Vérifier continuité au port et repli de réflexion stable.

Dans le `.blend`, prévoir surface animée, contraintes de côte/horizon et profil de houle, de profondeur et de rendu. Vérifier vues au ras de la surface et au large, mesures de phase et de cote selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T32](../../../validation/scenarios.md#t32) · [T45](../../../validation/scenarios.md#t45) · [T47](../../../validation/scenarios.md#t47) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [USACE, vagues](../../../sources.md#waves) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
