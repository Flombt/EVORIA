---
id: WAT-043
category: 03-rivers-junctions
source_title: "Rivière à banc de gravier"
english_alias: "Gravel bar river"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-043 — Rivière à banc de gravier

**Alias anglais** Gravel bar river · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-043)

Banc émergé variable avec niveau; circulation concentrée dans le chenal restant.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc semi-émergé de 2–6 m dans une coupe large. Prendre deux niveaux qui changent l’emprise sans supposer la migration des grains. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Géologie fournit le banc et ses granulométries. Déplacer le flux visible dans la section libre et garder mêmes points d’ancrage des rives. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-089 Groupe de galets imbriqués](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-089-imbricated-pebble-group/README.md) · [GEO-134 Dépôt mixte sable-gravier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md) · [WAT-125 Étiage](../../10-hydrologic-states/WAT-125-seasonal-low-flow/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer variations de niveau et courant latéral à proximité du banc. Observer une coupe avec gravier immergé ou émergé. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Matériau GEO et masques de mouillage/turbidité indépendants. Dériver zones de circulation de la cote et de l’emprise. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Instancier les granulats ou regrouper la géométrie avec LOD. Garder le terrain solide stable.

## Contrôles et livrables

Mesurer la variation de section et la cote de submersion du banc, vérifier l’absence de surface traversant les grains visibles.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T05](../../../validation/scenarios.md#t05) · [T25](../../../validation/scenarios.md#t25) · [T43](../../../validation/scenarios.md#t43) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
