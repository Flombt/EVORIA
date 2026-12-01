---
id: WAT-052
category: 04-waterfalls
source_title: "Cascade en rideau large"
english_alias: "Wide curtain waterfall"
source_type: "chute"
kind: Fall
priority: V2
status: Planned
---

# WAT-052 — Cascade en rideau large

**Alias anglais** Wide curtain waterfall · **Type** Fall · **Priorité** V2 · [Index](../../../index.md#wat-052)

Lèvre horizontale ou irrégulière, variation latérale du débit et volume d'air entraîné.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de lèvre large de 3–7 m. Consigner un profil latéral de débit et différentes épaisseurs/ruptures de couverture. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Provenance du seuil, largeur haute plus grande, emprise et air entraîné vers un bassin de capacité adaptée. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-062 Bassin de réception de cascade](../WAT-062-waterfall-plunge-pool/README.md) · [WAT-119 Écume d'impact de chute](../../09-water-effects/WAT-119-waterfall-impact-foam/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer plusieurs bandes liées, simuler points fragmentés et impacts groupés non synchrones. Tester vue latérale d’un bord de rideau. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Géométrie continue et bandes locales, VFX poolé, lumière réfractée et prise en compte de l’overdraw des couches. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper coupons et particules par zones plutôt que répéter la simulation par bande.

## Contrôles et livrables

Comparer la couverture à trois coupes de largeur et l’absence de plat opaque ou répétition identique des bandes.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T36](../../../validation/scenarios.md#t36) · [T40](../../../validation/scenarios.md#t40) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
