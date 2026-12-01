---
id: WAT-038
category: 03-rivers-junctions
source_title: "Transition pente vers plat"
english_alias: "Steep to flat grade transition"
source_type: "transition"
kind: Transition
priority: V1
status: Planned
---

# WAT-038 — Transition pente vers plat

**Alias anglais** Steep to flat grade transition · **Type** Transition · **Priorité** V1 · [Index](../../../index.md#wat-038)

Décélération ou changement de régime selon profondeur; préparer l'arrivée dans bassin ou tronçon lent.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de 3–12 m avec aval lent. Tester le cas subcritique et le cas avec saut hydraulique seulement si profondeur aval compatible. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Fixer cote aval et courbe de fond. Prévoir une zone de dissipation si le bilan et le régime l’exigent. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-037 Transition faible vers forte pente](../WAT-037-mild-to-steep-grade-transition/README.md) · [WAT-062 Bassin de réception de cascade](../../04-waterfalls/WAT-062-waterfall-plunge-pool/README.md) · [WAT-117 Vague stationnaire de rapide](../../09-water-effects/WAT-117-stationary-rapid-wave/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer décélération ou ressaut dans deux variantes distinctes. Observer la différence entre un plan fixe et des traceurs transportés. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Raccord de pente et champ interpolé. En cas de ressaut, effet stationnaire local, dissipation et mousse au lieu physique. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Faire décroître écume et détail des ondes en gardant la zone de ralentissement.

## Contrôles et livrables

Comparer Fr et niveaux des deux côtés. Vérifier que la transition explique l’événement observé et garde le port suivant.

Dans le `.blend`, prévoir deux profils ou classes d’extrémité et méthode de raccord contrôlée. Vérifier mesures des deux extrémités et absence de couture selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T20](../../../validation/scenarios.md#t20) · [T36](../../../validation/scenarios.md#t36) · [T37](../../../validation/scenarios.md#t37) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
