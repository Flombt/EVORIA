---
id: WAT-135
category: 11-tides-estuaries
source_title: "Estran sableux à marée basse"
english_alias: "Sandy tidal flat at low tide"
source_type: "zone/état"
kind: WetlandZone
priority: Futur
status: Planned
---

# WAT-135 — Estran sableux à marée basse

**Alias anglais** Sandy tidal flat at low tide · **Type** WetlandZone · **Priorité** Futur · [Index](../../../index.md#wat-135)

Zone découverte selon niveau astronomique et topographie, sable humide et petits chenaux.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Transect d’estran à pente douce et deux cotes autour des premiers bancs. Mesurer emprise, drainage et profondeur des chenaux résiduels. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Partager le terrain de WAT-136 et le datum régional. Exposer lignes émergées et stocks résiduels. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-130 Sable fin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-130-fine-sand/README.md) · [WAT-136 Estran sableux à marée haute](../WAT-136-sandy-tidal-flat-at-high-tide/README.md) · [WAT-138 Mare de marée isolée](../WAT-138-isolated-tide-pool/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer le retrait en accéléré puis remonter les derniers filets à point de vue fixe et à vitesse réelle. Révéler les contacts humides de sable. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Carte de recouvrement par hauteur et connexions. Garder du film et du drainage où le relief le justifie, avec profil marin distinct. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Regrouper petits chenaux et ralentir mises à jour de la cote globale en conservant interpolation locale.

## Contrôles et livrables

Comparer contours à plusieurs niveaux et humidité du même substrat après retrait. Les poches isolées restent mesurées.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T50](../../../validation/scenarios.md#t50) · [T52](../../../validation/scenarios.md#t52) · [T54](../../../validation/scenarios.md#t54) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
