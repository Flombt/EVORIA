---
id: WAT-058
category: 04-waterfalls
source_title: "Torrent à forte pente"
english_alias: "Steep mountain torrent"
source_type: "segment/chute"
kind: Reach
priority: V2
status: Prototype
---

# WAT-058 — Torrent à forte pente

**Alias anglais** Steep mountain torrent · **Type** Reach · **Priorité** V2 · [Index](../../../index.md#wat-058)

Séquence de rapides et seuils, courant rapide contrôlé par pente et débit; pas de simulation intégrale particulaire.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Source Blender

[WAT-058 · Torrent à forte pente](../../../../../../../ASSETS_3D_READY/Water/WAT-058-Torrent-a-forte-pente.blend) · Prototype WAT V2 sur banc Laboratory. Les états 0,42 et 0,82 m³/s sont vérifiés sur 14 m. Consulter le bloc Texte `EVORIA_WAT_INSPECTION` et les profils de ports intégrés. T04, T20, T36 et T61 passent sur le banc. La pose en vallée et Unity restent `NotTested`.

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de 8–18 m avec deux seuils et sections étroites. Documenter régimes et énergie sous deux Q d’essai. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ports avant et après la succession, prévoir les interactions locales uniquement là où le relief change. Traiter l’aval et les franchissements. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-136 Éboulis grossier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-136-coarse-talus-scree/README.md) · [WAT-044 Rapides sur blocs](../../03-rivers-junctions/WAT-044-boulder-rapids/README.md) · [WAT-054 Cascade en goulotte](../WAT-054-chute-through-rock-groove/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un champ continu et quelques impacts de pente. Combiner coupes et gros plan de remous en aval d’un seuil. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ/mesh sur tronçons et effets locaux, recours à fluides avancés pour les zones de régime nécessitant un solveur. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder courant, principaux seuils et bruit d’écume. Simplifier la surface ailleurs.

## Contrôles et livrables

Contrôler les régimes, les vitesses de traceur et les raccords sur la distance totale.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T04](../../../validation/scenarios.md#t04) · [T20](../../../validation/scenarios.md#t20) · [T36](../../../validation/scenarios.md#t36) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
