---
id: WAT-099
category: 07-banks-beds
source_title: "Fond sableux à rides"
english_alias: "Rippled sandy bed"
source_type: "interface"
kind: Bed
priority: V2
status: Planned
---

# WAT-099 — Fond sableux à rides

**Alias anglais** Rippled sandy bed · **Type** Bed · **Priorité** V2 · [Index](../../../index.md#wat-099)

Rides du substrat orientées selon le régime, mouvement de sédiments optionnel et lent.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon de sable de 1–2 m à relief de rides relevé. Mesurer espacement, orientation avec flux et profondeur utile. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Placer selon régime et sédiment GEO. Lier coupe de lit et indiquer les limites de visibilité et de transport. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-130 Sable fin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-130-fine-sand/README.md) · [WAT-019 Ruisseau à lit sableux](../../02-streams/WAT-019-sand-bed-brook/README.md) · [WAT-123 Caustiques sous-marines](../../09-water-effects/WAT-123-dynamic-underwater-caustics/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer caustiques mobiles sur rides de fond fixes. Si le transport est activé, ajouter une vue de banc montrant une évolution lente documentée. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Matériau sableux, microrelief géométrique ou mappé et profil trouble indépendant. Donner orientation de dépôt et champ d’eau distincts. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire relief au bake à distance et conserver contraste de motifs optiques à l’échelle pertinente.

## Contrôles et livrables

Comparer en vue haute le vecteur de courant et la géométrie, puis vérifier que les caustiques se déplacent alors que le sable reste en place.

Dans le `.blend`, prévoir profil de fond ou traversée, références des solides et masque bathymétrique, avec hôte animé. Vérifier coupe, contacts et évolution optique au-dessus du fond selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T34](../../../validation/scenarios.md#t34) · [T43](../../../validation/scenarios.md#t43) · [T44](../../../validation/scenarios.md#t44) · [T55](../../../validation/scenarios.md#t55).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
