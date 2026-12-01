---
id: WAT-084
category: 06-wetlands
source_title: "Marge à joncs"
english_alias: "Rush fringe"
source_type: "zone"
kind: WetlandZone
priority: V1
status: Planned
---

# WAT-084 — Marge à joncs

**Alias anglais** Rush fringe · **Type** WetlandZone · **Priorité** V1 · [Index](../../../index.md#wat-084)

Peuplement discontinu près du niveau d'eau, zones abritées et reflet des tiges.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Bande irrégulière d’environ 0,3–1,5 m de large comme cas. Relever seuils de peuplement, protection du vent et cote saisonnière. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Joncs approuvés sur supports adaptés. Distinguer pieds émergents et bord noyé lors de la hausse. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-juncus-effusus · Juncus effusus](../../../../../evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-juncus-effusus.md) · [WAT-079 Marais d'eau douce](../WAT-079-freshwater-marsh/README.md) · [WAT-096 Berge végétalisée basse](../../07-banks-beds/WAT-096-low-vegetated-bank/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer balancement et reflets interrompus dans les trouées. Observer une coupe lors de léger changement de niveau. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Module d’ancrage et contact eau, vent/flexion localisés. Variantes de densité guidées par habitat et gabarit. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper groupes à distance en gardant la discontinuité de la lisière. Réduire reflets les plus fins.

## Contrôles et livrables

Vérifier l’absence de tiges flottantes, zones d’eau libre et amplitude indépendante de la plante et de la surface.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T42](../../../validation/scenarios.md#t42) · [T47](../../../validation/scenarios.md#t47) · [T48](../../../validation/scenarios.md#t48) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
