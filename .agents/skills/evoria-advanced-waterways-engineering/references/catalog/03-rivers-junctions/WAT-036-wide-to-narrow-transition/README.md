---
id: WAT-036
category: 03-rivers-junctions
source_title: "Transition large vers étroit"
english_alias: "Wide to narrow transition"
source_type: "transition"
kind: Transition
priority: V1
status: Planned
---

# WAT-036 — Transition large vers étroit

**Alias anglais** Wide to narrow transition · **Type** Transition · **Priorité** V1 · [Index](../../../index.md#wat-036)

Concentration du courant, contrôles de section et niveau amont; ne pas accélérer sans bilan.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de travail A de 0,24 à 0,16 m². Calculer v par Q et vérifier seuil de régime et effet aval avant choix de cotes. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ports de largeurs différentes. Conserver assez de profondeur et de longueur à la contraction. Publier restriction et perte de charge. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-031 Rivière droite à courant modéré](../WAT-031-moderate-straight-river/README.md) · [WAT-039 Confluence en Y](../WAT-039-y-confluence/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer la convergence et comparer deux valeurs de débit sur géométrie stable. Montrer l’amont et le passage étroit en coupe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Advection guidée vers le centre et contrôles de niveau. Réduire le débit ou revoir le profil si la capacité est insuffisante. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder l’étranglement et le flux lors du changement de détail de la surface.

## Contrôles et livrables

Relever vitesse, Fr, niveau amont et aval. Un profil de test incompatible doit être refusé avec mesures.

Dans le `.blend`, prévoir deux profils ou classes d’extrémité et méthode de raccord contrôlée. Vérifier mesures des deux extrémités et absence de couture selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T05](../../../validation/scenarios.md#t05) · [T19](../../../validation/scenarios.md#t19) · [T22](../../../validation/scenarios.md#t22).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
