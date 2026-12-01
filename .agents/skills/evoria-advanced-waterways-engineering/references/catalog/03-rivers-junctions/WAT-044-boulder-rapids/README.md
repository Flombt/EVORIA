---
id: WAT-044
category: 03-rivers-junctions
source_title: "Rapides sur blocs"
english_alias: "Boulder rapids"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-044 — Rapides sur blocs

**Alias anglais** Boulder rapids · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-044)

Ondes stationnaires, mousse advectée en aval et déviation autour des pierres; pas de blanc uniforme.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Tronçon témoin de 4–10 m avec obstacles et mesures d’énergie et de profondeur. Localiser zones rapides et calme relatif des marges. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrages des blocs, deux ports stables, niveau aval et champ de déviation. Séparer obstacle et interface d’eau. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-086 Bloc de rivière émoussé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-086-rounded-river-boulder/README.md) · [GEO-089 Groupe de galets imbriqués](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-089-imbricated-pebble-group/README.md) · [WAT-117 Vague stationnaire de rapide](../../09-water-effects/WAT-117-stationary-rapid-wave/README.md) · [WAT-118 Mousse de surface advectée](../../09-water-effects/WAT-118-advected-surface-foam/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer ondes stationnaires, passage de traceurs et écume qui naît dans l’agitation. Observer l’ombre de canopée au pied du bloc. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface de rapides, champ local et effet d’air limité. Le fond et les réflexions restent visibles hors zones aérées. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Répartir le budget par zone de turbulence. Préserver directions et grandes ondes en réduisant la mousse fine.

## Contrôles et livrables

Observer une onde fixe tandis que l’écume descend et se dissipe. Prouver l’absence de pénétration et comparer le débit.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T26](../../../validation/scenarios.md#t26) · [T36](../../../validation/scenarios.md#t36) · [T37](../../../validation/scenarios.md#t37) · [T42](../../../validation/scenarios.md#t42).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
