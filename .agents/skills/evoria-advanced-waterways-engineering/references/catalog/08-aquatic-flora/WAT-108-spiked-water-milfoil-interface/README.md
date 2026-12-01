---
id: WAT-108
category: 08-aquatic-flora
source_title: "Myriophylle en épi — Myriophyllum spicatum"
english_alias: "Spiked water milfoil interface"
source_type: "interface flore"
kind: FloraInterface
priority: V2
status: Planned
---

# WAT-108 — Myriophylle en épi — Myriophyllum spicatum

**Alias anglais** Spiked water milfoil interface · **Type** FloraInterface · **Priorité** V2 · [Index](../../../index.md#wat-108)

Feuillage fin immergé, amortissement et déformation hiérarchique; limiter overdraw sous l'eau.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Feuillage fin ancré en zone immergée. Mesurer échelle des verticilles, amplitudes de tige et de rameaux dans deux débits cibles. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Garder tiges et axes hiérarchiques du modèle, fournir le courant à plusieurs hauteurs. Vérifier conditions saisonnières. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-myriophyllum-spicatum · Myriophyllum spicatum](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-myriophyllum-spicatum.md) · [WAT-075 Lac trouble riche en particules](../../05-standing-water/WAT-075-turbid-lake-optics/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer les verticilles avec retards et amortissements distincts. Tester plongée fixe, angle de rive et éclairage mobile. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ de déformation pondéré par hauteur, avec limites sur rameaux, budgets de transparence contrôlés et dégradations graduelles. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire nombre de folioles et fréquence de déformation par écran. Mesurer coût d’overdraw sous eau.

## Contrôles et livrables

Quantifier la flexion le long de la tige et la stabilité de silhouette et matériau aux changements de LOD.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T43](../../../validation/scenarios.md#t43) · [T46](../../../validation/scenarios.md#t46) · [T48](../../../validation/scenarios.md#t48) · [T59](../../../validation/scenarios.md#t59).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
