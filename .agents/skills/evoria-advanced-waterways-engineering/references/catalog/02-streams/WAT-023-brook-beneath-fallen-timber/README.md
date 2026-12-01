---
id: WAT-023
category: 02-streams
source_title: "Ruisseau sous tronc tombé"
english_alias: "Brook beneath fallen timber"
source_type: "segment"
kind: Reach
priority: V2
status: Planned
---

# WAT-023 — Ruisseau sous tronc tombé

**Alias anglais** Brook beneath fallen timber · **Type** Reach · **Priorité** V2 · [Index](../../../index.md#wat-023)

Bois mort réutilisé, contournement du support, remous et éventuelle retenue selon obstruction.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de laboratoire sur tronc tombé à l’oblique. Forcer deux cotes et mesurer espace libre et éventuelle retenue en amont. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Tronc existant documenté, pivot indépendant et volume immergé significatif. Déclarer les coupes après les deux contournements. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-021 Ruisseau à lit rocheux](../WAT-021-bedrock-brook/README.md) · [WAT-089 Poche de stagnation derrière obstacle](../../06-wetlands/WAT-089-obstacle-slackwater-pocket/README.md) · [WAT-116 Remous derrière obstacle](../../09-water-effects/WAT-116-obstacle-eddy/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer remous et zones libres de surface, avec amont observé si le tronc retient une partie de l’eau. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Un collider simplifié et un champ évitent du VFX sur toute la largeur. Contact mouillé et reprise de mousse à l’aval selon énergie. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver le tronc, emprise et retenue au LOD de la rive. Regrouper les petites trajectoires.

## Contrôles et livrables

Vérifier les deux variantes de niveau, l’absence de pénétration et la présence de remous seulement là où l’obstacle contraint la veine.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T26](../../../validation/scenarios.md#t26) · [T27](../../../validation/scenarios.md#t27) · [T32](../../../validation/scenarios.md#t32).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
