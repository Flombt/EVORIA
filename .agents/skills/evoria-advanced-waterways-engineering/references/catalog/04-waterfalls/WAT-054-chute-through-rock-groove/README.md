---
id: WAT-054
category: 04-waterfalls
source_title: "Cascade en goulotte"
english_alias: "Chute through rock groove"
source_type: "chute"
kind: Fall
priority: V1
status: Planned
---

# WAT-054 — Cascade en goulotte

**Alias anglais** Chute through rock groove · **Type** Fall · **Priorité** V1 · [Index](../../../index.md#wat-054)

Courant contraint sur roche inclinée, vitesse variable et éclaboussures aux rebords.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Goulotte de 0,25–0,8 m de large avec gradient mesuré. Tester une section en amont et une proche du rebord. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Parois rocheuses et fond en pente, deux ports et zones de débord restreintes aux rebords bas. Bloquer les conflits de collision. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-058 Torrent à forte pente](../WAT-058-steep-mountain-torrent/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer coups de rive et nappe qui suit la goulotte. Observer de dessus et dans la coupe aux fins de lecture des rebords. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Film ou mesh local sur spline fortement inclinée et gouttes VFX dans des zones d’agitation. Variante de débit avec hauteur ajustée. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Alléger rebonds et normales de détail en gardant la silhouette de la rigole et sa sortie.

## Contrôles et livrables

Vérifier vitesse au milieu, zones de projections et absence de pénétration sous la roche au débit fort.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T24](../../../validation/scenarios.md#t24) · [T26](../../../validation/scenarios.md#t26) · [T36](../../../validation/scenarios.md#t36).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
