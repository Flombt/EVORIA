---
id: WAT-107
category: 08-aquatic-flora
source_title: "Potamot crépu — Potamogeton crispus"
english_alias: "Curly leaved pondweed interface"
source_type: "interface flore"
kind: FloraInterface
priority: V2
status: Planned
---

# WAT-107 — Potamot crépu — Potamogeton crispus

**Alias anglais** Curly leaved pondweed interface · **Type** FloraInterface · **Priorité** V2 · [Index](../../../index.md#wat-107)

Feuillage submergé ondulant au courant; ancrage et caustiques, pas d'animation aérienne recyclée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de courant faible à modéré, plante entièrement immergée. Calibrer flexion de rameaux selon une observation naturelle documentée et deux vitesses de flux. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrage au fond, hauteur libre sous la surface et champ local. Filtrer l’habitat saisonnier et l’exposition au courant. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-potamogeton-crispus · Potamogeton crispus](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-potamogeton-crispus.md) · [WAT-097 Fond de rivière de galets](../../07-banks-beds/WAT-097-pebble-riverbed-interface/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un feuillage ondulé qui réagit au courant et garde ses attaches. Observer sous l’eau avec caustiques et témoin sans animation d’eau. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Déformation GPU au courant projeté et limites d’amplitude, matériau botanique optique. Repli visuel sous caustiques limitées. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper segments fins en silhouettes, conserver réponse macroscopique lorsque la plante reste visible.

## Contrôles et livrables

Vérifier sens et amplitude de flexion, ancrage, absence de sortie de l’eau non justifiée et compatibilité de la passe.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T43](../../../validation/scenarios.md#t43) · [T46](../../../validation/scenarios.md#t46) · [T48](../../../validation/scenarios.md#t48) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
