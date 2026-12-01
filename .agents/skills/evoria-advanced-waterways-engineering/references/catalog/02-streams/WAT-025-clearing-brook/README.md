---
id: WAT-025
category: 02-streams
source_title: "Ruisseau de clairière"
english_alias: "Clearing brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-025 — Ruisseau de clairière

**Alias anglais** Clearing brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-025)

Berges basses et herbe, variation de reflets selon ciel ouvert; pas de couleur solaire précalculée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Environ 4–10 m de chenal en plan témoin avec marges herbeuses et ouvertures de ciel. Caler largeur et profondeur avec la coupe du réseau. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ports au profil du ruisseau, emprise de marge humide et hauteur libre des herbes selon habitats autorisés. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-152 Patch de rive roche-gravier-végétation](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-152-riparian-rock-gravel-vegetation-patch/README.md) · [WAT-096 Berge végétalisée basse](../../07-banks-beds/WAT-096-low-vegetated-bank/README.md) · [WAT-114 Ondes de vent de petit plan d'eau](../../09-water-effects/WAT-114-small-waterbody-wind-waves/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Faire une animation identique sous ciel ouvert et couvert. Observer les transitions de rive et rides locales en légère brise. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Réflexion dynamique du ciel et ripple selon vent partagé, herbes et gazon réemployés. Mouillage séparé de la pousse. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire densité de végétation et couches de reflet selon distance, garder les trouées d’eau.

## Contrôles et livrables

À cadrage fixe, changer la lumière sans changer matériau, vérifier cotes et visibilité des bords au raccord.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T17](../../../validation/scenarios.md#t17) · [T40](../../../validation/scenarios.md#t40) · [T42](../../../validation/scenarios.md#t42) · [T47](../../../validation/scenarios.md#t47).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
