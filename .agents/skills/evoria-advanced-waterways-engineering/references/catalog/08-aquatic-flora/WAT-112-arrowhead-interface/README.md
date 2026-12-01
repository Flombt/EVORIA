---
id: WAT-112
category: 08-aquatic-flora
source_title: "Sagittaire à feuilles en flèche — Sagittaria sagittifolia"
english_alias: "Arrowhead interface"
source_type: "interface flore"
kind: FloraInterface
priority: V2
status: Planned
---

# WAT-112 — Sagittaire à feuilles en flèche — Sagittaria sagittifolia

**Alias anglais** Arrowhead interface · **Type** FloraInterface · **Priorité** V2 · [Index](../../../index.md#wat-112)

Feuilles émergentes, tiges et ancrage du fond; niveau variable et limites d'immersion.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de berge basse avec différentes cotes. Relever seuils d’immersion des feuilles en flèche et état saisonnier. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrage au substrat, tiges émergentes et flexibles. Utiliser profils distincts pour bord calme et eau plus haute si déclarés. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-sagittaria-sagittifolia · Sagittaria sagittifolia](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-sagittaria-sagittifolia.md) · [WAT-096 Berge végétalisée basse](../../07-banks-beds/WAT-096-low-vegetated-bank/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer tiges et variation de niveau, illustrer une limite de cote où la feuille change d’état sans déplacement de rhizome. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Fournir niveaux, vent et courant local. Employer les matériaux et sections botaniques, conserver limite de placement. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire fréquence des requêtes à distance et garder silhouette émergente, contact et réponse aux niveaux.

## Contrôles et livrables

Mesurer altitude des pétioles et limite des états immergés. Vérifier le placement seulement dans les plages autorisées.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T47](../../../validation/scenarios.md#t47) · [T48](../../../validation/scenarios.md#t48) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
