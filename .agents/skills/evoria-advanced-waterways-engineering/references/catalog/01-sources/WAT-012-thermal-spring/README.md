---
id: WAT-012
category: 01-sources
source_title: "Source thermale"
english_alias: "Thermal spring"
source_type: "source"
kind: Source
priority: Futur
status: Planned
---

# WAT-012 — Source thermale

**Alias anglais** Thermal spring · **Type** Source · **Priorité** Futur · [Index](../../../index.md#wat-012)

Eau chaude, vapeur visible uniquement si condensation favorable, profil thermique et minéral spécifique.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de 1–3 m. Fournir température d’eau, air, humidité et composition à partir d’un cas authentique ou d’un profil explicitement illustratif. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Apport chaud, cuvette, sortie unique et consommation des données météo/thermiques. Dépôt minéral seulement s’il convient à la chimie. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-151 Roche à dépôts minéraux de ruissellement](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-151-rock-with-mineral-runoff-deposits/README.md) · [WAT-066 Bassin de source clair](../../05-standing-water/WAT-066-clear-spring-pool/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer source et surface deux fois à même débit, avec air permettant ou pas la condensation. Comparer la portée de vapeur à point de vue fixe. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil optique et thermique indépendant, gouttelettes de condensation localisées pilotées par données partagées. L’eau reste non émissive. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Diminuer les volumes de vapeur progressivement selon visibilité et distance.

## Contrôles et livrables

Comparer les situations humide/froide et chaude/sèche à conditions documentées, et vérifier le bilan de liquide.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T08](../../../validation/scenarios.md#t08) · [T42](../../../validation/scenarios.md#t42) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
