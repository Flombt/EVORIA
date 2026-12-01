---
id: WAT-120
category: 09-water-effects
source_title: "Bulles submergées"
english_alias: "Submerged bubbles"
source_type: "effet"
kind: Effect
priority: V2
status: Planned
---

# WAT-120 — Bulles submergées

**Alias anglais** Submerged bubbles · **Type** Effect · **Priorité** V2 · [Index](../../../index.md#wat-120)

Trajectoires ascendantes sous impact, tailles et dissolution simplifiées; réfraction et profondeur.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de jet et profondeur. Définir une plage de tailles, vitesse ascendante, advection et durée de disparition documentées. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Émettre sous l’impact. Arrêter à la surface ou après disparition selon modèle, avec domaine borné et lié au bassin. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-006 Source bouillonnante non thermale](../../01-sources/WAT-006-nonthermal-upwelling-spring/README.md) · [WAT-062 Bassin de réception de cascade](../../04-waterfalls/WAT-062-waterfall-plunge-pool/README.md) · [WAT-119 Écume d'impact de chute](../WAT-119-waterfall-impact-foam/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer des bulles qui remontent et sont déplacées par courant. Observer sous l’eau et le passage visible vers la surface. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** VFX graphique avec profondeur, réfraction/occlusion testées et profils de taille. Bulle immergée distincte de l’écume de surface. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire bulles fines et réserver effets de transparence coûteux aux vues immersives accélérées par pooling.

## Contrôles et livrables

Vérifier ancrage sous la surface, trajectoires observables et disparition cohérente au franchissement de l’interface.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T36](../../../validation/scenarios.md#t36) · [T37](../../../validation/scenarios.md#t37) · [T46](../../../validation/scenarios.md#t46) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
