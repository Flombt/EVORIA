---
id: WAT-041
category: 03-rivers-junctions
source_title: "Bifurcation autour d'îlot"
english_alias: "Island bifurcation"
source_type: "jonction"
kind: Junction
priority: V2
status: Planned
---

# WAT-041 — Bifurcation autour d'îlot

**Alias anglais** Island bifurcation · **Type** Junction · **Priorité** V2 · [Index](../../../index.md#wat-041)

Une entrée et deux sorties, bilan des débits et possibilité de réunion en aval.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Exemple Q=0,18 m³/s séparé en 0,12 et 0,06. Ajuster les deux profondeurs et leur capacité selon l’aval. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Un port entrant et deux sortants. Identifier l’îlot, le split et la zone où les branches peuvent se reconnecter. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-134 Dépôt mixte sable-gravier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md) · [WAT-029 Ruisseau ramifié peu profond](../../02-streams/WAT-029-shallow-split-brook/README.md) · [WAT-042 Réunion de deux bras](../WAT-042-branch-rejoin/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Déformer les coupes, montrer courant plus fort d’un côté et variation de la bande humide. Observer les deux sorties à point de vue fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ ramifié et règle de partage paramétrée selon les sections et conditions aux limites, profil d’îlot indépendant. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Sur le LOD lointain, ne garder que les deux silhouettes utiles et vitesses visuelles principales.

## Contrôles et livrables

Vérifier la somme des deux sorties, la répartition à deux niveaux et les diagnostics si une branche est bloquée.

Dans le `.blend`, prévoir profil de partage ou de mélange avec ports internes et externes, versions et régime limite. Vérifier flux signés et observation de la jonction dans la vue 3D selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T07](../../../validation/scenarios.md#t07) · [T26](../../../validation/scenarios.md#t26) · [T28](../../../validation/scenarios.md#t28) · [T30](../../../validation/scenarios.md#t30).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
