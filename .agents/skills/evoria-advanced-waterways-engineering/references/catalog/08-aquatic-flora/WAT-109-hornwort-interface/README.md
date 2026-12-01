---
id: WAT-109
category: 08-aquatic-flora
source_title: "Cornifle immergé — Ceratophyllum demersum"
english_alias: "Hornwort interface"
source_type: "interface flore"
kind: FloraInterface
priority: V2
status: Planned
---

# WAT-109 — Cornifle immergé — Ceratophyllum demersum

**Alias anglais** Hornwort interface · **Type** FloraInterface · **Priorité** V2 · [Index](../../../index.md#wat-109)

Plante sans vraies racines, possibilité de dérive ou de rétention selon référence; ne pas imposer pivot enterré universel.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc sous l’eau avec deux cas, dérive lente ou rétention naturelle documentée. Mesurer niveau, limites et courant. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Pas de pivot racinaire enterré par défaut. Choisir transport libre ou ancrage de rétention par un obstacle conforme à la fiche. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-ceratophyllum-demersum · Ceratophyllum demersum](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-ceratophyllum-demersum.md) · [WAT-089 Poche de stagnation derrière obstacle](../../06-wetlands/WAT-089-obstacle-slackwater-pocket/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer orientation et déformation d’un bouquet immergé, puis un cas variant qui se retient au fond ou à un obstacle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Advection et forces approximées avec limites du corps d’eau. La plante reste distincte des débris de surface et de leurs shaders. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Animer par grappes à distance, garder la profondeur et le sens des tiges.

## Contrôles et livrables

Déplacer l’obstacle et vérifier différence entre rétention et dérive. La position immergée et le matériau évoluent avec l’environnement.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T26](../../../validation/scenarios.md#t26) · [T46](../../../validation/scenarios.md#t46) · [T48](../../../validation/scenarios.md#t48) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
