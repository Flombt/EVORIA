---
id: WAT-093
category: 07-banks-beds
source_title: "Berge de galets"
english_alias: "Pebble bank interface"
source_type: "interface"
kind: Bank
priority: V1
status: Planned
---

# WAT-093 — Berge de galets

**Alias anglais** Pebble bank interface · **Type** Bank · **Priorité** V1 · [Index](../../../index.md#wat-093)

Granulats répartis par zones de courant, submersion partielle et variation de niveau.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon de 2–4 m et granulats par taille. Décrire le pourcentage d’émergence et l’orientation du dépôt en fonction du courant. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ligne de cote traversant certains clastes, dépendances exactes de grain et matrice. Couper la rive selon le profil local. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-077 Petit galet siliceux](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [GEO-089 Groupe de galets imbriqués](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-089-imbricated-pebble-group/README.md) · [GEO-134 Dépôt mixte sable-gravier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md) · [WAT-020 Ruisseau à lit de gravier](../../02-streams/WAT-020-gravel-bed-brook/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Observer les rides traversant le banc avec trois positions de cote. Animer les reflets et les caustiques, garder les clastes stables. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Instances GEO et masque humide séparé. Regrouper collisions, profil d’eau avec turbidité locale justifiée. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** LOD des clastes par tamis, rendre microclastes par cartes. Garder la silhouette des blocs touchés par l’eau.

## Contrôles et livrables

Comparer hauteur d’immersion et support de plusieurs galets. Vérifier le retrait d’eau sans disparition du dépôt.

Dans le `.blend`, prévoir profil de berge, emprise et masques de contact réutilisables, avec hôte de démonstration animé. Vérifier coupe de rive avant et après mouillage selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T43](../../../validation/scenarios.md#t43) · [T50](../../../validation/scenarios.md#t50) · [T55](../../../validation/scenarios.md#t55).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
