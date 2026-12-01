---
id: WAT-118
category: 09-water-effects
source_title: "Mousse de surface advectée"
english_alias: "Advected surface foam"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-118 — Mousse de surface advectée

**Alias anglais** Advected surface foam · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-118)

Formation par agitation et transport par champ de vitesse, dissipation et amas fragmentés.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Déclarer seuil d’agitation, source de mousse, vitesse, durée de vie et pente d’extinction. Tester un état après coupure de la source. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer aux zones de génération, champ de vitesse continu, bord de dissipation et conditions d’entrée/sortie de mousse. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-044 Rapides sur blocs](../../03-rivers-junctions/WAT-044-boulder-rapids/README.md) · [WAT-116 Remous derrière obstacle](../WAT-116-obstacle-eddy/README.md) · [WAT-119 Écume d'impact de chute](../WAT-119-waterfall-impact-foam/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer émission, advection et rupture d’amas, puis l’arrêt. à point de vue fixe suivre un amas avant et après un raccord. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ ou masques temporels avec recollement aux ports et bornes de densité. L’écume répond à l’éclairage au travers de son propre matériau. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper les amas visuellement sans perdre vitesse ni concentration globale. Diminuer simulation lorsque hors écran si possible.

## Contrôles et livrables

Relever traceur et densité en fonction du temps, vérifier décroissance après coupure et continuité au changement de tronçon.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T32](../../../validation/scenarios.md#t32) · [T37](../../../validation/scenarios.md#t37) · [T38](../../../validation/scenarios.md#t38) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
