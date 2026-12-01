---
id: WAT-060
category: 04-waterfalls
source_title: "Cascade sous racines"
english_alias: "Waterfall beneath roots"
source_type: "chute"
kind: Fall
priority: V2
status: Planned
---

# WAT-060 — Cascade sous racines

**Alias anglais** Waterfall beneath roots · **Type** Fall · **Priorité** V2 · [Index](../../../index.md#wat-060)

Petite chute au contact de racines exposées, ruissellement et éclaboussures locales.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Petite marche et tirant d’air sous les racines, par exemple 0,4 m de chute en banc. Noter flexions éventuelles et zones d’appui. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Utiliser racines exposées du catalogue et un support solide. Désigner les sections, une marge humide et un port après l’impact. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-145 Berge érodée en coupe](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-145-cutbank-section/README.md) · [WAT-022 Ruisseau sous racines](../../02-streams/WAT-022-brook-under-exposed-roots/README.md) · [WAT-047 Cascade basse sur seuil](../WAT-047-low-bedrock-waterfall/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer gouttes sur racine et débit de la petite lame principale. Montrer la coupe dans l’arche et l’écume au pied. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Matériau humide sur racine selon fournisseur, film et effets liés au domaine de mouvement. Collisions des racines distinctes. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier gouttes et microfilm hors gros plan tout en gardant les appuis et la séparation eau/bois.

## Contrôles et livrables

Comparer niveau bas et nominal, vérifier contact de lame, zone d’éclaboussure et pivot/raccord sans déformation de racine.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T26](../../../validation/scenarios.md#t26) · [T27](../../../validation/scenarios.md#t27) · [T36](../../../validation/scenarios.md#t36).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
