---
id: WAT-046
category: 03-rivers-junctions
source_title: "Gorge fluviale"
english_alias: "Fluvial gorge"
source_type: "segment"
kind: Reach
priority: V2
status: Planned
---

# WAT-046 — Gorge fluviale

**Alias anglais** Fluvial gorge · **Type** Reach · **Priorité** V2 · [Index](../../../index.md#wat-046)

Lit étroit entre parois modulaires, débit et niveau compatibles; brume seulement si mécanisme justifié.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon de gorge de 8–16 m avec parois et section resserrée. Documenter cote haute et volume libre sous surplomb. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrages latéraux GEO, classes de port à section compatible et entrée cavité libre. Section et ligne d’ombre distinctes. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-141 Paroi de ravin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-141-ravine-wall-kit/README.md) · [WAT-024 Ruisseau encaissé étroit](../../02-streams/WAT-024-narrow-incised-brook/README.md) · [WAT-057 Grande chute verticale](../../04-waterfalls/WAT-057-tall-vertical-waterfall/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Montrer en ligne rasante les trajectoires et le contact avec la roche. Retour en vue fixe latérale pour les changements de hauteur. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface et volumes adaptés aux parois. Ajouter fine brume seulement près d’une chute ou selon conditions de condensation documentées. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire détails hors visée et garder solides occultants et courant dirigé.

## Contrôles et livrables

Auditer parois traversées, exposition indirecte et raccordements aux deux extrémités, puis vue proche de l’eau.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T26](../../../validation/scenarios.md#t26) · [T42](../../../validation/scenarios.md#t42) · [T46](../../../validation/scenarios.md#t46).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
