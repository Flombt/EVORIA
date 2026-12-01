---
id: WAT-136
category: 11-tides-estuaries
source_title: "Estran sableux à marée haute"
english_alias: "Sandy tidal flat at high tide"
source_type: "zone/état"
kind: WetlandZone
priority: Futur
status: Planned
---

# WAT-136 — Estran sableux à marée haute

**Alias anglais** Sandy tidal flat at high tide · **Type** WetlandZone · **Priorité** Futur · [Index](../../../index.md#wat-136)

Même géométrie, montée et recouvrement continus; connexion au niveau marin commun.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Même transect que WAT-135 avec cote de haute mer référencée au datum et profondeur sur les bancs. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Partager exactement le support, connecter la surface au niveau marin commun et borner les drains de retour éventuels. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-135 Estran sableux à marée basse](../WAT-135-sandy-tidal-flat-at-low-tide/README.md) · [WAT-144 Surcote météorologique](../WAT-144-meteorological-storm-surge/README.md) · [WAT-145 Mer côtière calme](../../12-marine/WAT-145-calm-coastal-sea/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer le recouvrement de bas en haut, puis petites vagues à vitesse réelle une fois le banc inondé. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface connectée et masque qui respecte relief, concurrence avec vagues et surcote en couches temporelles distinctes. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver emprise et homogénéité du niveau lors du regroupement de surface au loin.

## Contrôles et livrables

Vérifier identité du support et recouvrement continu, mesurer niveaux aux deux extrémités et absence de trou au port marin.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T52](../../../validation/scenarios.md#t52) · [T54](../../../validation/scenarios.md#t54) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
