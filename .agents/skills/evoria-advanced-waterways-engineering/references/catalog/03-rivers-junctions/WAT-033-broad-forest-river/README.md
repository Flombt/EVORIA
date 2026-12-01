---
id: WAT-033
category: 03-rivers-junctions
source_title: "Rivière forestière large"
english_alias: "Broad forest river"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-033 — Rivière forestière large

**Alias anglais** Broad forest river · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-033)

Courant central et marges plus calmes, reflets de canopée et variations de bathymétrie.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de 5–12 m de large à titre de gabarit. Mesurer profondeur et distribution de la vitesse dans le cœur et les marges. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ports de rive large, profil central et relief d’îlot ou berge séparés. Qualifier la réflexion des arbres et le champ dans les zones abritées. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-152 Patch de rive roche-gravier-végétation](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-152-riparian-rock-gravel-vegetation-patch/README.md) · [WAT-035 Transition étroit vers large](../WAT-035-narrow-to-wide-transition/README.md) · [WAT-094 Berge sableuse](../../07-banks-beds/WAT-094-sandy-bank-interface/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer deux pistes de traceurs et montrer le reflet de la canopée au crépuscule. Comparer circulation de rive et de milieu. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Assembler une surface continue et couches de réfraction compatibles. Employer un repli de réflexion cohérent hors écran. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder le contraste rive/centre et réduire d’abord réflexions locales, écumes et microrelief coûteux.

## Contrôles et livrables

Comparer le débit intégré du champ, la stabilité des bords et les reflets lors d’un déplacement latéral du point de vue.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T02](../../../validation/scenarios.md#t02) · [T32](../../../validation/scenarios.md#t32) · [T42](../../../validation/scenarios.md#t42) · [T45](../../../validation/scenarios.md#t45).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
