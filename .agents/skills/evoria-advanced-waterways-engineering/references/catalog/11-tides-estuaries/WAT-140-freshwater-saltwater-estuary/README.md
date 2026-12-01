---
id: WAT-140
category: 11-tides-estuaries
source_title: "Estuaire à mélange eau douce/salée"
english_alias: "Freshwater saltwater estuary"
source_type: "jonction"
kind: Junction
priority: Futur
status: Planned
---

# WAT-140 — Estuaire à mélange eau douce/salée

**Alias anglais** Freshwater saltwater estuary · **Type** Junction · **Priorité** Futur · [Index](../../../index.md#wat-140)

Apport fluvial et niveau marin, mélange simplifié, turbidité et salinité documentées.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de tangage de niveau et mélange en chenal. Mesurer apports douce/salée, densité et quantité de traceur. Justifier un ou deux niveaux de stratification. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Port fluvial, frontière marine bidirectionnelle et domaine où deux masses se mélangent. Attribuer datum et conditions aux limites. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-124 Front de mélange de turbidité](../../09-water-effects/WAT-124-turbidity-mixing-front/README.md) · [WAT-139 Chenaux de marée](../WAT-139-reversing-tidal-channel/README.md) · [WAT-145 Mer côtière calme](../../12-marine/WAT-145-calm-coastal-sea/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer traceur d’eau douce et d’eau salée selon marée montante et descendante. Inspecter en coupe et de dessus. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Transport de traceur et paramètres d’optique, représentation 1D, 2D ou stratifiée si les données l’exigent. Rendu de surface cohérent avec les zones du mélange. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Privilégier des profils agrégés au grand paysage en gardant éventuelle stratification visible de près.

## Contrôles et livrables

Tester bilan de volume et de traceur, différence de turbidité et débit entrant/sortant à deux phases.

Dans le `.blend`, prévoir profil de partage ou de mélange avec ports internes et externes, versions et régime limite. Vérifier flux signés et observation de la jonction dans la vue 3D selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T06](../../../validation/scenarios.md#t06) · [T44](../../../validation/scenarios.md#t44) · [T53](../../../validation/scenarios.md#t53) · [T54](../../../validation/scenarios.md#t54).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
