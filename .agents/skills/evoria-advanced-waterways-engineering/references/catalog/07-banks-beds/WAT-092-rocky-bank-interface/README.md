---
id: WAT-092
category: 07-banks-beds
source_title: "Berge rocheuse"
english_alias: "Rocky bank interface"
source_type: "interface"
kind: Bank
priority: V1
status: Planned
---

# WAT-092 — Berge rocheuse

**Alias anglais** Rocky bank interface · **Type** Bank · **Priorité** V1 · [Index](../../../index.md#wat-092)

Roches approuvées, surface mouillée sur la ligne d'eau et zone d'impact du courant.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupe de 2–5 m avec différents pans de roche en appui. Relever zones d’impact et d’ombre qui modulent le mouillage. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lignes de contact entre roches d’ID GEO et emprise d’eau. Les collisions restent sur la rive solide. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [GEO-152 Patch de rive roche-gravier-végétation](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-152-riparian-rock-gravel-vegetation-patch/README.md) · [WAT-068 Bassin rocheux naturel](../../05-standing-water/WAT-068-natural-rock-basin/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer les rides et contacts alternés sur trois surfaces orientées. Montrer les roches au-dessus et dessous de la cote. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Appliquer profil humide, normales du support et reflets dynamiques de l’eau, avec petit effet d’impact conditionnel. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier emprise de collision et géométrie des petites fractures en gardant volume et contacts.

## Contrôles et livrables

À deux niveaux, vérifier que les surfaces mouillées suivent le relief réel et que les reflets varient avec l’éclairage.

Dans le `.blend`, prévoir profil de berge, emprise et masques de contact réutilisables, avec hôte de démonstration animé. Vérifier coupe de rive avant et après mouillage selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T26](../../../validation/scenarios.md#t26) · [T40](../../../validation/scenarios.md#t40) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
