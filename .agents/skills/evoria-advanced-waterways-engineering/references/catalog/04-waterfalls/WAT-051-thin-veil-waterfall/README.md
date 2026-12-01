---
id: WAT-051
category: 04-waterfalls
source_title: "Cascade en voile"
english_alias: "Thin veil waterfall"
source_type: "chute"
kind: Fall
priority: V2
status: Planned
---

# WAT-051 — Cascade en voile

**Alias anglais** Thin veil waterfall · **Type** Fall · **Priorité** V2 · [Index](../../../index.md#wat-051)

Lame fine semi-transparente se fragmentant en gouttes; contre-jour et absorption adaptés à l'épaisseur.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de lame mince de 1–3 m de hauteur expérimentale. Déduire l’épaisseur moyenne de Q, largeur et vitesse. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lèvre diffuse, ancrages de détachement, bassin et traceur de phase. Ne pas laisser un panneau fermer le vide visible. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-048 Cascade de 2 à 4 m](../WAT-048-two-to-four-metre-waterfall/README.md) · [WAT-121 Embruns et éclaboussures](../../09-water-effects/WAT-121-gravity-spray-and-splashes/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Simuler ou animer des bandes fines aux ouvertures variables. Observer contre-jour et profil avec plusieurs profondeurs dans la lame. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil optique de film variable et gouttelettes au bord. Éviter la saturation blanche et mesurer le rendu translucide de côté. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire nombre de bandes et préserver intermittence. Dégrader d’abord la diffraction fine et le spray.

## Contrôles et livrables

À même exposition, lire la paroi à travers plusieurs zones, vérifier fragmentation et impact, garder une épaisseur visible en profil.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T36](../../../validation/scenarios.md#t36) · [T40](../../../validation/scenarios.md#t40) · [T44](../../../validation/scenarios.md#t44).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
