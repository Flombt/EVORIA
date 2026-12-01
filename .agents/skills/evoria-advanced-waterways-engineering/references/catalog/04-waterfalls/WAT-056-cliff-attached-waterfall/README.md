---
id: WAT-056
category: 04-waterfalls
source_title: "Cascade adossée à falaise"
english_alias: "Cliff attached waterfall"
source_type: "chute"
kind: Fall
priority: V2
status: Planned
---

# WAT-056 — Cascade adossée à falaise

**Alias anglais** Cliff attached waterfall · **Type** Fall · **Priorité** V2 · [Index](../../../index.md#wat-056)

Eau partiellement collée au substrat, écoulement de film et contacts de roche; pas de pénétration.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Paroi d’essai de 2–5 m avec variations de rugosité et de pente. Distinguer longueurs d’adhérence et de chute libre. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lier la surface GEO et épaisseur de film, ancrer débords aux aspérités compatibles et viser bassin au pied. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-141 Paroi de ravin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-141-ravine-wall-kit/README.md) · [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-009 Suintement de paroi](../../01-sources/WAT-009-rock-face-seepage/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Échantillonner le contact 3D avec les collisions. Animer filaments guidés, puis gouttes à deux zones de détachement. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Matériau de film local avec couche humide séparée et VFX aux détachements réellement visibles. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Rendre les zones plaquées par matériau à distance et garder les filets décollés visibles aux angles utiles.

## Contrôles et livrables

Contrôler coupe et masques en rasant, vérifier qu’aucune partie de lame visible ne traverse le support.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T26](../../../validation/scenarios.md#t26) · [T36](../../../validation/scenarios.md#t36) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
