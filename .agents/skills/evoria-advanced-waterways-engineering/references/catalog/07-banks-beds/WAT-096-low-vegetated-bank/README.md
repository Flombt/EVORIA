---
id: WAT-096
category: 07-banks-beds
source_title: "Berge végétalisée basse"
english_alias: "Low vegetated bank"
source_type: "interface"
kind: Bank
priority: V1
status: Planned
---

# WAT-096 — Berge végétalisée basse

**Alias anglais** Low vegetated bank · **Type** Bank · **Priorité** V1 · [Index](../../../index.md#wat-096)

Gradients d'humidité, placement de plantes validées et zones d'eau libre.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Marge de 1–3 m de large sur banc de rive basse. Définir gradient sec/humide/immergé, coupes et espaces d’eau libre. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Planter seulement depuis les contraintes du taxon et positions approuvées. Les zones de végétation et l’interface d’eau sont des données séparées. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-152 Patch de rive roche-gravier-végétation](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-152-riparian-rock-gravel-vegetation-patch/README.md) · [WAT-083 Roselière inondée](../../06-wetlands/WAT-083-flooded-reedbed/README.md) · [WAT-084 Marge à joncs](../../06-wetlands/WAT-084-rush-fringe/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer tiges, vent et rides. Observer avec un niveau normal et un niveau haut qui noie certaines bases. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Instances de végétation, eau et sol indépendants, masque d’humidité, interactions de tiges selon leur classe. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Répartir densité et animation par lots. Conserver variations de silhouette et ouvertures du bord de rive.

## Contrôles et livrables

Vérifier ancrage et compatibilité d’habitat de chaque placement. Prouver la rétraction de la zone humide au bon rythme.

Dans le `.blend`, prévoir profil de berge, emprise et masques de contact réutilisables, avec hôte de démonstration animé. Vérifier coupe de rive avant et après mouillage selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T42](../../../validation/scenarios.md#t42) · [T48](../../../validation/scenarios.md#t48) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
