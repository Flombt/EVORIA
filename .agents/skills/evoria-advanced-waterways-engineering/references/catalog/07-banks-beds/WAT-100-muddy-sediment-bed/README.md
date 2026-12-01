---
id: WAT-100
category: 07-banks-beds
source_title: "Fond vaseux"
english_alias: "Muddy sediment bed"
source_type: "interface"
kind: Bed
priority: V2
status: Planned
---

# WAT-100 — Fond vaseux

**Alias anglais** Muddy sediment bed · **Type** Bed · **Priorité** V2 · [Index](../../../index.md#wat-100)

Sédiments fins, turbidité lors de perturbations et contact progressif avec végétation.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc calme de quelques mètres avec couche meuble. Fixer taux ou amplitude de remise en suspension illustratif et observer profondeur et turbidité. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Emprise du dépôt compatible avec faible courant. Lier géologie et bord de végétation. L’impact de perturbation possède un ancrage. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-132 Vase organique](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-132-organic-mud/README.md) · [WAT-075 Lac trouble riche en particules](../../05-standing-water/WAT-075-turbid-lake-optics/README.md) · [WAT-124 Front de mélange de turbidité](../../09-water-effects/WAT-124-turbidity-mixing-front/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un nuage de turbidité qui se forme après une perturbation et se dissipe. Montrer un témoin sans impact au même niveau. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Masque de dépôt statique, champ de concentration local avec taux de dissipation. Déclarer approximation du dépôt ou transport si modélisé. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Fusionner petits nuages à distance. Préserver la différence claire/trouble autour du point d’impact.

## Contrôles et livrables

Mesurer durée du panache et visibilité au fond, vérifier retour au niveau prévu sans déplacer le matériau de fond.

Dans le `.blend`, prévoir profil de fond ou traversée, références des solides et masque bathymétrique, avec hôte animé. Vérifier coupe, contacts et évolution optique au-dessus du fond selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T37](../../../validation/scenarios.md#t37) · [T43](../../../validation/scenarios.md#t43) · [T44](../../../validation/scenarios.md#t44) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
