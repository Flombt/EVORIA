---
id: WAT-083
category: 06-wetlands
source_title: "Roselière inondée"
english_alias: "Flooded reedbed"
source_type: "zone"
kind: WetlandZone
priority: V1
status: Planned
---

# WAT-083 — Roselière inondée

**Alias anglais** Flooded reedbed · **Type** WetlandZone · **Priorité** V1 · [Index](../../../index.md#wat-083)

Tiges émergentes, rides amorties, courant faible; variation de densité sans collisions par tige.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Zone de roseaux de 3–12 m témoin. Relever densités, hauteur d’eau et variation du vent entre l’intérieur et la lisière. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Plantes émergentes réemployées, ancrages au fond, petites zones libres. Ne pas ajouter de collider rigide par tige. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-phragmites-australis · Phragmites australis](../../../../../evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-phragmites-australis.md) · [WAT-079 Marais d'eau douce](../WAT-079-freshwater-marsh/README.md) · [WAT-084 Marge à joncs](../WAT-084-rush-fringe/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer amortissement des rides sous densité et tiges en brise. Vue fixe montrant eau ouverte puis lisière de peuplement. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Instancing des tiges et champ amorti, fond et eau séparés. Exposer profondeur et vent à l’interface de végétation. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Densité et déformation par lots. Conserver macro-lisières et zones d’eau libre.

## Contrôles et livrables

Mesurer différence d’amplitude et mouvement de reflet selon densité, et vérifier ancrage et croissance de bordure.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T47](../../../validation/scenarios.md#t47) · [T48](../../../validation/scenarios.md#t48) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
