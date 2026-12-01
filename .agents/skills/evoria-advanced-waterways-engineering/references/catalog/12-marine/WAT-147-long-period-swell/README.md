---
id: WAT-147
category: 12-marine
source_title: "Houle de longue période"
english_alias: "Long period swell"
source_type: "effet"
kind: Effect
priority: Futur
status: Planned
---

# WAT-147 — Houle de longue période

**Alias anglais** Long period swell · **Type** Effect · **Priorité** Futur · [Index](../../../index.md#wat-147)

Ondes régulières mais non parfaitement répétitives; vitesse de phase et direction distinctes du courant.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Assemblage de quelques trains lents, période centrale par exemple 10–14 s si profil de référence compatible. Mesurer célérité et direction. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Champ de houle sur surface hôte, phase commune au large et transition vers la bathymétrie littorale. Courant moyen séparé. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-072 Lac moyen](../../05-standing-water/WAT-072-medium-lake/README.md) · [WAT-146 Océan au large](../WAT-146-offshore-ocean/README.md) · [WAT-148 Vagues de plage déferlantes](../WAT-148-breaking-beach-waves/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer plusieurs trains avec variation de phase. Pour montrer la totalité d’une période, adapter la plage de timeline à sa période. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Gerstner ou spectres ciblés selon la taille de l’hôte. Décrire limite de profondeur et vélocité de phase. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire les bandes courtes lointaines. Préserver longues crêtes et orientation aux changements de détail.

## Contrôles et livrables

Mesurer vitesse de crête et de traceurs. Vérifier continuité temporelle et absence de répétition évidente à grande distance.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T14](../../../validation/scenarios.md#t14) · [T32](../../../validation/scenarios.md#t32) · [T38](../../../validation/scenarios.md#t38) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [USACE, vagues](../../../sources.md#waves) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
