---
id: WAT-105
category: 08-aquatic-flora
source_title: "Petite lentille d'eau — Lemna minor"
english_alias: "Common duckweed interface"
source_type: "interface flore"
kind: FloraInterface
priority: V2
status: Planned
---

# WAT-105 — Petite lentille d'eau — Lemna minor

**Alias anglais** Common duckweed interface · **Type** FloraInterface · **Priorité** V2 · [Index](../../../index.md#wat-105)

Petites frondes libres, agrégation dans zones calmes, advection et dispersion par lots GPU.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de 1–3 m abrité. Prendre densités et dérive selon vent et courant faibles, avec plusieurs densités de bord illustrées. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Frondes libres. Utiliser une zone de rétention et limites du corps d’eau, avec échanges à travers la passe si adaptée. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-lemna-minor · Lemna minor](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-lemna-minor.md) · [WAT-089 Poche de stagnation derrière obstacle](../../06-wetlands/WAT-089-obstacle-slackwater-pocket/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer dispersion et accumulation avec objets instanciés. Observer un front mobile autour d’un obstacle à point de vue fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Lots GPU ou champ de couverture et conservation des zones de densité. Prévoir dispersion lorsque les limites de dérive sont franchies. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Remplacer les petites frondes par patchs filtrés à distance, préserver zones d’eau libre et mouvement agrégé.

## Contrôles et livrables

Comparer répartition de couverture et traces après vent ou courant modifié. Vérifier absence de collisions individuelles coûteuses.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T37](../../../validation/scenarios.md#t37) · [T47](../../../validation/scenarios.md#t47) · [T49](../../../validation/scenarios.md#t49) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
