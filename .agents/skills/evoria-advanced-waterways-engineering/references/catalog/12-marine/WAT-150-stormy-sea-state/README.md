---
id: WAT-150
category: 12-marine
source_title: "Mer agitée par tempête"
english_alias: "Stormy sea state"
source_type: "état"
kind: StateProfile
priority: Futur
status: Planned
---

# WAT-150 — Mer agitée par tempête

**Alias anglais** Stormy sea state · **Type** StateProfile · **Priorité** Futur · [Index](../../../index.md#wat-150)

Vent fort, houle et embruns selon météo, transition progressive et horizon cohérent.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Système illustratif de mer agitée avec vent, durée, hauteur significative ou enveloppe d’ondes, et état transitoire mesurés. Définir horizon et visibilité. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Surface marine hôte et données du fournisseur météo. Les vagues et la surcote gardent leurs propres paramètres et mesures. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-144 Surcote météorologique](../../11-tides-estuaries/WAT-144-meteorological-storm-surge/README.md) · [WAT-146 Océan au large](../WAT-146-offshore-ocean/README.md) · [WAT-147 Houle de longue période](../WAT-147-long-period-swell/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer la montée de vent, la cohérence des bandes, les crêtes et embruns. Montrer une phase établie à vitesse réelle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Appliquer le profil de houle, foam, spray et météo partagée selon coût et niveau. Variante de réfraction/fog contrôlée via profil et lumière. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder grandes vagues et horizon cohérents. Réduire microécume, brume et spray lointains séparément.

## Contrôles et livrables

Mesurer transition et amplitude sous vent, vérifier que le champ de vagues n’impose aucune cote fictive et profiler les pics.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T47](../../../validation/scenarios.md#t47) · [T54](../../../validation/scenarios.md#t54) · [T59](../../../validation/scenarios.md#t59) · [T60](../../../validation/scenarios.md#t60) · [T62](../../../validation/scenarios.md#t62).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [USACE, vagues](../../../sources.md#waves) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
