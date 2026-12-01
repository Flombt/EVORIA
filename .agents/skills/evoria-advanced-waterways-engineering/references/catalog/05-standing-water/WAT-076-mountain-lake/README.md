---
id: WAT-076
category: 05-standing-water
source_title: "Lac de montagne"
english_alias: "Mountain lake"
source_type: "plan d'eau"
kind: Reservoir
priority: Futur
status: Planned
---

# WAT-076 — Lac de montagne

**Alias anglais** Mountain lake · **Type** Reservoir · **Priorité** Futur · [Index](../../../index.md#wat-076)

Berges rocheuses et profil thermique adapté, surface exposée au vent, éventuel gel saisonnier.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc rocheux d’un lac futur. Estimer cycle thermique, altitude, exposition et profondeur à partir du milieu choisi. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Rives rocheuses et seuil de sortie météo-hydrologique. Carte des zones abritées et favorables au gel partiel. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-072 Lac moyen](../WAT-072-medium-lake/README.md) · [WAT-132 Gel de bordure de lac](../../10-hydrologic-states/WAT-132-lake-shore-ice-formation/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer vagues de vent et zones abritées. Observer dans la timeline la formation de glace si autorisée dans le scénario de profil. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface native et configurations thermiques du fournisseur, roches liées. Le gel applique phase et masque de rive au même bassin. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Préserver niveau et glace principale. Simplifier la réflexion des rives éloignées et les vagues fines.

## Contrôles et livrables

Comparer courants faibles et rides selon vent, et en cas de gel relever le front et la cohérence de la phase liquide.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T47](../../../validation/scenarios.md#t47) · [T51](../../../validation/scenarios.md#t51) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
