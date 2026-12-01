---
id: WAT-031
category: 03-rivers-junctions
source_title: "Rivière droite à courant modéré"
english_alias: "Moderate straight river"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-031 — Rivière droite à courant modéré

**Alias anglais** Moderate straight river · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-031)

Section plus large, courant longitudinal, lit et rives séparés; interpolation de profondeur entre ports.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas d’essai de 12 m × 2,8 m avec profondeurs de coupe en m. Caler Q et vitesse moyenne avant les remous de bord. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ports de rivière alignés, rives et fond attachés sans fusion des colliders. Interpoler les profondeurs de manière monotone avec sections vérifiées. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-032 Rivière lente profonde](../WAT-032-deep-slow-river/README.md) · [WAT-035 Transition étroit vers large](../WAT-035-narrow-to-wide-transition/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Balayer les profils de lit et animer un repère de vitesse le long du chenal. Comparer les cotes au-dessus et dessous de la surface. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface River à comparer avec mesh custom. Champs longitudinaux, normale de détail et profil optique liés par paramètres. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire échantillons, conserver rives, vitesse et niveau moyen.

## Contrôles et livrables

Vérifier en coupe les profondeurs et le Q aux deux ports, puis continuité lors d’une pose chaînée.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T02](../../../validation/scenarios.md#t02) · [T17](../../../validation/scenarios.md#t17) · [T20](../../../validation/scenarios.md#t20) · [T34](../../../validation/scenarios.md#t34).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
