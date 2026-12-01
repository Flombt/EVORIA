---
id: WAT-053
category: 04-waterfalls
source_title: "Cascade à plusieurs filets"
english_alias: "Multi strand waterfall"
source_type: "chute"
kind: Fall
priority: V1
status: Planned
---

# WAT-053 — Cascade à plusieurs filets

**Alias anglais** Multi strand waterfall · **Type** Fall · **Priorité** V1 · [Index](../../../index.md#wat-053)

Séparation par reliefs puis réunion dans le bassin; pas de duplication du débit de la source.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Trois filets témoins et une zone sèche entre certains. Fixer loi de partage à partir des reliefs et suivre les Q de chaque veine. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Un apport nominal se divise sur la lèvre, se rejoint dans le bassin et sort au port aval. Conserver les volumes de séparation. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-047 Cascade basse sur seuil](../WAT-047-low-bedrock-waterfall/README.md) · [WAT-062 Bassin de réception de cascade](../WAT-062-waterfall-plunge-pool/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer des trajectoires distinctes et mesurer le temps d’impact de chaque filet. Observer où deux trajectoires se réunissent. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Un profil de débit partagé alimente les bandes, épaisseurs et impacts locaux. Conserver la différence de phase au bassin. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier à deux ou trois noyaux visibles selon niveau, tout en gardant la séparation principale.

## Contrôles et livrables

Vérifier la somme des débits de filet, largeur sèche, immersion du pied et sortie commune.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T07](../../../validation/scenarios.md#t07) · [T21](../../../validation/scenarios.md#t21) · [T36](../../../validation/scenarios.md#t36) · [T37](../../../validation/scenarios.md#t37).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
