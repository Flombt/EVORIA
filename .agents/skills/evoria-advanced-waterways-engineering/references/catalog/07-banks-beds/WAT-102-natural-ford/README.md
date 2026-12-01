---
id: WAT-102
category: 07-banks-beds
source_title: "Gué naturel"
english_alias: "Natural ford"
source_type: "interface"
kind: Bed
priority: V1
status: Planned
---

# WAT-102 — Gué naturel

**Alias anglais** Natural ford · **Type** Bed · **Priorité** V1 · [Index](../../../index.md#wat-102)

Traversée peu profonde, grosses pierres stables et courant entre obstacles; collision du fond et requête de profondeur.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Traversée témoin de 1–3 m, pierres porteuses stables et écarts de niveau mesurés. Relever la profondeur de l’itinéraire. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lier pierres GEO posées et colliders. Raccorder gabarit de chenal et points accessibles au parcours test. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-087 Pierre de gué](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-087-natural-ford-stepping-stone/README.md) · [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-044 Rapides sur blocs](../../03-rivers-junctions/WAT-044-boulder-rapids/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer le courant autour des pierres à gué. Inspecter en coupe et en déplacement dans la vue 3D à hauteur de joueur. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Colliders solides indépendants, champ, reflet et transitions eau/air stables. Exposer profondeur et état de surface. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver toutes les collisions de marche utiles. Réduire microécume et détail des cailloux secondaires.

## Contrôles et livrables

Traverser le gué dans les deux sens et relever profondeur, collision, stabilité et trajectoires autour des pierres.

Dans le `.blend`, prévoir profil de fond ou traversée, références des solides et masque bathymétrique, avec hôte animé. Vérifier coupe, contacts et évolution optique au-dessus du fond selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T26](../../../validation/scenarios.md#t26) · [T46](../../../validation/scenarios.md#t46) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
