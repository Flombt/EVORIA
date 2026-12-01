---
id: WAT-114
category: 09-water-effects
source_title: "Ondes de vent de petit plan d'eau"
english_alias: "Small waterbody wind waves"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-114 — Ondes de vent de petit plan d'eau

**Alias anglais** Small waterbody wind waves · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-114)

Direction issue du vent, amplitude liée au fetch; ne pas confondre avec advection fluviale.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Gabarit de fetch court, par exemple 10–30 m. Relever direction, durée du vent et amplitude selon abri, distincts du débit. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer effet sur plan calme et exposer masque d’abri et direction partagée. Aucun nouveau fournisseur météo. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-063 Mare forestière peu profonde](../../05-standing-water/WAT-063-shallow-forest-pond/README.md) · [WAT-070 Étang forestier](../../05-standing-water/WAT-070-forest-pond/README.md) · [WAT-113 Rides capillaires de surface](../WAT-113-capillary-surface-ripples/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer vent faible puis accru, observer la croissance d’ondes et une zone derrière la berge abritée. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Bandes de vagues ou géométrie déplacée avec directions et amplitudes bornées. Garder le vrai niveau moyen. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Diminuer les petites fréquences loin de la vue, garder direction et atténuation par secteur.

## Contrôles et livrables

Comparer cases ouvertes et abritées à même vent global. Mesurer délai et période du mouvement sans dérive uniforme de la masse d’eau.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T38](../../../validation/scenarios.md#t38) · [T47](../../../validation/scenarios.md#t47) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
