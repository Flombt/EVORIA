---
id: WAT-103
category: 08-aquatic-flora
source_title: "Nénuphar blanc — Nymphaea alba"
english_alias: "White water lily interface"
source_type: "interface flore"
kind: FloraInterface
priority: V1
status: Planned
---

# WAT-103 — Nénuphar blanc — Nymphaea alba

**Alias anglais** White water lily interface · **Type** FloraInterface · **Priorité** V1 · [Index](../../../index.md#wat-103)

Réutiliser le prefab de flore, ancrer le rhizome au fond, feuilles suivent surface et petites oscillations; eau calme.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc d’eau calme près de 0,3–0,8 m pour l’animation, à confirmer avec la fiche. Enregistrer cote, profondeur du rhizome et amplitude des rides. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Relier le rhizome de Nymphaea au fond et les pétioles aux feuilles en surface. Garder des espaces d’eau libre. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-nymphaea-alba · Nymphaea alba](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-nymphaea-alba.md) · [WAT-067 Bassin miroir forestier](../../05-standing-water/WAT-067-forest-mirror-pool/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Lier le modèle botanique. Animer une hausse douce et oscillations amorties des limbes sur tiges, vue latérale montrant leurs attaches. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Fournir requêtes de hauteur et normale, ancrage fixe et déformation du pétiole. Transmission gouvernée par matériau flore et lumière. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper feuilles distantes en gardant dérive nulle du rhizome et orientation dominante des limbes.

## Contrôles et livrables

Suivre position fixe du rhizome et écart feuille–surface. À courant fort, refuser la pose ou changer de milieu.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T42](../../../validation/scenarios.md#t42) · [T48](../../../validation/scenarios.md#t48) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
