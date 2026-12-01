---
id: WAT-094
category: 07-banks-beds
source_title: "Berge sableuse"
english_alias: "Sandy bank interface"
source_type: "interface"
kind: Bank
priority: V2
status: Planned
---

# WAT-094 — Berge sableuse

**Alias anglais** Sandy bank interface · **Type** Bank · **Priorité** V2 · [Index](../../../index.md#wat-094)

Pente faible, limite d'humidité graduée et traces de petites vagues; pas de bord parfaitement droit.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Bande à pente faible de 0,7–3 m en essai. Donner le gradient humide et l’amplitude des petites ondes de rive. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Adapter la ligne au relief irrégulier. Associer compatibilité sédimentaire et niveau en amont et aval. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-129 Sable grossier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-129-coarse-sand/README.md) · [GEO-130 Sable fin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-130-fine-sand/README.md) · [WAT-099 Fond sableux à rides](../WAT-099-rippled-sandy-bed/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer humidification et petites vagues de bord sans déplacer le profil de sable. Observer le bord de biais pour révéler les répétitions. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Calculer mouillé/sec sur la cote et sur le temps de contact. Profil optique distinct du sable clair. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire rides granulaires à distance, garder l’irrégularité du trait mouillé.

## Contrôles et livrables

Contrôler le gradient de luminance humide, les cotes et l’absence de bord rigide apparent au passage d’une onde.

Dans le `.blend`, prévoir profil de berge, emprise et masques de contact réutilisables, avec hôte de démonstration animé. Vérifier coupe de rive avant et après mouillage selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T35](../../../validation/scenarios.md#t35) · [T40](../../../validation/scenarios.md#t40) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
