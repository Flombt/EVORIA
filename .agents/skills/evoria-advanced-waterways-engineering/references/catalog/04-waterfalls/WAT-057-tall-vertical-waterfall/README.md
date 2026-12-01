---
id: WAT-057
category: 04-waterfalls
source_title: "Grande chute verticale"
english_alias: "Tall vertical waterfall"
source_type: "chute"
kind: Fall
priority: Futur
status: Prototype
---

# WAT-057 — Grande chute verticale

**Alias anglais** Tall vertical waterfall · **Type** Fall · **Priorité** Futur · [Index](../../../index.md#wat-057)

Échelle hors V1, fragmentation multi-échelle, brume d'impact et budget de rendu à distance.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Gabarit futur hors V1. Pour la démo, choisir une grande hauteur avec étalon visible et justifier débits, ventilation et taille du bassin. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Associer un seuil GEO et un bassin avec zones de danger de clipping de brume, limites de hauteur et matrice de LOD. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-141 Paroi de ravin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-141-ravine-wall-kit/README.md) · [WAT-048 Cascade de 2 à 4 m](../WAT-048-two-to-four-metre-waterfall/README.md) · [WAT-122 Brume de cascade](../../09-water-effects/WAT-122-waterfall-mist/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Comparer domaines volumiques à la lèvre et à l’impact avec une trajectoire intermédiaire calée. Inspecter déchirures variables, tranches et transmission du cœur de lame, puis déformation réelle du bassin et de la reprise. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh ou caches ciblés, transitions sans nappe double, VFX distant et brume bornée. Aucun domaine volumique à l’échelle de la carte. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Niveaux de profil pour plan large et proche, conserver silhouette, zone d’impact et modulation distantes.

## Contrôles et livrables

Mesurer silhouette et retard de l’impact, profiler brume et transparence sur vues proches et lointaines.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T36](../../../validation/scenarios.md#t36) · [T56](../../../validation/scenarios.md#t56) · [T61](../../../validation/scenarios.md#t61) · [T62](../../../validation/scenarios.md#t62).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)

[Observations V2 sur le lot existant](../../../../../../../docs/validation/WATERWAYS_PHYSICS_FIRST.md#wat-057)
