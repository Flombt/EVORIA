---
id: WAT-019
category: 02-streams
source_title: "Ruisseau à lit sableux"
english_alias: "Sand bed brook"
source_type: "segment"
kind: Reach
priority: V2
status: Planned
---

# WAT-019 — Ruisseau à lit sableux

**Alias anglais** Sand bed brook · **Type** Reach · **Priorité** V2 · [Index](../../../index.md#wat-019)

Sable humide et rides submergées visibles; courant lent, turbidité distincte du matériau du fond.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon de chenal lent de 3–6 m. Mesurer les rides submergées du sable et fixer vitesse compatible avec le relief de lit choisi. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lier un support GEO sableux et une section mouillée indépendante. Entrée et sortie avec pente et niveau continus. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-129 Sable grossier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-129-coarse-sand/README.md) · [GEO-130 Sable fin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-130-fine-sand/README.md) · [WAT-099 Fond sableux à rides](../../07-banks-beds/WAT-099-rippled-sandy-bed/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer les advections de surface en gardant les rides de sable fixes. Comparer deux turbidités sur le même support. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Matériau sable PBR et profil diffusant réglé séparément. Variation du transport sédimentaire seulement si modèle partagé retenu. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Passer des rides géométriques au relief selon leur couverture écran. Garder la turbidité indépendante.

## Contrôles et livrables

Comparer deux observations à section et soleil constants. Vérifier qu’un changement de turbidité modifie la transmission et non les cartes du sable.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T04](../../../validation/scenarios.md#t04) · [T34](../../../validation/scenarios.md#t34) · [T43](../../../validation/scenarios.md#t43) · [T44](../../../validation/scenarios.md#t44).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
