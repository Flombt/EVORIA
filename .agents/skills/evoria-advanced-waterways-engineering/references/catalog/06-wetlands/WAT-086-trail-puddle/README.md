---
id: WAT-086
category: 06-wetlands
source_title: "Flaque de sentier"
english_alias: "Trail puddle"
source_type: "zone"
kind: WetlandZone
priority: V1
status: Planned
---

# WAT-086 — Flaque de sentier

**Alias anglais** Trail puddle · **Type** WetlandZone · **Priorité** V1 · [Index](../../../index.md#wat-086)

Contours adaptés aux rigoles et au tassement, profondeur faible et ruissellement possible.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Flaque témoignant de tassement, 0,3–1,5 m de long. Relever sections des rigoles, cotes de débordement et profondeur. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Raccorder dépression aux rigoles du sentier. Distinguer stagnation dans les creux et écoulement dans une trace ouverte. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-030 Rigole de ruissellement](../../02-streams/WAT-030-runoff-rill/README.md) · [WAT-085 Petite flaque forestière](../WAT-085-small-forest-puddle/README.md) · [WAT-129 Débordement de bassin](../../10-hydrologic-states/WAT-129-reservoir-overflow-state/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer impact de pluie et petit flux latéral quand la cote atteint la rigole. Coupe montrant son bord de sol tassé. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil de flaque découpée et eau locale, contact humide et variation d’emprise. Laisser le collider solide du chemin. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver silhouette des ornières et le seuil du drain. Réduire précision des gouttes et des reflets hors macro.

## Contrôles et livrables

Faire varier la pluie et valider absence de plateau flottant, temps de déversement et continuité de la rigole.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T09](../../../validation/scenarios.md#t09) · [T25](../../../validation/scenarios.md#t25) · [T47](../../../validation/scenarios.md#t47) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
