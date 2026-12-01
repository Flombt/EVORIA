---
id: WAT-117
category: 09-water-effects
source_title: "Vague stationnaire de rapide"
english_alias: "Stationary rapid wave"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-117 — Vague stationnaire de rapide

**Alias anglais** Stationary rapid wave · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-117)

Onde fixée au relief avec eau qui la traverse; motif et particules animés séparément.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Profil de seuil avec Fr amont et aval documentés. Mesurer emplacement, hauteur et oscillation de crête par rapport au relief. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer la crête au support, donner une zone de front avec courants traversants. L’onde reste une partie locale du module de rapide. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-027 Ruisseau à seuil de galets](../../02-streams/WAT-027-pebble-sill-brook/README.md) · [WAT-044 Rapides sur blocs](../../03-rivers-junctions/WAT-044-boulder-rapids/README.md) · [WAT-118 Mousse de surface advectée](../WAT-118-advected-surface-foam/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer la crête à faible oscillation et des traceurs la traversant. Observer à vitesse réelle en profil, seuil visible. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Déplacement local guidé et champ distinct, écume et rides sensibles au niveau. Ne pas faire advecter l’ensemble de la forme. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder position et hauteur moyenne à distance, réduire fine mousse et bruit de crête.

## Contrôles et livrables

Calculer déplacement de la crête et des traceurs au même temps et vérifier leur distinction. Comparer variante hors domaine/refus.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T20](../../../validation/scenarios.md#t20) · [T34](../../../validation/scenarios.md#t34) · [T36](../../../validation/scenarios.md#t36) · [T37](../../../validation/scenarios.md#t37).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
