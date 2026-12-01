---
id: WAT-042
category: 03-rivers-junctions
source_title: "Réunion de deux bras"
english_alias: "Branch rejoin"
source_type: "jonction"
kind: Junction
priority: V2
status: Planned
---

# WAT-042 — Réunion de deux bras

**Alias anglais** Branch rejoin · **Type** Junction · **Priorité** V2 · [Index](../../../index.md#wat-042)

Deux bras de même réseau, éviter compter deux fois le débit source; continuité des niveaux.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Associer deux bras du même cours. Relever leur Q, cotes et pertes avant la reprise de la section unie. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Deux entrées identifiées par leur provenance réseau et une sortie. Enregistrer les apports externes éventuels séparément. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-029 Ruisseau ramifié peu profond](../../02-streams/WAT-029-shallow-split-brook/README.md) · [WAT-041 Bifurcation autour d'îlot](../WAT-041-island-bifurcation/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer le retour en chenal commun après une île. Échantillonner et visualiser lignes de courant avant et après réunion. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Continuité de surface et de profil optique, mélange des vitesses avec la direction de sortie du réseau. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver forme visible et règle de débit, simplifier la zone de remous hors gros plan.

## Contrôles et livrables

Relier WAT-041 au test de WAT-042 et prouver que l’apport initial est compté une seule fois.

Dans le `.blend`, prévoir profil de partage ou de mélange avec ports internes et externes, versions et régime limite. Vérifier flux signés et observation de la jonction dans la vue 3D selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T06](../../../validation/scenarios.md#t06) · [T07](../../../validation/scenarios.md#t07) · [T16](../../../validation/scenarios.md#t16) · [T28](../../../validation/scenarios.md#t28).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
