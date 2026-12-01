---
id: WAT-149
category: 12-marine
source_title: "Vagues sur côte rocheuse"
english_alias: "Rocky coast wave impact"
source_type: "interface/effet"
kind: Effect
priority: Futur
status: Planned
---

# WAT-149 — Vagues sur côte rocheuse

**Alias anglais** Rocky coast wave impact · **Type** Effect · **Priorité** Futur · [Index](../../../index.md#wat-149)

Impact et projections, retrait et films humides sur roche; pas de déferlement uniforme sur toutes les faces.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de roche littorale asymétrique. Relever pente, incidence de vague, zones d’impact, portée d’éclaboussure et mouillage de retrait. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrages sur les faces exposées de roches approuvées, rétention possible en poches. Vie des gouttes et retour au domaine marin. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-137 Estran rocheux](../../11-tides-estuaries/WAT-137-rocky-intertidal-shore/README.md) · [WAT-121 Embruns et éclaboussures](../../09-water-effects/WAT-121-gravity-spray-and-splashes/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer impacts à différents angles, jets sur certaines faces, retour et fins films sur roches. Observer protection derrière un rocher. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** VFX local, simple collision et masques humides temporels. Le reflet lié à l’angle et la lumière affecte les faces exposées. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper projections et retirer collision de gouttes fines loin de la vue. Préserver la dissymétrie d’impact.

## Contrôles et livrables

Déplacer l’angle d’onde, observer le changement de zones d’impact et vérifier absence de collision manquante ou de déferlement uniforme.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T26](../../../validation/scenarios.md#t26) · [T36](../../../validation/scenarios.md#t36) · [T40](../../../validation/scenarios.md#t40) · [T50](../../../validation/scenarios.md#t50) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [USACE, vagues](../../../sources.md#waves) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
