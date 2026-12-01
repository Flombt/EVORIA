---
id: WAT-022
category: 02-streams
source_title: "Ruisseau sous racines"
english_alias: "Brook under exposed roots"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-022 — Ruisseau sous racines

**Alias anglais** Brook under exposed roots · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-022)

Obstacles racinaires approuvés créant des déviations locales; vérifier volume libre et écoulement sous les arches.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc autour d’une arche avec profondeur et tirant d’air mesurés. Faire varier la cote sans dépasser l’enveloppe de racine déclarée. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Racines réutilisées, collisions solides et champ d’eau séparés. Ajuster les sections, y compris les espaces de passage sous les arches. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-145 Berge érodée en coupe](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-145-cutbank-section/README.md) · [WAT-010 Source sous racines](../../01-sources/WAT-010-root-gap-spring/README.md) · [WAT-116 Remous derrière obstacle](../../09-water-effects/WAT-116-obstacle-eddy/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Construire un masque 3D de volume libre et observer la divergence d’un traceur au contact. Montrer une coupe de l’arche au niveau haut. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Courant spatial et bande humide sur les portions immergées. LOD des microcollisions découplé du mouvement général. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Limiter les petites collisions racinaires, garder l’arche et les points d’appui au changement de détail.

## Contrôles et livrables

Comparer obstacle actif et retiré, détecter toute traversée du bois et mesurer le débit total.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T26](../../../validation/scenarios.md#t26) · [T27](../../../validation/scenarios.md#t27) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
