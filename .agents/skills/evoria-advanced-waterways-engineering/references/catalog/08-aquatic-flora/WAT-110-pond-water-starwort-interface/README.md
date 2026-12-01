---
id: WAT-110
category: 08-aquatic-flora
source_title: "Callitriche des étangs — Callitriche stagnalis"
english_alias: "Pond water starwort interface"
source_type: "interface flore"
kind: FloraInterface
priority: V2
status: Planned
---

# WAT-110 — Callitriche des étangs — Callitriche stagnalis

**Alias anglais** Pond water starwort interface · **Type** FloraInterface · **Priorité** V2 · [Index](../../../index.md#wat-110)

Petites rosettes flottantes en eau peu profonde, réponse à la surface et tiges flexibles.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de faible profondeur avec rosaces visibles. Mesurer limite entre positions flottantes, submergées ou émersion selon fiche. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrage de tige et surface, petit champ d’agitation locale et limite de largeur de rive occupée selon habitat. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-callitriche-stagnalis · Callitriche stagnalis](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-callitriche-stagnalis.md) · [WAT-063 Mare forestière peu profonde](../../05-standing-water/WAT-063-shallow-forest-pond/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer quelques rosettes près de la rive courbe, montrer la flexion et la transition à cote plus basse. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Utiliser hauteur et normale échantillonnées, des longueurs de tige propres à l’asset, et des paramètres de densité liés à rive. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Fusionner échantillons de hauteur proches et garder les rosettes visibles au premier plan.

## Contrôles et livrables

Mesurer rosettes par rapport à la surface, vérifier que les petites tiges rattrapent le déplacement dans leur domaine.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T48](../../../validation/scenarios.md#t48) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
