---
id: WAT-050
category: 04-waterfalls
source_title: "Cascade en éventail"
english_alias: "Fan waterfall"
source_type: "chute"
kind: Fall
priority: V2
status: Planned
---

# WAT-050 — Cascade en éventail

**Alias anglais** Fan waterfall · **Type** Fall · **Priorité** V2 · [Index](../../../index.md#wat-050)

Étalement progressif sur roche inclinée, films et filets latéraux; masque d'adhérence à la paroi.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Surface rocheuse inclinée avec largeur finale 2–4 fois la largeur active en essai. Mesurer la fraction de débit par éventail. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Définir ancrages d’entrée, adhérence et filets latéraux, puis zone de regroupement aval. Contrôler emprise solide. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-056 Cascade adossée à falaise](../WAT-056-cliff-attached-waterfall/README.md) · [WAT-087 Nappe d'eau sur dalle rocheuse](../../06-wetlands/WAT-087-rock-sheet-runoff/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Simuler ou guider un film qui se divise et s’élargit sur le relief. Inspecter le profil incliné et la séparation des filets. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh film et matériau d’épaisseur variable, masques d’adhérence et éclaboussures seulement aux changements de pente. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Fusionner petits filets lointains en bandes à opacité contrôlée, garder l’ouverture de l’éventail.

## Contrôles et livrables

Mesurer largeur avant/après, vérifier le contact de roche et la somme du débit des filets.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T26](../../../validation/scenarios.md#t26) · [T36](../../../validation/scenarios.md#t36) · [T40](../../../validation/scenarios.md#t40).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
