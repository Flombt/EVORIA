---
id: WAT-113
category: 09-water-effects
source_title: "Rides capillaires de surface"
english_alias: "Capillary surface ripples"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-113 — Rides capillaires de surface

**Alias anglais** Capillary surface ripples · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-113)

Micro-ondes continues, fréquence et amplitude bornées, normales et reflets dynamiques.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc calme avec fines rides d’échelle mm–cm, amplitude et spectre calibrés. Documenter tailles résolues par déplacement ou normales. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer effet en surface d’un hôte et borner zone et intensité. Définir vent, tension si pertinent et microéchelle. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-067 Bassin miroir forestier](../../05-standing-water/WAT-067-forest-mirror-pool/README.md) · [WAT-114 Ondes de vent de petit plan d'eau](../WAT-114-small-waterbody-wind-waves/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer rides de faible amplitude à point de vue fixe avec reflet d’un objet. Ajouter une macro d’une perturbation à largeur fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Normales multi-échelles ou déplacement fin selon distance. Calage de phase et filtrage pour éviter moiré et vitesse visuelle excessive. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Filtrer les ondes sous-pixel et conserver rugosité moyenne cohérente au lointain.

## Contrôles et livrables

Tracer des crêtes, vérifier amplitude et mobilité des reflets, comparer bruit et aliasing avec deux distances.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T38](../../../validation/scenarios.md#t38) · [T40](../../../validation/scenarios.md#t40) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
