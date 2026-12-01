---
id: WAT-101
category: 07-banks-beds
source_title: "Plage lacustre"
english_alias: "Lakeshore beach interface"
source_type: "interface"
kind: Bank
priority: V2
status: Planned
---

# WAT-101 — Plage lacustre

**Alias anglais** Lakeshore beach interface · **Type** Bank · **Priorité** V2 · [Index](../../../index.md#wat-101)

Transition eau peu profonde vers sol sec, animation de petites vagues et bande mouillée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Pente témoin de plage avec transect sec vers immergé de 3–10 m. Relever gradient, run-up et retrait mesurés ou mis en scène. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Raccorder profil de plage au niveau du plan d’eau et au relief. Les petites vagues peuvent accéder à la zone humide mobile. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-130 Sable fin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-130-fine-sand/README.md) · [WAT-071 Petit lac forestier](../../05-standing-water/WAT-071-small-forest-lake/README.md) · [WAT-094 Berge sableuse](../WAT-094-sandy-bank-interface/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer ondes sur pente, avancée et recul avec dépôt fixe. Suivre la zone de mouillage en vue latérale. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface ou mesh local sur liaison du lac, masques de bande de rive, animation et caustiques contrôlées aux petites profondeurs. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire détails de retrait lointain, conserver géométrie et contraste de la plage selon distance.

## Contrôles et livrables

Comparer la ligne humide après la vague et au repos, mesurer profondeur locale et absence de déferlement marin artificiel.

Dans le `.blend`, prévoir profil de berge, emprise et masques de contact réutilisables, avec hôte de démonstration animé. Vérifier coupe de rive avant et après mouillage selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T35](../../../validation/scenarios.md#t35) · [T50](../../../validation/scenarios.md#t50) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
