---
id: WAT-017
category: 02-streams
source_title: "Virage droit de ruisseau"
english_alias: "Right brook bend"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-017 — Virage droit de ruisseau

**Alias anglais** Right brook bend · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-017)

Variante asymétrique avec racines et galets issus du catalogue; continuité des coordonnées d'écoulement.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Courbe droite à 40° en essai et appuis asymétriques documentés. Mesurer la variation de la section près d’une racine naturelle. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Rive droite et point haut de rive explicités. L’ancrage racinaire libère l’intervalle utile à la poussée latérale. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-077 Petit galet siliceux](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [WAT-013 Ruisseau droit peu profond](../WAT-013-shallow-straight-brook/README.md) · [WAT-022 Ruisseau sous racines](../WAT-022-brook-under-exposed-roots/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Ajuster les coupes autour du support racinaire et aligner la distance cumulative d’UV aux deux extrémités. Animer un traceur autour de la racine. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ paramétrique courbé avec ralentissement local justifié. Matériaux extraits de la version existante et états de mouillage sur la racine. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper traceurs et réduire le relief hors contacts. Garder les ouvertures de rive.

## Contrôles et livrables

Comparer les coordonnées de courant et la normale de raccord avec le droit, vérifier la zone de recirculation éventuelle.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T18](../../../validation/scenarios.md#t18) · [T26](../../../validation/scenarios.md#t26) · [T27](../../../validation/scenarios.md#t27) · [T32](../../../validation/scenarios.md#t32).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
