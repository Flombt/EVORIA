---
id: WAT-016
category: 02-streams
source_title: "Virage gauche de ruisseau"
english_alias: "Left brook bend"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-016 — Virage gauche de ruisseau

**Alias anglais** Left brook bend · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-016)

Courbe modulaire avec tangentes aux extrémités, débit inchangé sans apport; géométrie miroir seulement si le matériau le permet.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas témoin de courbe gauche à 30–60°, rayon centre paramétré. Garder largeur et débit à deux coupes d’interface. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Rive gauche déterminée en regardant vers l’aval. Deux ports tangents, entrée et sortie, avec rotation mesurée et classe compatible. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-013 Ruisseau droit peu profond](../WAT-013-shallow-straight-brook/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Construire coupe et virage dans Geometry Nodes, puis animer des traceurs qui traversent l’épingle réelle sans couper la rive. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ signé suivant les tangentes. Inverser les masques ou tangentes d’un miroir uniquement après vérification des matériaux et normales. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder le rayon et l’ancrage des berges, réduire relief secondaire et couche d’écume facultative.

## Contrôles et livrables

Raccorder un droit WAT-013 avant et après, relever écart de tangente et trajectoire le long de la courbe.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T05](../../../validation/scenarios.md#t05) · [T18](../../../validation/scenarios.md#t18) · [T23](../../../validation/scenarios.md#t23) · [T32](../../../validation/scenarios.md#t32).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
