---
id: WAT-152
category: 12-marine
source_title: "Courant marin de surface"
english_alias: "Marine surface current"
source_type: "profil/effet"
kind: Effect
priority: Futur
status: Planned
---

# WAT-152 — Courant marin de surface

**Alias anglais** Marine surface current · **Type** Effect · **Priorité** Futur · [Index](../../../index.md#wat-152)

Champ régional indépendant de la phase de houle, advection de mousse et objets flottants compatibles.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc avec direction régionale et vitesse locale mesurable en m/s, et phase de vague distincte. Prévoir un champ de dérive d’objet documenté. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Domaine sur une surface de mer. Fixer limites régionales et ports si connecté à estuaire ou chenal tidal. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-139 Chenaux de marée](../../11-tides-estuaries/WAT-139-reversing-tidal-channel/README.md) · [WAT-146 Océan au large](../WAT-146-offshore-ocean/README.md) · [WAT-147 Houle de longue période](../WAT-147-long-period-swell/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer traceurs et flotteurs en laissant les crêtes passer à une vitesse de phase différente. Observer suffisamment longtemps pour mesurer la dérive. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil vectoriel régional et advection, partagé avec mousse et objets flottants. Adapter l’échantillonnage aux changements de milieu. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Utiliser une grille plus grossière au large et résolutions adaptées à la côte. Garder le sens et les flux de limite.

## Contrôles et livrables

Comparer vitesses des traceurs, des crêtes et du débit de frontière. Vérifier continuité et signe à la connexion tidale.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T02](../../../validation/scenarios.md#t02) · [T14](../../../validation/scenarios.md#t14) · [T53](../../../validation/scenarios.md#t53) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [USACE, vagues](../../../sources.md#waves) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
