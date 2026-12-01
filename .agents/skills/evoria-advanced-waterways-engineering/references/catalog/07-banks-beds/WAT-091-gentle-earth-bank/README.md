---
id: WAT-091
category: 07-banks-beds
source_title: "Berge terreuse douce"
english_alias: "Gentle earth bank"
source_type: "interface"
kind: Bank
priority: V1
status: Planned
---

# WAT-091 — Berge terreuse douce

**Alias anglais** Gentle earth bank · **Type** Bank · **Priorité** V1 · [Index](../../../index.md#wat-091)

Profil de pente et bande humide selon niveau; raccord sans flottement du support ni couture d'eau.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupe de berge de 1–3 m au banc. Mesurer pente, cote du pied et limite de saturation aux niveaux bas/haut. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ligne de contact, datum et contrainte d’emprise sur l’asset terrain. Lier matière de sol approuvée et ajuster au niveau. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-152 Patch de rive roche-gravier-végétation](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-152-riparian-rock-gravel-vegetation-patch/README.md) · [WAT-063 Mare forestière peu profonde](../../05-standing-water/WAT-063-shallow-forest-pond/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un léger battement de cote et un cycle de séchage. Observer le pied et une coupe lisible à travers l’eau. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Contact par intersection niveau/sol et humidité temporelle, collider du terrain indépendant. Décliner pentes dans gabarit. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper petits reliefs et matériaux. Garder position du contour et continuité du contact.

## Contrôles et livrables

Mesurer contact du fond et berges, absence de trous et largeur humide à niveaux comparés.

Dans le `.blend`, prévoir profil de berge, emprise et masques de contact réutilisables, avec hôte de démonstration animé. Vérifier coupe de rive avant et après mouillage selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T32](../../../validation/scenarios.md#t32) · [T43](../../../validation/scenarios.md#t43) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
