---
id: WAT-111
category: 08-aquatic-flora
source_title: "Renoncule flottante — Ranunculus fluitans"
english_alias: "River water crowfoot interface"
source_type: "interface flore"
kind: FloraInterface
priority: V1
status: Planned
---

# WAT-111 — Renoncule flottante — Ranunculus fluitans

**Alias anglais** River water crowfoot interface · **Type** FloraInterface · **Priorité** V1 · [Index](../../../index.md#wat-111)

Feuilles immergées alignées au courant et fleurs de surface selon saison; éviter eau stagnante imposée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de courant directionnel, relever vitesse et profondeur de placement. Deux valeurs de courant dans le domaine indiqué par la fiche. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrage au fond, courant axial et saison de floraison. Un cours d’eau modéré porteur et un état calme témoin distincts. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-ranunculus-fluitans · Ranunculus fluitans](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-ranunculus-fluitans.md) · [WAT-031 Rivière droite à courant modéré](../../03-rivers-junctions/WAT-031-moderate-straight-river/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer rubans de feuilles immergées alignées au flux et fleurs émergentes selon période. Observer à point de vue fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Déformer par vitesse et gradient depuis la base fixe. Partager données de niveau et lumière sans placer la plante dans des zones incompatibles. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier feuilles fines lointaines, préserver ancrage et orientation moyenne vers l’aval.

## Contrôles et livrables

Comparer l’angle moyen des feuilles au vecteur du courant, valider positions de fleurs et absence de pénétration.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T34](../../../validation/scenarios.md#t34) · [T43](../../../validation/scenarios.md#t43) · [T48](../../../validation/scenarios.md#t48) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
