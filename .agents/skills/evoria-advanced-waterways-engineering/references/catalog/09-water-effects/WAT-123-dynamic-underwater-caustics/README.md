---
id: WAT-123
category: 09-water-effects
source_title: "Caustiques sous-marines"
english_alias: "Dynamic underwater caustics"
source_type: "effet"
kind: Effect
priority: V1
status: Planned
---

# WAT-123 — Caustiques sous-marines

**Alias anglais** Dynamic underwater caustics · **Type** Effect · **Priorité** V1 · [Index](../../../index.md#wat-123)

Motifs lumineux mobiles issus des normales, source et profondeur; pas de motif emissif nocturne.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de trois récepteurs (galets, sable, végétal) à plusieurs profondeurs. Déclarer intensité, résolution et mode de réception. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Recevoir profils de lumière, normales de surface et profondeur du corps d’eau. Les récepteurs restent des assets liés. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-077 Petit galet siliceux](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [WAT-097 Fond de rivière de galets](../../07-banks-beds/WAT-097-pebble-riverbed-interface/README.md) · [WAT-099 Fond sableux à rides](../../07-banks-beds/WAT-099-rippled-sandy-bed/README.md) · [WAT-107 Potamot crépu — Potamogeton crispus](../../08-aquatic-flora/WAT-107-curly-leaved-pondweed-interface/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer faisceaux et taches liées aux normales, comparer soleil mobile, ombre de canopée et nuit. Utiliser une vue sous-marine fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Caustiques HDRP ou repli modulé par source, profondeur et absorption. Vérifier profondeur d’influence et traitement des transparents. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Fade progressif de l’effet avec distance et profondeur, préserver couleur du fond et budget.

## Contrôles et livrables

Vérifier mouvement et baisse de contraste au-delà du domaine, ombre et absence d’émission nocturne permanente.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T40](../../../validation/scenarios.md#t40) · [T41](../../../validation/scenarios.md#t41) · [T42](../../../validation/scenarios.md#t42) · [T43](../../../validation/scenarios.md#t43) · [T44](../../../validation/scenarios.md#t44).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
