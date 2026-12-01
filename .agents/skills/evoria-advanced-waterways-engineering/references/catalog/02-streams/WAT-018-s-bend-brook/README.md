---
id: WAT-018
category: 02-streams
source_title: "Ruisseau en S"
english_alias: "S bend brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-018 — Ruisseau en S

**Alias anglais** S bend brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-018)

Deux courbures inverses, variation de vitesse latérale et transition continue de surface.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Essai de 8–12 m avec deux courbes de signes opposés. Définir la longueur du point d’inflexion et le profil de vitesse de rive à rive. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Deux ports avec continuité d’orientation et raccord de longueurs UV. Garder une zone de passage au changement de courbure. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-090 Lit de galets enchâssés](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [WAT-016 Virage gauche de ruisseau](../WAT-016-left-brook-bend/README.md) · [WAT-017 Virage droit de ruisseau](../WAT-017-right-brook-bend/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer des traceurs à plusieurs positions latérales. Distribuer le changement de champ progressivement sur l’inflexion. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Une enveloppe de spline porte champs et coordonnées. Déplacer la zone de vitesse maximale suivant la variation du lit et les observations. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire subdivisions en conservant la courbure et les sections autour de l’inflexion.

## Contrôles et livrables

Mesurer continuité du champ au changement de signe et contrôler l’absence de saut de normale ou d’écume aux ports.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T18](../../../validation/scenarios.md#t18) · [T19](../../../validation/scenarios.md#t19) · [T23](../../../validation/scenarios.md#t23) · [T32](../../../validation/scenarios.md#t32).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
