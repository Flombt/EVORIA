---
id: WAT-145
category: 12-marine
source_title: "Mer côtière calme"
english_alias: "Calm coastal sea"
source_type: "plan d'eau"
kind: MarineSurface
priority: Futur
status: Planned
---

# WAT-145 — Mer côtière calme

**Alias anglais** Calm coastal sea · **Type** MarineSurface · **Priorité** Futur · [Index](../../../index.md#wat-145)

Petites vagues, reflets du ciel, profondeur et transition vers plage; profil marin partagé.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc côtier de quelques dizaines à centaines de mètres et petites ondes relevées. Séparer période, longueur et amplitude de la cote moyenne. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Partager datum, plage ou roche compatibles et ouvertures vers le large. Définir le profil marin et ses dépendances régionales. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-136 Estran sableux à marée haute](../../11-tides-estuaries/WAT-136-sandy-tidal-flat-at-high-tide/README.md) · [WAT-148 Vagues de plage déferlantes](../WAT-148-breaking-beach-waves/README.md) · [WAT-151 Crique abritée](../WAT-151-sheltered-cove/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer trains d’ondes légers et reflet du ciel, examiner la rive et l’horizon à vitesse réelle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface native ou approche spectrale validée et profils optiques marins. Zone peu profonde préparée à la transition de plage. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire détail dans le large et conserver la lecture de la côte et horizon sans couture.

## Contrôles et livrables

Vérifier variation de reflet sous aube/couvert, et cohérence profondeurs, amplitude et phase à la plage.

Dans le `.blend`, prévoir surface animée, contraintes de côte/horizon et profil de houle, de profondeur et de rendu. Vérifier vues au ras de la surface et au large, mesures de phase et de cote selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T32](../../../validation/scenarios.md#t32) · [T40](../../../validation/scenarios.md#t40) · [T45](../../../validation/scenarios.md#t45) · [T52](../../../validation/scenarios.md#t52).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [USACE, vagues](../../../sources.md#waves) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
