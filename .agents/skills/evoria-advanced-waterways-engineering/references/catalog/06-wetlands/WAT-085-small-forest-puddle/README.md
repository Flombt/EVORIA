---
id: WAT-085
category: 06-wetlands
source_title: "Petite flaque forestière"
english_alias: "Small forest puddle"
source_type: "zone"
kind: WetlandZone
priority: V1
status: Planned
---

# WAT-085 — Petite flaque forestière

**Alias anglais** Small forest puddle · **Type** WetlandZone · **Priorité** V1 · [Index](../../../index.md#wat-085)

Dépression réelle, film d'eau et impacts de gouttes; s'assèche progressivement.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Dépression témoin de 0,2–0,8 m et profondeur centimétrique. Mesurer volume stocké et taux de retrait illustratif. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Trou de terrain conforme à altimétrie. Ruissellement d’entrée et pertes déclarés. Règle de requête Dry à disparition de l’eau libre. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-088 Lit humide sans eau libre](../WAT-088-wet-bed-with-no-free-water/README.md) · [WAT-115 Ondulations concentriques de pluie](../../09-water-effects/WAT-115-concentric-rain-ripples/README.md) · [WAT-134 Assèchement progressif](../../10-hydrologic-states/WAT-134-progressive-dry-down/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer quelques impacts et bords d’eau régressifs. Cadrer en macro à vitesse réelle, puis retirer le niveau en accéléré. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh local peu profond, reflet dynamique, rugosité humidité résiduelle et impacts liés à la pluie. Absorption faible sur petit trajet. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Fusionner les incidents proches en normals de gouttes. Retirer surface lorsque projetée sous seuil calibré.

## Contrôles et livrables

Vérifier emprise, reflet mobile, décroissance des impacts et persistance du sol humide après la disparition.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T12](../../../validation/scenarios.md#t12) · [T40](../../../validation/scenarios.md#t40) · [T47](../../../validation/scenarios.md#t47) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
