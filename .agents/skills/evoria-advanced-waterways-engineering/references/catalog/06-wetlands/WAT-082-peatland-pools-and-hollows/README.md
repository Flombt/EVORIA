---
id: WAT-082
category: 06-wetlands
source_title: "Tourbière et gouilles"
english_alias: "Peatland pools and hollows"
source_type: "zone"
kind: WetlandZone
priority: Futur
status: Planned
---

# WAT-082 — Tourbière et gouilles

**Alias anglais** Peatland pools and hollows · **Type** WetlandZone · **Priorité** Futur · [Index](../../../index.md#wat-082)

Petites cuvettes, eau organique et sphaignes compatibles; couleurs et propriétés validées par biome.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Battements de cote de petites gouilles de 0,3–2 m à tester. Choisir milieu tourbeux, botanique et profil organique selon observations. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Entités de cuvette distinctes et sol tourbeux approuvé. Déclarer les échanges lents et les surfaces toujours humides. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-138 Tourbe](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-138-peat/README.md) · [WAT-065 Mare à litière immergée](../../05-standing-water/WAT-065-leaf-litter-pond/README.md) · [WAT-079 Marais d'eau douce](../WAT-079-freshwater-marsh/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer plusieurs reflets doux et les variations de bord. Montrer les cuvettes et les mousses compatibles sans noyer toute la tourbe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Patchs d’eau organique et masque de saturation séparé. Turbidité due à des conditions observées et calibrage selon profondeur. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper microcuvettes en rendu lointain avec coutures contrôlées. Conserver végétation et niveaux individuels pour les requêtes.

## Contrôles et livrables

Mesurer contraste d’une cuvette et le signe des échanges, valider provenance des modèles de sphaignes et absence d’eau libre hors emprise.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T44](../../../validation/scenarios.md#t44) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
