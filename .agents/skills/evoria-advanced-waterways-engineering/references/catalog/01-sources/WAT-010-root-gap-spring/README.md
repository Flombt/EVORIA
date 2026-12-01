---
id: WAT-010
category: 01-sources
source_title: "Source sous racines"
english_alias: "Root gap spring"
source_type: "source"
kind: Source
priority: V1
status: Planned
---

# WAT-010 — Source sous racines

**Alias anglais** Root gap spring · **Type** Source · **Priorité** V1 · [Index](../../../index.md#wat-010)

Écoulement par un interstice du substrat près de racines existantes; aucune émission depuis le tissu végétal sans justification.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Interstice témoin sous une racine à quelques centimètres du sol. Relever section libre et portion du substrat saturée. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Source sous le substrat au voisinage des racines réemployées. Pivot sur le lit, port de sortie sous ou après l’arche. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-145 Berge érodée en coupe](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-145-cutbank-section/README.md) · [WAT-022 Ruisseau sous racines](../../02-streams/WAT-022-brook-under-exposed-roots/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Lier une racine approuvée, animer un mince filet sous l’arche et montrer en coupe les contacts humides du substrat. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Protéger l’intersection par masque solide, appliquer le film aux bons contacts et exposer l’état au propriétaire de la racine. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier les gouttes sous la canopée sans modifier la lame et les contacts visibles.

## Contrôles et livrables

Vérifier en latéral que l’eau part d’un interstice du sol et laisse la collision racinaire indépendante.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T26](../../../validation/scenarios.md#t26) · [T27](../../../validation/scenarios.md#t27) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
