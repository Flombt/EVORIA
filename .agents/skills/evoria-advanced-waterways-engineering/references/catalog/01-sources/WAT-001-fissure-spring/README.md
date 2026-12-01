---
id: WAT-001
category: 01-sources
source_title: "Source ponctuelle de fissure"
english_alias: "Fissure spring"
source_type: "source"
kind: Source
priority: V1
status: Planned
---

# WAT-001 — Source ponctuelle de fissure

**Alias anglais** Fissure spring · **Type** Source · **Priorité** V1 · [Index](../../../index.md#wat-001)

Jet discret depuis une fracture réelle; raccord à un chenal de tête et débit réglable, sans eau apparaissant dans le vide.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Bouche témoin de 8–20 cm, filets pris à trois sections. Caler par exemple Q à 0,003 m³/s puis mesurer la section du filet après contact. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Apport de sous-sol injecté au fond de la fissure GEO-144. Un port aval étroit et un ancrage de source sur la roche. Aucune émission sur la face pleine. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-144 Fissure de résurgence](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-144-spring-emergence-fissure/README.md) · [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-013 Ruisseau droit peu profond](../../02-streams/WAT-013-shallow-straight-brook/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Placer une languette volumique dans la fracture, suivre le premier contact puis la collecte. à point de vue fixe, montrer le filet stable et le gradient humide de part et d’autre. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Film transparent guidé et profil clair. Alimenter le filet à intensité variable et commuter vers l’état sec WAT-008 en conservant la fracture. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** À distance, garder l’origine humide et un filet groupé. Réduire gouttes et rides avant la lame.

## Contrôles et livrables

En vue de coupe, le flux part de l’ouverture mesurée. Vérifier le débit après collecte et l’absence de traversée de roche.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T17](../../../validation/scenarios.md#t17) · [T26](../../../validation/scenarios.md#t26) · [T34](../../../validation/scenarios.md#t34).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
