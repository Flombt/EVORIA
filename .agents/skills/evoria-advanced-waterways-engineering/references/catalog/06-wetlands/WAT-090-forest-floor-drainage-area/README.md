---
id: WAT-090
category: 06-wetlands
source_title: "Zone de drainage de sous-bois"
english_alias: "Forest floor drainage area"
source_type: "zone"
kind: WetlandZone
priority: V2
status: Planned
---

# WAT-090 — Zone de drainage de sous-bois

**Alias anglais** Forest floor drainage area · **Type** WetlandZone · **Priorité** V2 · [Index](../../../index.md#wat-090)

Microchenaux et infiltration simplifiée, activation lors d'apports; bilan avec hydrologie de bassin.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de quelques mètres carrés avec pluie uniforme. Établir aire contributive et fraction efficace pour chaque microchenal. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Brancher rigoles et pertes d’infiltration sur le bassin correct. Une zone d’apport n’est attribuée qu’une fois. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-030 Rigole de ruissellement](../../02-streams/WAT-030-runoff-rill/README.md) · [WAT-085 Petite flaque forestière](../WAT-085-small-forest-puddle/README.md) · [WAT-130 Ruissellement après pluie](../../10-hydrologic-states/WAT-130-delayed-rainfall-runoff/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer plusieurs rigoles qui apparaissent par séquence, se rejoignent puis sèchent. Montrer la réponse sous abri forestier. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface locale, mouillage et débit agrégé à pas lent, effets d’impact dépendant de l’abri partagé. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper rigoles sous-pixel et mises à jour par cellules, garder bilan et sortie compatibles.

## Contrôles et livrables

Mesurer délai entre pluie et arrivée, répartition de pertes, cheminement selon pente et volume à la sortie.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T10](../../../validation/scenarios.md#t10) · [T12](../../../validation/scenarios.md#t12) · [T34](../../../validation/scenarios.md#t34) · [T47](../../../validation/scenarios.md#t47).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
