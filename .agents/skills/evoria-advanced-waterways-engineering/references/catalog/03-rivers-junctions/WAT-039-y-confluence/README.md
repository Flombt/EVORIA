---
id: WAT-039
category: 03-rivers-junctions
source_title: "Confluence en Y"
english_alias: "Y confluence"
source_type: "jonction"
kind: Junction
priority: V1
status: Planned
---

# WAT-039 — Confluence en Y

**Alias anglais** Y confluence · **Type** Junction · **Priorité** V1 · [Index](../../../index.md#wat-039)

Deux entrées vers une sortie, tangentes compatibles et mélange de flux, débit sortant calculé.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas Q1=0,04 m³/s et Q2=0,08 m³/s, sortie Q=0,12 m³/s hors stockage, angle d’arrivée documenté. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Deux entrées et une sortie. Donner les trois tangentes et la zone de mélange sans double surface. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-031 Rivière droite à courant modéré](../WAT-031-moderate-straight-river/README.md) · [WAT-036 Transition large vers étroit](../WAT-036-wide-to-narrow-transition/README.md) · [WAT-124 Front de mélange de turbidité](../../09-water-effects/WAT-124-turbidity-mixing-front/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Faire partir des traceurs de deux couleurs, suivre la réunion des flux et mesurer la largeur de la zone de mélange. Montrer en section le niveau cohérent. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface raccordée commune, advection et dispersion d’un traceur si besoin. Variantes de ratio de débits dans le domaine validé. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver le Y et le raccord de champs, réduire l’échantillonnage de la séparation visible.

## Contrôles et livrables

Mesurer les trois flux, l’axe du courant résultant et l’absence de traversée irréaliste à la confluence.

Dans le `.blend`, prévoir profil de partage ou de mélange avec ports internes et externes, versions et régime limite. Vérifier flux signés et observation de la jonction dans la vue 3D selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T06](../../../validation/scenarios.md#t06) · [T17](../../../validation/scenarios.md#t17) · [T19](../../../validation/scenarios.md#t19) · [T28](../../../validation/scenarios.md#t28).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
