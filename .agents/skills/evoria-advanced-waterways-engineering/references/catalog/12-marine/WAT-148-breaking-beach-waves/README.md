---
id: WAT-148
category: 12-marine
source_title: "Vagues de plage déferlantes"
english_alias: "Breaking beach waves"
source_type: "interface/effet"
kind: Effect
priority: Futur
status: Planned
---

# WAT-148 — Vagues de plage déferlantes

**Alias anglais** Breaking beach waves · **Type** Effect · **Priorité** Futur · [Index](../../../index.md#wat-148)

Shoaling et rupture en faible profondeur, écume et reflux; animation localisée selon pente.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Profil de plage, période de houle, pente, profondeur de rupture, amplitude du run-up et temps de reflux. Paramètres choisis d’après données ou démo. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Domaine local sur une rive connectée. Reprendre houle et déplacer la zone de rupture selon profondeur, limiter l’écume à la zone active. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-130 Sable fin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-130-fine-sand/README.md) · [WAT-145 Mer côtière calme](../WAT-145-calm-coastal-sea/README.md) · [WAT-147 Houle de longue période](../WAT-147-long-period-swell/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer shoaling, enroulement ou bris, écume d’avancée et reflux sur pente en coupe et en vue haute. Garder même support. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh/shader et VFX de déferlement local, avec bande humide et phase partagée à la limite du large. Qualifier la coexistence des passes. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Limiter particules fines par zoom, garder front de vague et temps du reflux visibles aux distances préparées.

## Contrôles et livrables

Relever position de rupture selon cote, temps de reflux et seuil de mousse. Vérifier absence de nappe double au raccord avec la mer.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T19](../../../validation/scenarios.md#t19) · [T36](../../../validation/scenarios.md#t36) · [T37](../../../validation/scenarios.md#t37) · [T50](../../../validation/scenarios.md#t50) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [USACE, vagues](../../../sources.md#waves) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
