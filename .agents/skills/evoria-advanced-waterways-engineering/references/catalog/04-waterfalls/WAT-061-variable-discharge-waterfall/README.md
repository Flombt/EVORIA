---
id: WAT-061
category: 04-waterfalls
source_title: "Cascade à débit variable"
english_alias: "Variable discharge waterfall"
source_type: "état/chute"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-061 — Cascade à débit variable

**Alias anglais** Variable discharge waterfall · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-061)

Profil étiage/normal/crue modifiant épaisseur, couverture et énergie d'impact par recalcul de la lame et de l’impact.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Trois profils d’essai bas, nominal et haut sur un gabarit fixe. Mesurer Q, couverture de lèvre et énergie `ρgQΔz` indicative. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Appliquer au module de chute compatible et suspendre l’état si emprise du pied ou limites aval dépassées. Même solide pour les trois régimes. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-047 Cascade basse sur seuil](../WAT-047-low-bedrock-waterfall/README.md) · [WAT-048 Cascade de 2 à 4 m](../WAT-048-two-to-four-metre-waterfall/README.md) · [WAT-126 Débit normal de référence](../../10-hydrologic-states/WAT-126-baseline-discharge/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer la transition de débit puis observer un extrait stable par régime. Montrer les bandes sèches à étiage et le pied qui s’élargit. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Paramétrer largeur active, épaisseur, énergie d’impact, mousse, niveau et turbulence. Documenter transitions entre caches éventuels. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver l’ordre des régimes à tous les LOD. Appliquer interpolation aux paramètres d’émission pour éviter un saut.

## Contrôles et livrables

Tracer Q et largeur mouillée par temps. Vérifier que la hauteur géométrique reste fixe et que l’arrivée au pied garde le délai qui correspond à la lame.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T11](../../../validation/scenarios.md#t11) · [T24](../../../validation/scenarios.md#t24) · [T36](../../../validation/scenarios.md#t36) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
