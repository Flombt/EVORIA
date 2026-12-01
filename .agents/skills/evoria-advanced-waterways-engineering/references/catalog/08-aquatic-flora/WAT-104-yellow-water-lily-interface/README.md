---
id: WAT-104
category: 08-aquatic-flora
source_title: "Nénuphar jaune — Nuphar lutea"
english_alias: "Yellow water lily interface"
source_type: "interface flore"
kind: FloraInterface
priority: V1
status: Planned
---

# WAT-104 — Nénuphar jaune — Nuphar lutea

**Alias anglais** Yellow water lily interface · **Type** FloraInterface · **Priorité** V1 · [Index](../../../index.md#wat-104)

Réutiliser la fiche botanique, fleurs émergentes et feuilles flottantes selon état; pas de dérive libre de plante enracinée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Plan calme avec niveau variable à fixer d’après la fiche. Mesurer les hauteurs relatives de fleur dressée et feuilles flottantes. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer le rhizome de Nuphar au fond. Raccorder les feuilles et les pédoncules indépendamment au niveau moyen et aux rides. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-nuphar-lutea · Nuphar lutea](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-nuphar-lutea.md) · [WAT-070 Étang forestier](../../05-standing-water/WAT-070-forest-pond/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Lier la source Blender du taxon approuvé, observer une fleur restant émergente pendant la variation de niveau prévue. Animer le contact distinct des feuilles. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Contraindre la position de base et donner rigidité distincte aux tiges. État de floraison du fournisseur de flore. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver silhouettes de fleurs à distance utile, simplifier flexions fines et requêtes par groupe.

## Contrôles et livrables

Tracer l’écart fleurs/feuilles/surface, vérifier la hauteur d’émergence et aucun déplacement de rhizome.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T48](../../../validation/scenarios.md#t48) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
