---
id: WAT-009
category: 01-sources
source_title: "Suintement de paroi"
english_alias: "Rock face seepage"
source_type: "source"
kind: Source
priority: V1
status: Planned
---

# WAT-009 — Suintement de paroi

**Alias anglais** Rock face seepage · **Type** Source · **Priorité** V1 · [Index](../../../index.md#wat-009)

Filets minces et gouttes progressant le long du relief; pas de grande surface HDRP horizontale pour le film vertical.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon vertical de 0,5–2 m de hauteur. Noter la largeur et l’épaisseur apparente des rigoles, la durée de goutte et le débit collecté. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer les filets à la fracture ou porosité de la paroi. Donner ancrages d’émission et port aval si collecte dans un chenal. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-030 Rigole de ruissellement](../../02-streams/WAT-030-runoff-rill/README.md) · [WAT-087 Nappe d'eau sur dalle rocheuse](../../06-wetlands/WAT-087-rock-sheet-runoff/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Construire des courbes de filets suivant microrelief, animer des gouttes intermittentes. Montrer l’adhérence en lumière rasante et en profil. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Shader local de film sur volume de paroi, normales de film et mouillage non émissif. Masque pour la variante très faible. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Passer de petits filets animés à une seule bande de mouillage dynamique selon taille projetée.

## Contrôles et livrables

Tracer une goutte, vérifier le contact sur toute la pente et identifier l’exutoire du film.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T26](../../../validation/scenarios.md#t26) · [T34](../../../validation/scenarios.md#t34) · [T40](../../../validation/scenarios.md#t40).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
