---
id: WAT-020
category: 02-streams
source_title: "Ruisseau à lit de gravier"
english_alias: "Gravel bed brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-020 — Ruisseau à lit de gravier

**Alias anglais** Gravel bed brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-020)

Granulats partiellement noyés et petites variations de hauteur; reflets mobiles et caustiques contrôlées.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon de 4–7 m. Utiliser les classes de granulats prévues par le dépôt local et relever la hauteur d’émergence des plus gros grains à deux niveaux. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Tracer coupes et sections au-dessus du gravier. Lier le banc et construire des marges stables sans pièces flottantes. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-077 Petit galet siliceux](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [GEO-134 Dépôt mixte sable-gravier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md) · [WAT-093 Berge de galets](../../07-banks-beds/WAT-093-pebble-bank-interface/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer rides et caustiques, puis observer la sous-face de l’eau autour des gravillons proches de la ligne humide. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface claire et microremous selon obstacles de taille suffisante. Atténuer l’animation et les caustiques en profondeur et selon lumière. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Instancier les grains et regrouper leur détail. Simplifier leur collision par lit continu.

## Contrôles et livrables

Vérifier la répartition des zones sèches et noyées après changement de cote, l’absence de réflexions figées et de double surface.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T40](../../../validation/scenarios.md#t40) · [T43](../../../validation/scenarios.md#t43) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
