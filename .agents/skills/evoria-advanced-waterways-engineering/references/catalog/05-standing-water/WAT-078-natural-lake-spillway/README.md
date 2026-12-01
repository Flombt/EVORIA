---
id: WAT-078
category: 05-standing-water
source_title: "Déversoir naturel de lac"
english_alias: "Natural lake spillway"
source_type: "transition"
kind: Outlet
priority: V1
status: Planned
---

# WAT-078 — Déversoir naturel de lac

**Alias anglais** Natural lake spillway · **Type** Outlet · **Priorité** V1 · [Index](../../../index.md#wat-078)

Niveau réglé par seuil de sortie, décharge dépendant de hauteur; raccord vers segment aval.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Seuil naturel de 0,5–2 m de large en banc. Déclarer loi de décharge, cote et éventuel noyage aval. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Port de liaison au lac, lèvre et canal aval, cotes et débit recalculés. Définir marges et interface solide à pente compatible. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-005 Source de cuvette rocheuse](../../01-sources/WAT-005-bedrock-bowl-spring/README.md) · [WAT-062 Bassin de réception de cascade](../../04-waterfalls/WAT-062-waterfall-plunge-pool/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer une montée sous puis au-dessus du seuil, et observer à point de vue fixe le filet aval à vitesse réelle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface amont connectée et lame courte sur le déversoir, champ aval distinct. Équilibrer débit sortie et volume bassin. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver la cote du seuil et l’état de déversement, simplifier petites éclaboussures.

## Contrôles et livrables

Mesurer débit nul sous seuil, montée, réponse et conservation au port aval. Vérifier l’absence de joint vertical hors lèvre.

Dans le `.blend`, prévoir cote de seuil, géométrie, loi de décharge, profil d’aval et ports. Vérifier courbe de débit autour de la cote de seuil selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T09](../../../validation/scenarios.md#t09) · [T20](../../../validation/scenarios.md#t20) · [T28](../../../validation/scenarios.md#t28).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
