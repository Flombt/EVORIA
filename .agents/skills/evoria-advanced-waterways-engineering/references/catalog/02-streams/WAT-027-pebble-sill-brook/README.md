---
id: WAT-027
category: 02-streams
source_title: "Ruisseau à seuil de galets"
english_alias: "Pebble sill brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-027 — Ruisseau à seuil de galets

**Alias anglais** Pebble sill brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-027)

Accélération locale sur un seuil, vague de surface en aval; continuité du niveau et de la pente aux ports.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de 4–7 m avec seuil de galets de quelques cm à tester. Mesurer profil et Froude avant, sur et après le seuil. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lit et seuil sont continus, ports hors de la zone d’influence. L’aval fixe le niveau et la possible onde. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-089 Groupe de galets imbriqués](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-089-imbricated-pebble-group/README.md) · [WAT-117 Vague stationnaire de rapide](../../09-water-effects/WAT-117-stationary-rapid-wave/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Construire un relief de seuil aux cotes puis animer une onde locale avec traceurs qui la traversent, en vue latérale fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ rapide local, déplacement lié au relief, réfraction sur le fond. Réserver un ressaut marqué au régime mesuré. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** À distance garder une variation d’épaisseur et amortir l’écume, géométrie et collisions groupées.

## Contrôles et livrables

Vérifier la transition de vitesse sur la coupe, sens des traceurs et absence de marche aux ports.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T04](../../../validation/scenarios.md#t04) · [T20](../../../validation/scenarios.md#t20) · [T36](../../../validation/scenarios.md#t36).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
