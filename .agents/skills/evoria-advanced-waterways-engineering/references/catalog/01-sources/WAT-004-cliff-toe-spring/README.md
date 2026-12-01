---
id: WAT-004
category: 01-sources
source_title: "Source en pied de falaise"
english_alias: "Cliff toe spring"
source_type: "source"
kind: Source
priority: V2
status: Planned
---

# WAT-004 — Source en pied de falaise

**Alias anglais** Cliff toe spring · **Type** Source · **Priorité** V2 · [Index](../../../index.md#wat-004)

Émergence au contact de deux formations plausibles; chute courte puis chenal, masques d'humidité verticaux.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de travail de 0,2–0,8 m entre contact et récupération. Donner l’altitude du seuil imperméable et celle du port bas. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Socle et horizon de perméabilité relative validés. L’émergence suit le contact géologique puis rejoint le chenal par une courte chute. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [GEO-145 Berge érodée en coupe](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-145-cutbank-section/README.md) · [WAT-047 Cascade basse sur seuil](../../04-waterfalls/WAT-047-low-bedrock-waterfall/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Montrer en coupe le trajet depuis le contact, un détachement court et des impacts localisés. Animer la bande humide séparément. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Effet local de chute/film selon contact et profil clair. Consigner ce qui justifie la position verticale et la saison d’activité. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Alléger impact et filet lorsque le pied de paroi est masqué.

## Contrôles et livrables

Au niveau bas, l’eau reste attachée ou se détache au bon relief. L’émergence garde son ancrage lors du raccord du chenal.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T21](../../../validation/scenarios.md#t21) · [T25](../../../validation/scenarios.md#t25) · [T36](../../../validation/scenarios.md#t36).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
