---
id: WAT-049
category: 04-waterfalls
source_title: "Cascade en marches"
english_alias: "Stepped waterfall"
source_type: "chute"
kind: Fall
priority: V1
status: Planned
---

# WAT-049 — Cascade en marches

**Alias anglais** Stepped waterfall · **Type** Fall · **Priorité** V1 · [Index](../../../index.md#wat-049)

Plusieurs ressauts et bassins intermédiaires, bilan du débit et dissipation à chaque impact.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de travail à 3 marches de hauteur et largeur inégales. Mesurer stockage intermédiaire et bilan après chaque impact. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Un port amont, un aval. Les niveaux de marches sont des interfaces internes. Réappuyer chaque seuil sur support GEO. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-047 Cascade basse sur seuil](../WAT-047-low-bedrock-waterfall/README.md) · [WAT-062 Bassin de réception de cascade](../WAT-062-waterfall-plunge-pool/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer les trois seuils avec débits liés. Déphaser les impacts physiquement et montrer des volumes de réception distincts. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Combiner plusieurs petites lames avec bassins internes, champ continu entre modules et émissions par perte d’énergie. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Mutualiser matériaux et pool de gouttes, garder les silhouettes de marches jusqu’au LOD lointain.

## Contrôles et livrables

Tracer le débit après chaque stockage et vérifier la concordance temps de trajet/impact sur une coupe fixe.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T21](../../../validation/scenarios.md#t21) · [T36](../../../validation/scenarios.md#t36) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
