---
id: WAT-006
category: 01-sources
source_title: "Source bouillonnante non thermale"
english_alias: "Nonthermal upwelling spring"
source_type: "source"
kind: Source
priority: V2
status: Planned
---

# WAT-006 — Source bouillonnante non thermale

**Alias anglais** Nonthermal upwelling spring · **Type** Source · **Priorité** V2 · [Index](../../../index.md#wat-006)

Remontée d'eau et agitation de surface au point d'émission; bulles seulement si présence de gaz ou entraînement d'air justifié.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Tache de remontée de 15–50 cm en banc. Fixer débit et aire d’injection et documenter la vitesse verticale locale. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Apport sous la surface, volume couplé à une sortie ou fuite mesurée. Gaz seulement s’il est attesté ou si l’air est effectivement entraîné. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-066 Bassin de source clair](../../05-standing-water/WAT-066-clear-spring-pool/README.md) · [WAT-120 Bulles submergées](../../09-water-effects/WAT-120-submerged-bubbles/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Obstruer la colonne latérale du banc, observer en coupe les rides de remontée et les petites circulations. Comparer deux débits au même point de vue. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Déformation locale et normales radiales amorties. Couche de bulles optionnelle conditionnée par le mécanisme de gaz choisi. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** À distance, garder la déformation lente et les rides principales. Pool partagé.

## Contrôles et livrables

Compter période et rayon des rides, suivre la variation avec le débit et désactiver les bulles en cas témoin sans gaz.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T35](../../../validation/scenarios.md#t35) · [T44](../../../validation/scenarios.md#t44).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
