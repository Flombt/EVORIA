---
id: WAT-055
category: 04-waterfalls
source_title: "Cascade libre en surplomb"
english_alias: "Free overhang waterfall"
source_type: "chute"
kind: Fall
priority: V2
status: Planned
---

# WAT-055 — Cascade libre en surplomb

**Alias anglais** Free overhang waterfall · **Type** Fall · **Priorité** V2 · [Index](../../../index.md#wat-055)

Détachement de la lame et trajectoire balistique, arrière du rideau visible sans plan opaque.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de surplomb de 1–3 m verticaux. Fixer vitesse de sortie et vérifier la trajectoire selon `x≈v₀t` et la hauteur libre locale. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrer détachement à la lèvre, espace d’air arrière et bassin avec sortie. Aucune paroi de support derrière la lame libre. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-048 Cascade de 2 à 4 m](../WAT-048-two-to-four-metre-waterfall/README.md) · [WAT-121 Embruns et éclaboussures](../../09-water-effects/WAT-121-gravity-spray-and-splashes/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer frontière de lame et fragmentations en vue arrière et latérale. Comparer portées au modèle idéal puis aux mesures. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh fin réellement volumique ou cache limité, refraction double face qualifiée, gouttelettes et impact pilotés par élévation. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder angle et décollement de lame, réduire projections fines. Un plan de fond est hors gabarit.

## Contrôles et livrables

Mesurer la séparation à plusieurs hauteurs, la continuité optique en vue arrière et le synchronisme du pied.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T26](../../../validation/scenarios.md#t26) · [T36](../../../validation/scenarios.md#t36) · [T46](../../../validation/scenarios.md#t46).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
