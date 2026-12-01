---
id: WAT-059
category: 04-waterfalls
source_title: "Cascade entre deux blocs"
english_alias: "Waterfall between boulders"
source_type: "chute"
kind: Fall
priority: V1
status: Planned
---

# WAT-059 — Cascade entre deux blocs

**Alias anglais** Waterfall between boulders · **Type** Fall · **Priorité** V1 · [Index](../../../index.md#wat-059)

Passage étroit, impacts asymétriques sur les faces, sortie vers bassin commun.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Passage étroit de 0,35–0,9 m en essai, blocs à géométrie asymétrique. Positionner impacts et zones inondées. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer les deux solides dans le lit, garder un volume libre et orienter vers un bassin commun et un port aval. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-086 Bloc de rivière émoussé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-086-rounded-river-boulder/README.md) · [WAT-062 Bassin de réception de cascade](../WAT-062-waterfall-plunge-pool/README.md) · [WAT-119 Écume d'impact de chute](../../09-water-effects/WAT-119-waterfall-impact-foam/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Faire un petit domaine d’impact de côtés. Observer le jet oblique et les deux contacts distincts avec les faces. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Lame locale et particules pilotées par points d’impact. Humidifier le bloc plus sollicité selon l’état. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder masses principales et dissymétrie. Réunir les petits éclats au lointain sans déplacer l’impact.

## Contrôles et livrables

Traquer les contacts avant et après changement de débit, vérifier absence de pénétration et que le bassin récupère le débit.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T26](../../../validation/scenarios.md#t26) · [T36](../../../validation/scenarios.md#t36) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
