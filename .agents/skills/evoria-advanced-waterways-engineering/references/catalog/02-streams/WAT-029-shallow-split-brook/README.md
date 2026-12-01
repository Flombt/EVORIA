---
id: WAT-029
category: 02-streams
source_title: "Ruisseau ramifié peu profond"
english_alias: "Shallow split brook"
source_type: "segment"
kind: Junction
priority: V2
status: Planned
---

# WAT-029 — Ruisseau ramifié peu profond

**Alias anglais** Shallow split brook · **Type** Junction · **Priorité** V2 · [Index](../../../index.md#wat-029)

Deux bras parallèles autour d'un îlot, répartition de débit et recombinaison contrôlées.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Îlot témoin de quelques mètres. Cibler un partage de 60/40 pour l’essai, justifié par coupe et pertes avant d’ajuster. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Un port entrant et un sortant au gabarit. Deux bras internes et un bilan propre au raccord de réunion. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-134 Dépôt mixte sable-gravier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md) · [WAT-041 Bifurcation autour d'îlot](../../03-rivers-junctions/WAT-041-island-bifurcation/README.md) · [WAT-042 Réunion de deux bras](../../03-rivers-junctions/WAT-042-branch-rejoin/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Tracer chemins et sections de part et d’autre de l’îlot. Animer les deux veines et observer leur réunion avec traceurs de deux couleurs. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ ramifié et surface autonome continue. La lisière humide de l’îlot suit la cote et le substrat approuvé. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire détails de l’îlot et des traceurs à distance. Garder les deux branches géométriques actives.

## Contrôles et livrables

Mesurer les débits de bras, l’orientation aval et la fermeture du bilan à la réunion, sans double flux.

Dans le `.blend`, prévoir profil de partage ou de mélange avec ports internes et externes, versions et régime limite. Vérifier flux signés et observation de la jonction dans la vue 3D selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T06](../../../validation/scenarios.md#t06) · [T07](../../../validation/scenarios.md#t07) · [T26](../../../validation/scenarios.md#t26) · [T28](../../../validation/scenarios.md#t28).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
